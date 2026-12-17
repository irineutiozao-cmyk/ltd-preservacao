#!/usr/bin/env python3
"""Read-only LTD corpus inventory and conservative FML/FMLB diagnostics."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

FML_DIRECTIVE = re.compile(rb'(?m)^\s*#([A-Za-z][A-Za-z0-9_]*)\b')
FML_REFERENCE = re.compile(rb'(?<![A-Za-z0-9_])(?:hi|anim|geo|prim|mat|tex|clip|c_[A-Za-z])[A-Za-z0-9_!.-]{2,}')
FMLB_MAGIC = b'_FML'
FMLB_MARKER = b'END>'
FMLB_TABLE = 0x3C
FMLB_STRIDE = 0x58


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def inspect_fmlb(path: Path) -> dict:
    result = {"valid_signature": False, "marker": False, "records_declared": None,
              "data_start_declared": None, "table_fits": False, "records_with_marker": 0,
              "diagnostic": "not_fmlb"}
    try:
        with path.open("rb") as stream:
            head = stream.read(0x100)
            if len(head) < 0x18 or head[:4] != FMLB_MAGIC:
                return result
            count = int.from_bytes(head[0x10:0x14], "little")
            data_start = int.from_bytes(head[0x14:0x18], "little")
            size = path.stat().st_size
            table_end = FMLB_TABLE + count * FMLB_STRIDE
            result.update(valid_signature=True, marker=FMLB_MARKER in head,
                          records_declared=count, data_start_declared=data_start,
                          table_fits=(table_end <= size),
                          diagnostic="header_candidate")
            # Count record terminators only when the complete fixed-stride table is present.
            if table_end <= size:
                stream.seek(FMLB_TABLE)
                found = 0
                for _ in range(count):
                    record = stream.read(FMLB_STRIDE)
                    if len(record) != FMLB_STRIDE:
                        break
                    if record[0x4A:0x4C] == b">>":
                        found += 1
                result["records_with_marker"] = found
                result["diagnostic"] = "table_read" if found == count else "table_marker_mismatch"
            else:
                result["diagnostic"] = "table_truncated"
    except OSError as exc:
        result["diagnostic"] = f"io_error:{type(exc).__name__}:{exc}"
    return result


def inspect_text_fml(path: Path) -> dict:
    try:
        data = path.read_bytes()
    except OSError as exc:
        return {"directives": {}, "references": 0, "error": f"{type(exc).__name__}:{exc}"}
    directives = Counter(x.decode("ascii", "replace") for x in FML_DIRECTIVE.findall(data))
    references = len(FML_REFERENCE.findall(data))
    return {"directives": dict(sorted(directives.items())),
            "references": references, "bytes": len(data), "error": None}


def inventory(source: Path, output: Path) -> dict:
    if not source.exists() or not source.is_dir():
        raise FileNotFoundError(f"Source directory does not exist: {source}")
    output.mkdir(parents=True, exist_ok=True)
    extension_counts = Counter()
    hashes = defaultdict(list)
    files_jsonl = output / "files.jsonl"
    fml_directives = Counter()
    fml_reference_total = 0
    fmlb_headers = []
    errors = []
    total_bytes = 0
    total_files = 0

    # os.walk is used without following symlinks to avoid loops and escaping the source tree.
    with files_jsonl.open("w", encoding="utf-8") as manifest:
        for root, dirs, names in os.walk(source, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not (Path(root) / d).is_symlink())
            for name in sorted(names):
                path = Path(root) / name
                rel = path.relative_to(source).as_posix()
                if path.is_symlink() or not path.is_file():
                    continue
                try:
                    size = path.stat().st_size
                    digest = sha256_file(path)
                    ext = path.suffix.lower() or "[sem_extensao]"
                    extension_counts[ext] += 1
                    total_files += 1
                    total_bytes += size
                    hashes[digest].append(rel)
                    row = {"path": rel, "size": size, "sha256": digest, "extension": ext}
                    if ext == ".fml":
                        info = inspect_text_fml(path)
                        row["fml"] = info
                        fml_directives.update(info["directives"])
                        fml_reference_total += info["references"]
                    elif ext == ".fmlb":
                        info = inspect_fmlb(path)
                        row["fmlb"] = info
                        fmlb_headers.append({"path": rel, **info})
                    manifest.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
                except Exception as exc:  # keep a durable error record and continue safely
                    errors.append({"path": rel, "error": f"{type(exc).__name__}:{exc}"})

    duplicate_groups = [{"sha256": digest, "count": len(paths), "paths": paths}
                        for digest, paths in sorted(hashes.items()) if len(paths) > 1]
    summary = {
        "schema": "ltd-audit-v1",
        "source": str(source),
        "files": total_files,
        "bytes": total_bytes,
        "extensions": dict(sorted(extension_counts.items())),
        "unique_content_hashes": len(hashes),
        "duplicate_groups": len(duplicate_groups),
        "duplicate_files_beyond_first": sum(len(x["paths"]) - 1 for x in duplicate_groups),
        "fml_files": extension_counts.get(".fml", 0),
        "fml_directive_occurrences": dict(sorted(fml_directives.items())),
        "fml_reference_occurrences": fml_reference_total,
        "fmlb_files": extension_counts.get(".fmlb", 0),
        "fmlb_header_diagnostics": dict(Counter(x["diagnostic"] for x in fmlb_headers)),
        "errors": errors,
        "status": "AUDIT_WITH_ERRORS" if errors else "AUDIT_OK",
        "note": "Structural diagnostics only; no unknown binary format is claimed decoded."
    }
    (output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "duplicates.json").write_text(json.dumps(duplicate_groups, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "fmlb_headers.json").write_text(json.dumps(fmlb_headers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# LTD corpus audit", "", f"- Status: **{summary['status']}**",
             f"- Files: {total_files:,}", f"- Bytes: {total_bytes:,}",
             f"- Unique SHA-256: {len(hashes):,}", f"- Duplicate groups: {len(duplicate_groups):,}",
             f"- FML files: {summary['fml_files']:,}", f"- FMLB files: {summary['fmlb_files']:,}",
             f"- Errors: {len(errors):,}", "",
             "This is an inventory and structural diagnostic, not a reconstructed game build."]
    (output / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("dataset/source"))
    parser.add_argument("--output", type=Path, default=Path("build/audit"))
    args = parser.parse_args()
    try:
        result = inventory(args.source, args.output)
    except Exception as exc:
        print(f"FATAL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({k: result[k] for k in ("status", "files", "bytes", "fml_files", "fmlb_files", "errors")}, indent=2))
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
