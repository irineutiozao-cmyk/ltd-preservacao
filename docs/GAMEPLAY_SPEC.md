# Especificação de Gameplay — Reconstrução LTD

## 1. Gênero e estrutura
Jogo mobile 3D de corrida infinita por trilhas/segmentos, com progressão organizada em fases. O jogador controla um personagem Looney Tunes, evita obstáculos, coleta itens e foge de um perseguidor. A estrutura abaixo é a especificação de reconstrução para implementação; parâmetros não comprovados devem ficar em arquivos de configuração.

## 2. Loop principal
1. Menu → seleção de personagem/fase → carregamento.
2. Contagem regressiva curta → corrida automática.
3. Jogador troca entre três faixas, salta e desliza.
4. Obstáculos e coletáveis surgem em padrões definidos pela fase.
5. Erros reduzem a vantagem e aproximam o perseguidor; colisões graves podem encerrar a corrida.
6. Objetivos e distância determinam resultado e recompensas.
7. Resultado → recompensas/progresso → repetir ou avançar.

## 3. Controles
| Ação | Touch | Teclado de desenvolvimento |
|---|---|---|
| Mover uma faixa à esquerda | Swipe esquerda / botão | A ou ← |
| Mover uma faixa à direita | Swipe direita / botão | D ou → |
| Saltar | Swipe para cima / botão | W ou ↑ / Espaço |
| Deslizar | Swipe para baixo / botão | S ou ↓ |
| Pausar | Botão HUD | Esc |
| Confirmar | Botão UI | Enter |

Os gestos precisam ser reconhecidos sem exigir precisão extrema. O jogo deve permitir botões alternativos para acessibilidade e testes.

## 4. Movimento
- Corrida automática; o jogador não controla aceleração diretamente.
- Três faixas lógicas: esquerda, centro, direita.
- Mudança de faixa com interpolação curta, sem teleporte visual.
- Salto e deslize usam estados mutuamente exclusivos, com janelas configuráveis.
- O personagem deve permanecer alinhado ao chão; evitar inclinação ou rotação involuntária.
- A velocidade aumenta gradualmente até um limite definido por fase/dificuldade.
- Curvas e mudanças de cenário devem preservar a legibilidade das três faixas.

## 5. Famílias de obstáculos
Use componentes reutilizáveis e metadados:
- **BLOCK_LOW:** bloqueio que exige salto.
- **OVERHEAD:** obstáculo superior que exige deslize.
- **FULL_LANE:** bloqueio completo; exige mudança de faixa.
- **GAP:** interrupção do piso; exige salto ou rota alternativa.
- **MOVING:** obstáculo móvel com trajetória previsível.
- **HAZARD_ZONE:** área perigosa temporizada.
- **COLLECTIBLE_LINE:** sequência de itens que ensina uma rota.
- **CHASE_EVENT:** evento de perseguição ou pressão temporária.

Os nomes são IDs internos de implementação, não nomes oficiais do jogo original.

## 6. Colisão e consequências
- Hitboxes simples e estáveis, independentes do detalhe visual dos modelos.
- Distinguir colisão leve, colisão grave e captura.
- Colisão leve: reação visual/sonora, perda de ritmo ou de proteção conforme configuração.
- Colisão grave: grande penalidade e aumento da pressão do perseguidor.
- Captura: estado de fim de corrida, animação e tela de resultado.
- Evitar mortes, violência gráfica ou dano realista; o tom é cartunesco.

## 7. Perseguidor
O perseguidor fica atrás do corredor e é representado por uma variável de distância/pressão.
- Erros aumentam a pressão.
- Sequências limpas podem recuperar distância.
- Eventos especiais podem aproximar o perseguidor temporariamente.
- Ao atingir o limite, ocorre captura e fim da corrida.
- Personagem perseguidor, velocidade e tolerância são parâmetros da fase.

## 8. Pontuação e progressão
Dados mínimos por corrida:
- distância percorrida;
- itens coletados;
- objetivos concluídos;
- colisões;
- tempo de sobrevivência;
- pontuação final;
- recompensa e melhor resultado.

Sistema configurável de objetivos:
- alcançar distância-alvo;
- coletar quantidade de itens;
- completar corrida sem colisão;
- usar salto/deslize determinado número de vezes;
- completar trecho especial.

Não atribuir valores oficiais sem fonte. Usar valores iniciais de balanceamento em config e marcar como valores de reconstrução.

## 9. Dificuldade
Curva progressiva por tempo/distância:
- início: ensinar leitura e comandos;
- meio: combinar duas famílias de obstáculo;
- final: aumentar densidade e combinações, sem padrões impossíveis;
- oferecer telegraph visual e tempo de reação consistente.
Cada fase define velocidade inicial/máxima, densidade, frequência de coletáveis, distância-alvo e perfil do perseguidor.

## 10. Câmera e apresentação
- Câmera terceira pessoa atrás e ligeiramente acima do corredor.
- Personagem permanece visível e ocupa área estável da tela.
- Câmera suaviza mudanças de faixa e salto; não deve esconder obstáculos.
- HUD: distância, pontuação, itens, objetivo, indicador de perseguidor e pausa.
- Animações cartunescas; feedback de coleta/colisão legível em telas pequenas.

## 11. UI
Telas obrigatórias:
- splash/carregamento;
- menu principal;
- seleção de personagem;
- mapa/lista de fases;
- briefing/objetivos;
- gameplay/HUD;
- pausa;
- vitória/objetivos concluídos;
- derrota/captura;
- recompensas;
- configurações (áudio, qualidade, controles).

## 12. Dados configuráveis
Nenhum parâmetro de gameplay deve ficar espalhado pelo código. Use recursos/JSON para:
- velocidade e aceleração;
- duração de salto/deslize;
- tempo de troca de faixa;
- dimensões de hitbox;
- distâncias de spawn;
- pesos de obstáculos;
- recompensas;
- regras de perseguição;
- condições de vitória/derrota.

## 13. Testes de aceitação
- Swipe para cada direção executa somente a ação correspondente.
- Não é possível sair das três faixas.
- Salto e deslize terminam e retornam ao estado de corrida.
- Padrões gerados não são impossíveis.
- Hitboxes acompanham o personagem e não dependem da escala do mesh.
- A pressão do perseguidor responde a erros e recuperação.
- Objetivos e pontuação são determinísticos com a mesma seed.
- Pausar congela a simulação.
- Progresso persiste após fechar e reabrir o app.
