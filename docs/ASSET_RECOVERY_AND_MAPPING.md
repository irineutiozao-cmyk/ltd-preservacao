# Plano de Recuperação, Conversão e Mapeamento de Assets

## Situação conhecida
Dados históricos do corpus local:
- aproximadamente 537.103 arquivos extraídos e 12 GB;
- extensões relevantes: BIN, PNG, NIB, MP3, PVR, XML, JSON, JPG, VSH, FSH, STRINGS, SQL, TGA, FML, PLIST, OTF e TTF;
- 2.787 contêineres FMLB catalogados; 299 hashes binários únicos;
- 434 arquivos FML;
- 423 recursos extraídos anteriormente de três contêineres (dois DaffyMaster e BugsBunnyHats);
- uma amostra Forest1_Common!.fmlb teve extração histórica byte a byte de 3.118 registros sem falhas, mas isso não valida automaticamente todos os contêineres.

Esses números são históricos e precisam ser recalculados contra a fonte presente.

## Classificação correta
- PNG/JPG/TGA: imagens candidatas; confirmar dimensões, alpha e conteúdo.
- PVR: texturas comprimidas; não são modelos 3D.
- MP3/M4A/CAF: áudio; identificar sample rate, canais, duração e duplicatas.
- FML: arquivos estruturados/textuais ou scripts de dados; classificar por diretivas.
- FMLB: contêiner binário; inventariar registros e validar offsets.
- BIN: formato genérico; não classificar como modelo sem parser e evidência.
- VSH/FSH: possíveis shaders; validar sintaxe e referências.
- NIB/PLIST/STRINGS: dados/configuração/interface, conforme conteúdo.
- OTF/TTF: fontes.

## Pipeline em etapas
1. Inventário read-only, tamanho, extensão, SHA-256 e caminho.
2. Agrupamento por hash, preservando todos os caminhos e versões.
3. Classificação por assinatura e conteúdo, não só extensão.
4. Extração de FMLB em área de saída separada, com validação de limites.
5. Comparação byte a byte de cada recurso extraído com a faixa de bytes do contêiner.
6. Conversão de texturas para formatos aceitos pela engine e comparação visual.
7. Reconstrução de geometria/rig apenas após identificar layouts e buffers.
8. Importação de clips e teste de hierarquia.
9. Associação de assets às fases por referências explícitas.
10. Geração de manifestos e relatório de cobertura.

## Manifesto de asset
Cada arquivo convertido deve produzir um registro:
```json
{
  "asset_id": "asset_stable_id",
  "source_path": "relative/path/from/source",
  "source_container": "container-or-null",
  "source_sha256": "sha256",
  "format": "detected-format",
  "byte_size": 0,
  "conversion_status": "not_started",
  "output_path": null,
  "validation_status": "not_validated",
  "evidence_status": "source_observed",
  "notes": []
}
```

## Regras de extração
- Nunca escrever sobre a fonte.
- Nunca confiar cegamente em offsets declarados.
- Verificar overflow, limites e tamanho antes de ler.
- Rejeitar caminhos de saída fora da pasta de trabalho.
- Guardar log de cada registro, inclusive falhas.
- Manter índice de origem: container SHA-256 + record index + offset + size.
- Revalidar hashes após transferência.
- Deduplicar armazenamento por hash sem apagar a proveniência.

## Pacote mínimo de assets para o vertical slice
- um corredor com modelo/rig/animações ou placeholder;
- um perseguidor com modelo/rig/animações ou placeholder;
- um cenário modular;
- pelo menos seis obstáculos reutilizáveis cobrindo as famílias principais;
- um conjunto de coletáveis;
- materiais/texturas validados;
- sons de interface, coleta, salto, colisão e resultado, se encontrados;
- câmera, luzes e efeitos leves.

## Cobertura e rastreabilidade
Relatório final deve separar:
- encontrado;
- extraído;
- convertido;
- importado;
- validado em runtime;
- placeholder;
- não localizado;
- falhou.

Não chamar um asset de recuperado apenas porque existe um nome ou uma referência a ele em FML/FMLB.
