# Arquitetura Técnica — Reconstrução LTD

## Objetivo
Construir um jogo mobile 3D modular cuja lógica não dependa da disponibilidade imediata dos assets originais. O conteúdo deve poder ser substituído por assets recuperados por meio de identificadores e manifestos.

## Engine de referência
Godot 4.x, com versão minor/patch fixada no projeto e renderer Mobile como configuração inicial. Android é a plataforma primária. Se a equipe optar por outra engine, registrar justificativa e manter os mesmos contratos de dados e testes.

## Módulos
- **AppFlow:** estados de menu, seleção, gameplay, pausa e resultado.
- **RunnerController:** faixa, salto, deslize, velocidade e animação.
- **TrackBuilder:** geração determinística de segmentos.
- **ObstacleSystem:** spawn, telegraph, colisão e reciclagem.
- **CollectibleSystem:** coleta, contagem e feedback.
- **ChaseDirector:** distância/pressão do perseguidor.
- **LevelDirector:** carrega os dados de fase e define dificuldade.
- **CharacterRegistry:** personagens, modelos, rigs e parâmetros.
- **AssetRegistry:** resolve IDs para arquivos validados ou placeholders.
- **MissionSystem:** objetivos e condições de conclusão.
- **ScoreSystem:** distância, itens, bônus e resultado.
- **SaveService:** progresso, desbloqueios e configurações.
- **AudioService:** música, efeitos e mixagem.
- **TelemetryDebug:** métricas locais de desempenho e eventos para depuração.

## Organização sugerida
```text
project/
  project.godot
  scenes/
    boot/
    menus/
    gameplay/
    characters/
    obstacles/
    environment/
    ui/
  scripts/
    app/
    gameplay/
    systems/
    data/
  data/
    levels/
    characters/
    chasers/
    obstacle_sets/
  assets/
    imported/
    temporary/
  tests/
docs/
```

## Contratos de dados
### CharacterDefinition
`id, display_name, model_ref, rig_ref, animation_map, hitbox_profile, movement_profile, evidence_status`

### ChaserDefinition
`id, display_name, model_ref, animation_map, pressure_profile, evidence_status`

### LevelDefinition
`id, runner_id, chaser_id, environment_id, target_distance, difficulty_profile, objectives, obstacle_sets, collectible_sets, asset_refs, evidence_status`

### AssetManifestEntry
`asset_id, source_path, source_container, source_sha256, format, byte_size, conversion_status, output_path, validation_status, notes`

Todos os IDs devem ser estáveis. Caminhos absolutos do Android não devem ser gravados nos dados do jogo.

## Geração de pista
- Pista composta por segmentos reutilizáveis.
- Cada segmento possui três faixas lógicas e pontos de spawn.
- Gerador usa seed para reproduzir bugs e resultados.
- Regras de compatibilidade impedem padrões impossíveis.
- Segmentos antigos são reciclados para controlar memória.
- Conteúdo de fase define pesos e conjuntos permitidos.

## Desempenho Android
- evitar alocação de objetos por frame;
- pooling de obstáculos/coletáveis;
- limitar materiais e transparências;
- usar LOD e compressão de textura adequados;
- carregar assets por fase, descarregar ao sair;
- limitar partículas e pós-processamento;
- oferecer perfis baixo/médio/alto;
- testar em aparelho Android intermediário e registrar FPS, memória e tempo de carregamento.

## Persistência
Salvar versão de schema, fase desbloqueada, melhores resultados, moedas/itens, opções e progresso de objetivos. Migrações devem preservar saves antigos e tolerar campos ausentes.

## Segurança e integridade
- não executar arquivos do corpus;
- não sobrescrever fonte;
- manter importação separada de runtime;
- validar limites e tamanhos antes de alocar buffers;
- rejeitar caminhos que escapem do diretório de assets;
- tratar dados FML/FMLB como entrada não confiável;
- guardar hashes e logs de conversão.

## Testes
Unitários: movimento, limites de faixa, máquina de estados, score, missões, serialização e migração de save.
Integração: carregamento de fase, spawn, colisão, perseguidor e transição de cenas.
Regressão: seed fixa e snapshots de sequência de obstáculos.
Performance: tempo de boot, carregamento de fase, FPS, memória e stutter.

## Critério de build
O projeto deve exportar APK de debug, abrir offline, carregar dados locais, completar uma corrida e salvar o resultado. O pipeline de build deve registrar versão da engine, SDK Android e resultado dos testes.
