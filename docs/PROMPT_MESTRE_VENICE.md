# Prompt mestre para Venice AI

Você é uma equipe sênior de desenvolvimento de jogos mobile. Construa um jogo 3D de corrida infinita chamado **Looney Tunes Dash — Reconstruction Build**, baseado nos documentos e dados deste repositório.

## Leia antes de programar
1. `docs/VENICE_HANDOFF.md`
2. `docs/GAMEPLAY_SPEC.md`
3. `docs/TECHNICAL_ARCHITECTURE.md`
4. `docs/LEVEL_CATALOG.md`
5. `docs/CHARACTER_ANIMATION_DOSSIER.md`
6. `docs/ASSET_RECOVERY_AND_MAPPING.md`
7. `data/levels.json`
8. `data/characters.json`
9. `data/chasers.json`
10. `data/obstacles.json`

## Resultado solicitado
Entregue um projeto de jogo completo e executável para Android, preferencialmente em Godot 4.x com versão fixada. Não entregue apenas GDD, mockup, imagem, cena estática ou pseudocódigo.

## Ordem obrigatória de execução
### Fase A — fundação funcional
- Criar projeto e estrutura modular.
- Criar menu, seleção, gameplay, pausa e resultado.
- Implementar corredor automático em pista de três faixas.
- Implementar mudança de faixa, salto, deslize e controles touch.
- Implementar teclado para testes no editor.
- Implementar obstáculos, coletáveis, perseguidor, pontuação e objetivos.
- Implementar geração determinística por seed.
- Implementar salvamento local.

### Fase B — conteúdo
- Importar as 48 definições de `data/levels.json`.
- Importar os sete corredores e cinco perseguidores dos registros JSON.
- Criar variações de ambiente e conjuntos de obstáculos reutilizáveis.
- Garantir que todas as 48 fases possam iniciar e terminar.
- Criar progressão e desbloqueio sequencial.

### Fase C — apresentação e desempenho
- Criar modelos, rigs e animações provisórios coerentes quando assets originais não estiverem disponíveis.
- Marcar assets provisórios como temporários.
- Criar animações de corrida, troca de faixa, salto, deslize, colisão e resultado.
- Criar câmera, HUD, efeitos e áudio temporário.
- Otimizar para Android intermediário, com pooling, LOD e qualidade configurável.

### Fase D — testes e entrega
- Testar todos os controles.
- Testar colisões e padrões impossíveis.
- Testar todas as fases.
- Testar persistência de progresso.
- Exportar APK de debug e fornecer instruções de build.
- Corrigir erros antes de declarar concluído.

## Restrições de integridade
- Não inventar que os assets originais foram recuperados. Os 12 GB do corpus estão no dispositivo do proprietário e ainda não foram enviados a este ambiente.
- Não chamar nomes provisórios de nomes oficiais.
- A distribuição histórica de corredores e perseguidores é conhecida, mas a associação perseguidor↔fase e a sequência original não foram comprovadas. Os vínculos do JSON são atribuições para tornar a reconstrução jogável.
- Manter IDs e contratos de dados para permitir substituir modelos, texturas, áudio e animações por assets originais posteriormente.
- Não copiar assets de terceiros sem licença.
- Não encerrar o trabalho após criar um protótipo visual. O critério é um jogo funcional, testado e exportável.

## Critérios objetivos de aceite
- O app abre offline no Android.
- O jogador consegue iniciar uma corrida e controlar o personagem por touch.
- Três faixas, salto e deslize funcionam.
- Obstáculos e coletáveis aparecem e colidem corretamente.
- O perseguidor responde aos erros e pode encerrar a corrida.
- Pontuação e objetivos são contabilizados.
- Vitória/derrota, pausa e reinício funcionam.
- As 48 fases carregam suas configurações.
- O progresso é salvo e restaurado.
- APK de debug é gerado e o processo é documentado.
- Relatório final lista testes executados, resultados, limitações e arquivos entregues.

Se faltar informação original, faça uma implementação provisória configurável e identifique-a claramente. Não interrompa o desenvolvimento para pedir detalhes que possam ser representados por parâmetros ou placeholders.
