# Relatorio de erros - check_central v2

Data/hora: 2026-12-29 11:08:38 -03 (America/Sao_Paulo)

## Entrada
- central: https://andradepsa.github.io/fly
- lote_conferido: 7
- catalogo_total: 25683
- recent: 25
- slugs: ambient-npc-barks-reactive-dialogue-open-world-games,battle-royale-shrinking-zone-rotation-loot-games,farming-simulation-seasons-crop-rotation-economy-games,match-three-cascades-board-readability-puzzle-games,tower-defense-wave-pacing-path-placement-games,turn-based-tactics-action-points-overwatch-games,weapon-recoil-spread-gun-feel-shooter-games
- ordem: indexador primeiro, verificador depois; sem disparo manual do indexador

## Saida / resumo
- conferidas: 7
- passaram: 3
- falharam: 4
- restantes: 0

## Prova
- resultado: RESULT: 3/7 passed, 4 failed, remaining needing check: 0
- arquivos: program/check_central_relatorio.json + program/check_central_relatorio.md
- estado: program/check_central_state.json

## Erro exato por pagina
### FAIL ambient-npc-barks-reactive-dialogue-open-world-games
- titulo: Ambient NPC Barks and Reactive Dialogue: Living Streets, Repetition and Player Recognition
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/ambient-npc-barks-reactive-dialogue-open-world-games/
- erro: JSON duplicated tables captions: ['Six further facets of ambient NPC barks and reactive dialogue with examples, ris']

### FAIL battle-royale-shrinking-zone-rotation-loot-games
- titulo: Battle Royale Shrinking Zones and Rotation: Loot Distribution, Edge Play and Endgame Pressure
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/battle-royale-shrinking-zone-rotation-loot-games/
- erro: JSON duplicated tables captions: ['Six further facets of shrinking zones and rotation in battle royale games with e']

### PASS farming-simulation-seasons-crop-rotation-economy-games
- titulo: Farming Simulation Seasons and Crop Rotation: Planning Horizons, Weather Risk and Gentle Economies
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/farming-simulation-seasons-crop-rotation-economy-games/
- erro: nenhum

### PASS match-three-cascades-board-readability-puzzle-games
- titulo: Match-Three Cascades and Board Readability: Luck, Planning and Satisfying Chain Reactions
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/match-three-cascades-board-readability-puzzle-games/
- erro: nenhum

### FAIL tower-defense-wave-pacing-path-placement-games
- titulo: Tower Defense Wave Pacing and Path Placement: Pressure, Economy and Last-Stand Moments
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/tower-defense-wave-pacing-path-placement-games/
- erro: JSON duplicated tables captions: ['Six further facets of tower defense wave pacing and path placement with examples']

### FAIL turn-based-tactics-action-points-overwatch-games
- titulo: Turn-Based Tactics Action Points and Overwatch: Commitment, Reaction and Calculated Risk
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/turn-based-tactics-action-points-overwatch-games/
- erro: JSON duplicated tables captions: ['Six further facets of action points and overwatch in turn-based tactics with exa']

### PASS weapon-recoil-spread-gun-feel-shooter-games
- titulo: Weapon Recoil, Spread and Gun Feel: Feedback, Mastery and Fairness in Shooter Games
- disciplina: Dragonfly Game
- url: https://andradepsa.github.io/dragonfly-game/articles/weapon-recoil-spread-gun-feel-shooter-games/
- erro: nenhum
