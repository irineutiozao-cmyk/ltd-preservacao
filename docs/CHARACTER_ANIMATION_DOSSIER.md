# Dossiê de Personagens e Animações

## Corredores identificados no catálogo histórico
| Personagem | Fases associadas |
|---|---:|
| Bugs Bunny | 12 |
| Tweety | 8 |
| Daffy Duck | 8 |
| Wile E. Coyote | 7 |
| Speedy Gonzales | 7 |
| Taz | 5 |
| Road Runner | 1 |
| **Total** | **48** |

## Perseguidores identificados
| Personagem | Ocorrências |
|---|---:|
| Elmer Fudd | 17 |
| Sylvester | 15 |
| Gossamer | 8 |
| Road Runner | 7 |
| Wile E. Coyote | 1 |

A associação individual de cada perseguidor a cada fase ainda precisa ser validada.

## Contêineres mestres e clips
O levantamento anterior identificou 9 contêineres mestres e 276 clips:
| Contêiner | Clips catalogados |
|---|---:|
| BugsBunnyMaster | 66 |
| DaffyMaster | 76 |
| ElmerMaster | 25 |
| GossamerMaster | 41 |
| InstantMartianMaster | 3 |
| PorkyPigMaster | 6 |
| TasmanianDevilMaster | 29 |
| WitchHazelMaster | 4 |
| YosemiteSamMaster | 26 |
| **Total** | **276** |

O total de clips não equivale necessariamente a 276 animações únicas ou prontas para importação. Os dados precisam ser revalidados e os clips associados às hierarquias corretas.

## Pipeline de personagem
Cada personagem deve ter:
- identificador estável;
- modelo e escala visual;
- esqueleto/hierarquia;
- materiais e texturas;
- rig e bind pose;
- clips e metadados;
- hitbox independente do mesh;
- perfil de movimento;
- variações de áudio/efeitos, se confirmadas.

## Estados de animação mínimos
- idle/menu;
- run/loop;
- lane_change_left/right;
- jump_start, jump_loop, jump_land;
- slide_start, slide_loop, slide_end;
- stumble/hit;
- caught/capture;
- celebrate/win;
- lose/result.

Esses são requisitos de implementação para cobrir o gameplay. Não são nomes confirmados dos clips originais.

## Regras de importação
1. Preservar arquivo original e calcular SHA-256.
2. Identificar formato real antes de converter.
3. Não tratar textura PVR como modelo 3D.
4. Não assumir que todo BIN é geometria; arquivos BIN podem conter dados de cinematics ou outros blocos.
5. Reconstituir hierarquia e transformações antes de associar clips.
6. Verificar orientação, escala, origem, unidades, materiais e UVs.
7. Testar animação no modelo correto; não transferir clips entre personagens sem retargeting validado.
8. Registrar arquivo fonte, contêiner, índice de registro, offsets candidatos e resultado da validação.

## Fallback de animação
Quando um clip original não puder ser reconstruído, usar animação temporária procedural ou de rig genérico e marcar o recurso como `placeholder_animation`. Nunca rotular placeholder como animação recuperada.

## Validação visual
- personagem orientado para a direção de corrida;
- pés apoiados no piso;
- sem T-pose durante gameplay;
- sem atravessar o chão;
- troca de faixa sem deslocamento de hitbox;
- salto com aterrissagem previsível;
- deslize com altura de colisão reduzida;
- animações em loop sem salto de pose;
- escala consistente entre personagens e cenário.
