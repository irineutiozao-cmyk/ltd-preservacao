# Catálogo de Fases — LTD

## Evidência disponível
O levantamento histórico identificou **48 fases**. Distribuição registrada por personagem associado:
- Bugs Bunny: 12
- Tweety: 8
- Daffy Duck: 8
- Wile E. Coyote: 7
- Speedy Gonzales: 7
- Taz: 5
- Road Runner: 1

Distribuição histórica dos perseguidores:
- Elmer Fudd: 17
- Sylvester: 15
- Gossamer: 8
- Road Runner: 7
- Wile E. Coyote: 1

Os dados disponíveis nesta etapa não preservam a lista nominal completa das fases nem a correspondência individual fase↔perseguidor. Portanto, o catálogo abaixo registra slots de conteúdo sem fabricar nomes ou ordem oficial.

## Registro de fases
Convenção: LEVEL_001…LEVEL_048 são IDs técnicos provisórios. Cada registro deve receber nome, cenário, objetivos, obstáculos e perseguidor somente quando a evidência do corpus confirmar esses dados.

| Faixa de IDs | Quantidade | Personagem associado |
|---|---:|---|
| LEVEL_001–LEVEL_012 | 12 | Bugs Bunny |
| LEVEL_013–LEVEL_020 | 8 | Tweety |
| LEVEL_021–LEVEL_028 | 8 | Daffy Duck |
| LEVEL_029–LEVEL_035 | 7 | Wile E. Coyote |
| LEVEL_036–LEVEL_042 | 7 | Speedy Gonzales |
| LEVEL_043–LEVEL_047 | 5 | Taz |
| LEVEL_048 | 1 | Road Runner |

**Atenção:** a ordenação acima é uma distribuição técnica de slots para organizar o projeto. Não afirma a ordem de desbloqueio nem a sequência original do jogo.

## Perfil de perseguidores
| Perseguidor | Ocorrências no levantamento |
|---|---:|
| Elmer Fudd | 17 |
| Sylvester | 15 |
| Gossamer | 8 |
| Road Runner | 7 |
| Wile E. Coyote | 1 |
| **Total** | **48** |

Os totais somam 48, mas não há neste documento uma associação fase a fase comprovada. Mantenha o campo `chaser_id` configurável e use `unassigned` até a relação ser reconstituída.

## Modelo de dados de uma fase
```json
{
  "id": "LEVEL_001",
  "display_name": null,
  "evidence_status": "provisional_slot",
  "runner_id": "bugs_bunny",
  "chaser_id": null,
  "environment_id": null,
  "target_distance": null,
  "difficulty_profile": "tutorial",
  "objectives": [],
  "obstacle_sets": [],
  "collectible_sets": [],
  "asset_refs": [],
  "source_container_refs": [],
  "notes": "Preencher apenas após cruzamento com arquivos FML/FMLB e catálogos anteriores."
}
```

## Evidências de cenários e contêineres
- Foi identificado historicamente um conjunto de cinemáticas Forest com hierarquia de intro bush/gun/carrot, materiais, geometria, primitivas, clips, câmera e plugs de animação.
- Esse conjunto não comprova por si só que todas as fases usam o cenário Forest.
- Arquivos FML podem descrever fases, configurações, áudio, cinemáticas e recursos centrais. Não classificar os 434 FML como 434 fases.
- Arquivos FMLB são contêineres; sua existência não significa que todos os recursos estejam extraídos ou decodificados.

## Próximo cruzamento necessário
1. Ler catálogo histórico das 48 fases, se disponível no corpus/relatórios locais.
2. Cruzar identificadores de fase com FML de configuração.
3. Resolver referências para geometria, materiais, texturas e cinemáticas.
4. Cruzar IDs de personagem e perseguidor com hierarquias e clips.
5. Registrar hash SHA-256 e caminho de origem para cada referência.
6. Marcar cada campo como `verified`, `inferred` ou `placeholder`.

## Regra para implementação
O jogo deve carregar 48 definições de dados desde o primeiro build, mesmo que parte do conteúdo use cenário provisório. Não apresentar dados provisórios como nomes ou níveis oficiais. A substituição de placeholders por conteúdo confirmado não pode exigir alteração do código de gameplay.
