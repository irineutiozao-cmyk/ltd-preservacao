# LTD Preservação

Infraestrutura de preservação e engenharia reversa de **Looney Tunes Dash**.

## Estado real

Este repositório começou vazio. Ele recebe o código e a automação, não os 12 GB de arquivos extraídos do aparelho. Os originais permanecem intocados no dispositivo do proprietário.

Resultados históricos informados e ainda sujeitos a revalidação automatizada:
- 537.103 arquivos extraídos, aproximadamente 12 GB.
- 2.787 contêineres FMLB catalogados.
- 299 hashes binários únicos de FMLB.
- 423 recursos recuperados de 3 contêineres anteriormente pendentes.
- Catálogo de fases anterior: 48/48 fases identificadas.
- Análise de 434 arquivos FML: 28.360 ocorrências de diretivas e 187.252 ocorrências de referências, sem erros no relatório da execução.

Esses números são **dados históricos**, não resultados verificados por este repositório. A automação deverá recalculá-los a partir dos arquivos-fonte.

## Segurança e integridade

- Nunca apagar, renomear ou alterar a fonte original.
- Trabalhar sobre cópias ou leitura somente.
- Calcular SHA-256 para cada arquivo.
- Deduplicar por hash sem descartar versões ou caminhos de origem.
- Registrar erros por arquivo e continuar quando for seguro.
- Não declarar pacote completo se houver fonte ausente, arquivo ilegível ou validação pendente.
- Não versionar dumps, IPA/APK, áudio, imagens ou grandes binários neste Git.

## Estrutura esperada para a fonte

Coloque uma cópia da árvore extraída em `dataset/source/` no ambiente de execução, mantendo a hierarquia original. A pasta é ignorada pelo Git. O inventário pode ser executado com:

```bash
python tools/ltd_pipeline.py --source dataset/source --output build/audit
```

O relatório gera inventário JSON, JSONL, hashes, agrupamentos de duplicatas e diagnósticos básicos FML/FMLB. Não faz extração destrutiva nem afirma decodificar formatos desconhecidos.

## GitHub Actions

O workflow executa testes e, quando uma fonte estiver disponível no runner, produz um relatório como artefato. O runner hospedado não consegue enxergar automaticamente os arquivos do Termux. A integração de armazenamento externo (por exemplo, um bucket privado) será configurada quando houver um endpoint e credenciais fornecidos pelo proprietário. Nunca colocar tokens ou URLs assinadas no código.

## Próximas etapas técnicas

1. Revalidar o corpus completo por SHA-256 e inventário.
2. Consolidar versões FMLB e reconstruir índice de recursos.
3. Revalidar extração de registros FMLB byte a byte.
4. Separar arquivos FML de fase, configuração, áudio e cinemática.
5. Formalizar parsers com fixtures e testes diferenciais.
6. Reconstruir hierarquias, geometria, materiais, texturas, animações, áudio e dependências.
7. Criar especificação de runtime e pacote reproduzível.
8. Executar validações finais e publicar somente artefatos comprovados.

## Licença e direitos

Projeto de preservação e análise técnica. Os arquivos originais e ativos do jogo podem permanecer sujeitos aos direitos de seus titulares. Não incluir conteúdo proprietário no repositório sem autorização.
