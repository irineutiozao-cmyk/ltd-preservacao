#!/usr/bin/env python3
"""Conservative FMLB table inspector. Reports candidate offsets; never extracts bytes."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

MAGIC = b"_FML"
TABLE = 0x3C
STRIDE = 0x58


def inspect(path: Path) -> tuple[dict, list[dict]]:
    size = path.stat().st_size
    with path.open("rb") as f:
        header = f.read(0x100)
        if len(header) < 0x18 or header[:4] != MAGIC:
            return {"path": str(path), "valid_signature": False, "diagnostic": "invalid_signature"}, []
        count = int.from_bytes(header[0x10:0x14], "little")
        data_start = int.from_bytes(header[0x14:0x18], "little")
        end = TABLE + count * STRIDE
        base = {"path": str(path), "valid_signature": True, "records_declared": count,
                "data_start_declared": data_start, "table_end": end, "file_size": size}
        if end > size:
            return {**base, "diagnostic": "table_truncated"}, []
        resources = []
        markers = named = verified = 0
        f.seek(TABLE)
        for index in range(count):
            record = f.read(STRIDE)
            if len(record) != STRIDE:
                break
            if record[0x4A:0x4C] == b">>":
                markers += 1
            raw_name = record[:0x40].split(b"\0", 1)[0]
            if not raw_name:
                continue
            named += 1
            name = raw_name.decode("utf-8", "replace")
            offset = int.from_bytes(record[0x40:0x44], "little")
            length = int.from_bytes(record[0x44:0x48], "little")
            marker = int.from_bytes(record[0x48:0x4A], "little")
            candidates = []
            # Historical hypotheses are tested, not assumed to be the file format.
            for absolute in (data_start + offset, data_start + offset + index,
                             data_start + offset - 1, data_start + offset + 1):
                if absolute < 0 or length <= 0 or absolute + min(256, length) > size:
                    continue
                f.seek(absolute)
                if raw_name in f.read(min(256, length)):
                    candidates.append(absolute)
            if candidates:
                verified += 1
            resources.append({
                "container": str(path), "record_index": index, "name": name,
                "relative_offset": offset, "declared_size": length, "type_marker": marker,
                "verified_candidate_offsets": sorted(set(candidates)),
                "offset_status": "candidate_verified" if candidates else "unverified"
            })
            f.seek(TABLE + (index + 1) * STRIDE)
        return {**base, "records_with_marker": markers, "named_records": named,
                "records_with_verified_candidate": verified,
                "diagnostic": "table_read" if markers == count else "table_marker_mismatch"}, resources


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path, help="FMLB file or directory")
    p.add_argument("--output", type=Path, default=Path("fmlb-inspection"))
    args = p.parse_args()
    paths = [args.source] if args.source.is_file() else sorted(args.source.rglob("*.fmlb"))
    args.output.mkdir(parents=True, exist_ok=True)
    headers, total = [], 0
    with (args.output / "resources.jsonl").open("w", encoding="utf-8") as out:
        for path in paths:
            try:
                header, resources = inspect(path)
                headers.append(header)
                for row in resources:
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    total += 1
            except Exception as exc:
                headers.append({"path": str(path), "diagnostic": "error",
                                "error": f"{type(exc).__name__}: {exc}"})
    summary = {"containers": len(headers), "records": total, "headers": headers,
               "note": "Candidate offsets are diagnostics only; no resource bytes were extracted."}
    (args.output / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"containers": len(headers), "records": total}, indent=2))


if __name__ == "__main__":
    main()
