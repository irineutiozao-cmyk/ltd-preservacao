# Venice Handoff — Looney Tunes Dash Preservation

## Objetivo
Reconstruir um jogo jogável inspirado na estrutura documentada de **Looney Tunes Dash**, usando os arquivos extraídos localmente pelo proprietário quando forem disponibilizados. Este repositório contém documentação, ferramentas de auditoria e especificações; não contém os 12 GB de assets originais.

## Instrução principal para o agente de desenvolvimento
Trabalhe como equipe de engenharia de jogos. Implemente um projeto completo, executável e testável. Não pare em protótipos de tela, mockups ou documentação. Primeiro construa um vertical slice funcional e depois expanda para o catálogo de conteúdo.

### Regras de evidência
- **Confirmado pelo levantamento histórico:** 48 fases; distribuição por personagem: Bugs Bunny 12, Tweety 8, Daffy Duck 8, Wile E. Coyote 7, Speedy Gonzales 7, Taz 5 e Road Runner 1. Perseguidores catalogados: Elmer Fudd 17, Sylvester 15, Gossamer 8, Road Runner 7 e Wile E. Coyote 1.
- **Confirmado no inventário histórico:** 2.787 contêineres FMLB; 299 hashes binários únicos; 434 arquivos FML; 9 contêineres mestres de personagens com 276 clips; 423 recursos extraídos anteriormente de três contêineres.
- **Não confirmado ainda:** nomes individuais e ordem de todas as fases, regras específicas de cada obstáculo, valores de velocidade/colisão, e associação exata entre cada clip e cada fase.
- Não invente nomes oficiais, diálogos, mapas, estatísticas ou relações de assets. Quando um dado não existir, use IDs neutros (por exemplo, LEVEL_001) e implemente dados configuráveis.
- Não substitua conteúdo original ausente por afirmações de que foi recuperado. Placeholders devem ser identificados como temporários.

## Entrega obrigatória
1. Projeto de jogo com cena inicial, menu, seleção de personagem/fase, gameplay, pausa, derrota, vitória e reinício.
2. Runner 3D com três faixas, troca de faixa, salto, deslize/abaixar, obstáculos, itens coletáveis e perseguição.
3. Sistema de fases dirigido por dados; 48 registros LEVEL_001…LEVEL_048, com slots de personagem e perseguidor conforme o catálogo.
4. Sete personagens jogáveis, com atributos configuráveis e suporte a animação idle/run/jump/slide/hit/celebrate.
5. Cinco perseguidores configuráveis; perseguição progressiva e condições de captura.
6. Sistema de missões/objetivos, pontuação, moedas/itens, distância, multiplicadores e resultado.
7. Controles touch Android e controles teclado para desenvolvimento.
8. Áudio, efeitos visuais, câmera, feedback de colisão e acessibilidade básica.
9. Salvamento local de progresso, desbloqueios e configurações.
10. Testes automatizados para movimento, colisão, geração de segmentos, progressão, salvamento e carregamento.

## Vertical slice primeiro
Entregar primeiro uma fase funcional com:
- Bugs Bunny como personagem selecionável;
- Elmer Fudd como perseguidor;
- ambiente original provisório com três faixas;
- obstáculos baixos, obstáculos que exigem salto, obstáculos que exigem deslize e coletáveis;
- perseguição, colisão, captura, pontuação, HUD, pausa e reinício;
- controles touch e teclado;
- desempenho estável em Android intermediário.

Depois generalizar os sistemas para os outros personagens e as 47 fases restantes.

## Critério de conclusão
O trabalho só está concluído quando o projeto abre, compila/exporta, inicia uma partida, aceita controles, registra colisões e objetivos, termina uma partida, salva progresso e passa nos testes. Uma cena estática ou uma coleção de modelos não atende ao pedido.

## Estrutura de entrega esperada
- /project — projeto do jogo e código-fonte
- /data/levels — 48 definições de fase em JSON ou recurso equivalente
- /data/characters — configurações dos sete corredores e cinco perseguidores
- /assets/imported — assets originais validados, quando fornecidos
- /assets/temporary — assets provisórios claramente identificados
- /docs — decisões, mapeamento de assets e limitações
- /tests — testes automatizados e fixtures
- /BUILD_INSTRUCTIONS.md — instruções exatas para executar e exportar

## Plataforma e tecnologia
Prioridade: Android em primeiro lugar, arquitetura 3D leve e escalável. Escolha uma engine adequada (Godot 4 é a opção de referência para projeto aberto e exportação Android), registre a versão exata e não misture engines. Mantenha lógica de jogo independente dos assets para que modelos e animações originais possam substituir placeholders sem reescrever gameplay.
