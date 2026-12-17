# Ingestão da fonte original

O runner do GitHub não enxerga o armazenamento privado do Android/Termux. O corpus de aproximadamente 12 GB não deve ser colocado no Git nem em commits comuns.

## Caminho preparado: Cloudflare R2 privado

O workflow \`.github/workflows/ltd-r2-audit.yml\` baixa uma cópia somente leitura do bucket R2 e executa o inventário e o diagnóstico FMLB.

Configure no repositório, em **Settings → Secrets and variables → Actions → New repository secret**, os quatro segredos:

- \`LTD_R2_ENDPOINT\`: endpoint S3 do bucket, no formato \`https://<ACCOUNT_ID>.r2.cloudflarestorage.com\`.
- \`LTD_R2_BUCKET\`: nome do bucket privado.
- \`LTD_R2_ACCESS_KEY_ID\`: chave de acesso S3.
- \`LTD_R2_SECRET_ACCESS_KEY\`: segredo da chave S3.

Crie uma chave com permissões mínimas de leitura no bucket. Não use a chave de administração da conta. Não cole credenciais em issues, arquivos, commits ou mensagens.

Envie uma cópia da árvore extraída para o prefixo \`ltd/source/\`, mantendo a estrutura de diretórios. Não mova nem apague a fonte original. O workflow usa \`aws s3 sync\` apenas no sentido bucket → runner e não executa comandos de escrita no bucket.

Depois de configurar os quatro segredos e enviar a cópia, abra **Actions → LTD audit from private object storage → Run workflow**. O relatório será publicado como artefato da execução.

## Limites conhecidos

- O workflow ainda não reconstrói o jogo. Ele audita e cataloga.
- A inspeção FMLB verifica cabeçalhos, registros e hipóteses de offsets; não extrai nem declara decodificados recursos.
- Os artefatos de execução são temporários e têm retenção de 30 dias.
- Se o corpus mudar, execute novamente para obter novo inventário.
- Não subir arquivos proprietários ao GitHub; use o bucket privado e confirme que você tem direito de armazenar a cópia.
