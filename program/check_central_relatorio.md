# Relatorio de erros - check_central v2

Data/hora: 2026-12-22 23:32:33 -03 (America/Sao_Paulo)

## Entrada
- central: https://d-fly.pages.dev
- lote_conferido: 25
- catalogo_total: 7931
- recent: 25
- slugs: 
- ordem: indexador primeiro, verificador depois; sem disparo manual do indexador

## Saida / resumo
- conferidas: 25
- passaram: 2
- falharam: 23
- restantes: 4779

## Prova
- resultado: RESULT: 2/25 passed, 23 failed, remaining needing check: 4779
- arquivos: program/check_central_relatorio.json + program/check_central_relatorio.md
- estado: program/check_central_state.json

## Erro exato por pagina
### PASS steel-needle-floating-on-water-surface-tension-meniscus
- titulo: Why a steel needle can rest on water: surface tension and the meniscus
- disciplina: Dragonfly Physics
- url: https://d-fly.pages.dev/papers/steel-needle-floating-on-water-surface-tension-meniscus.html
- erro: nenhum

### PASS bathroom-scale-reading-changing-accelerating-elevator-apparent-weight
- titulo: Why a bathroom scale reading changes in an accelerating elevator: apparent weight and the normal force
- disciplina: Dragonfly Physics
- url: https://d-fly.pages.dev/papers/bathroom-scale-reading-changing-accelerating-elevator-apparent-weight.html
- erro: nenhum

### FAIL aho-corasick-scanning-of-log-streams-for-many-error-signatures-at-once
- titulo: Aho Corasick scanning of log streams for many error signatures at once
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/aho-corasick-scanning-of-log-streams-for-many-error-signatures-at-once.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/aho-corasick-scanning-of-log-streams-for-many-error-signatures-at-once.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/aho-corasick-scanning-of-log-streams-for-many-error-signatures-at-once/

### FAIL bipartite-matching-assigning-volunteers-to-festival-shifts-with-rest-days
- titulo: Bipartite matching assigning volunteers to festival shifts with rest days
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/bipartite-matching-assigning-volunteers-to-festival-shifts-with-rest-days.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/bipartite-matching-assigning-volunteers-to-festival-shifts-with-rest-days.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/bipartite-matching-assigning-volunteers-to-festival-shifts-with-rest-days/

### FAIL borrow-checker-lifetimes-in-a-sensor-driver-written-in-rust
- titulo: Borrow checker lifetimes in a sensor driver written in Rust
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/borrow-checker-lifetimes-in-a-sensor-driver-written-in-rust.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/borrow-checker-lifetimes-in-a-sensor-driver-written-in-rust.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/borrow-checker-lifetimes-in-a-sensor-driver-written-in-rust/

### FAIL byte-pair-merges-learned-from-harbour-radio-transcripts-with-heavy-static
- titulo: Byte pair merges learned from harbour radio transcripts with heavy static
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/byte-pair-merges-learned-from-harbour-radio-transcripts-with-heavy-static.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/byte-pair-merges-learned-from-harbour-radio-transcripts-with-heavy-static.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/byte-pair-merges-learned-from-harbour-radio-transcripts-with-heavy-static/

### FAIL checkpoint-restart-for-glacier-camera-processing-on-an-ageing-laptop
- titulo: Checkpoint restart for glacier camera processing on an ageing laptop
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/checkpoint-restart-for-glacier-camera-processing-on-an-ageing-laptop.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/checkpoint-restart-for-glacier-camera-processing-on-an-ageing-laptop.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/checkpoint-restart-for-glacier-camera-processing-on-an-ageing-laptop/

### FAIL cold-start-recommendations-on-a-seed-library-shelf-with-sparse-borrowing
- titulo: Cold start recommendations on a seed library shelf with sparse borrowing
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/cold-start-recommendations-on-a-seed-library-shelf-with-sparse-borrowing.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cold-start-recommendations-on-a-seed-library-shelf-with-sparse-borrowing.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cold-start-recommendations-on-a-seed-library-shelf-with-sparse-borrowing/

### FAIL conformal-prediction-intervals-for-river-level-forecasts-at-a-gauging-station
- titulo: Conformal prediction intervals for river level forecasts at a gauging station
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/conformal-prediction-intervals-for-river-level-forecasts-at-a-gauging-station.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/conformal-prediction-intervals-for-river-level-forecasts-at-a-gauging-station.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/conformal-prediction-intervals-for-river-level-forecasts-at-a-gauging-station/

### FAIL consistent-snapshots-across-canal-pump-controllers-during-a-storm-surge
- titulo: Consistent snapshots across canal pump controllers during a storm surge
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/consistent-snapshots-across-canal-pump-controllers-during-a-storm-surge.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/consistent-snapshots-across-canal-pump-controllers-during-a-storm-surge.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/consistent-snapshots-across-canal-pump-controllers-during-a-storm-surge/

### FAIL coverage-guided-fuzzing-of-a-midi-parser-for-a-community-orchestra-archive
- titulo: Coverage guided fuzzing of a MIDI parser for a community orchestra archive
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/coverage-guided-fuzzing-of-a-midi-parser-for-a-community-orchestra-archive.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/coverage-guided-fuzzing-of-a-midi-parser-for-a-community-orchestra-archive.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/coverage-guided-fuzzing-of-a-midi-parser-for-a-community-orchestra-archive/

### FAIL cuckoo-hashing-for-a-ferry-passenger-manifest-lookup-at-boarding
- titulo: Cuckoo hashing for a ferry passenger manifest lookup at boarding
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/cuckoo-hashing-for-a-ferry-passenger-manifest-lookup-at-boarding.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cuckoo-hashing-for-a-ferry-passenger-manifest-lookup-at-boarding.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cuckoo-hashing-for-a-ferry-passenger-manifest-lookup-at-boarding/

### FAIL d-star-lite-replanning-for-a-yard-rover-crossing-a-gravel-depot
- titulo: D star lite replanning for a yard rover crossing a gravel depot
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/d-star-lite-replanning-for-a-yard-rover-crossing-a-gravel-depot.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/d-star-lite-replanning-for-a-yard-rover-crossing-a-gravel-depot.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/d-star-lite-replanning-for-a-yard-rover-crossing-a-gravel-depot/

### FAIL dbscan-clustering-of-lightning-strikes-over-a-moorland-summer
- titulo: DBSCAN clustering of lightning strikes over a moorland summer
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/dbscan-clustering-of-lightning-strikes-over-a-moorland-summer.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/dbscan-clustering-of-lightning-strikes-over-a-moorland-summer.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/dbscan-clustering-of-lightning-strikes-over-a-moorland-summer/

### FAIL deadline-scheduling-for-a-robotic-arm-sorting-recycled-bottles-by-colour
- titulo: Deadline scheduling for a robotic arm sorting recycled bottles by colour
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/deadline-scheduling-for-a-robotic-arm-sorting-recycled-bottles-by-colour.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/deadline-scheduling-for-a-robotic-arm-sorting-recycled-bottles-by-colour.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/deadline-scheduling-for-a-robotic-arm-sorting-recycled-bottles-by-colour/

### FAIL disjoint-set-path-compression-grouping-connected-ponds-on-a-wetland-map
- titulo: Disjoint set path compression grouping connected ponds on a wetland map
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/disjoint-set-path-compression-grouping-connected-ponds-on-a-wetland-map.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/disjoint-set-path-compression-grouping-connected-ponds-on-a-wetland-map.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/disjoint-set-path-compression-grouping-connected-ponds-on-a-wetland-map/

### FAIL dynamic-time-warping-matching-whale-song-units-across-hydrophone-arrays
- titulo: Dynamic time warping matching whale song units across hydrophone arrays
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/dynamic-time-warping-matching-whale-song-units-across-hydrophone-arrays.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/dynamic-time-warping-matching-whale-song-units-across-hydrophone-arrays.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/dynamic-time-warping-matching-whale-song-units-across-hydrophone-arrays/

### FAIL federated-averaging-across-farm-weather-stations-that-guard-raw-readings
- titulo: Federated averaging across farm weather stations that guard raw readings
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/federated-averaging-across-farm-weather-stations-that-guard-raw-readings.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/federated-averaging-across-farm-weather-stations-that-guard-raw-readings.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/federated-averaging-across-farm-weather-stations-that-guard-raw-readings/

### FAIL fencing-tokens-and-zombie-writers-in-a-shared-greenhouse-controller-registry
- titulo: Fencing tokens and zombie writers in a shared greenhouse controller registry
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/fencing-tokens-and-zombie-writers-in-a-shared-greenhouse-controller-registry.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/fencing-tokens-and-zombie-writers-in-a-shared-greenhouse-controller-registry.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/fencing-tokens-and-zombie-writers-in-a-shared-greenhouse-controller-registry/

### FAIL gossip-membership-among-harbour-tide-sensors-mounted-on-solar-buoys
- titulo: Gossip membership among harbour tide sensors mounted on solar buoys
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/gossip-membership-among-harbour-tide-sensors-mounted-on-solar-buoys.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/gossip-membership-among-harbour-tide-sensors-mounted-on-solar-buoys.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/gossip-membership-among-harbour-tide-sensors-mounted-on-solar-buoys/

### FAIL hedged-requests-against-a-slow-satellite-image-tile-store-at-dawn
- titulo: Hedged requests against a slow satellite image tile store at dawn
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/hedged-requests-against-a-slow-satellite-image-tile-store-at-dawn.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/hedged-requests-against-a-slow-satellite-image-tile-store-at-dawn.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/hedged-requests-against-a-slow-satellite-image-tile-store-at-dawn/

### FAIL homomorphic-tallying-of-votes-in-a-residents-association-ballot
- titulo: Homomorphic tallying of votes in a residents association ballot
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/homomorphic-tallying-of-votes-in-a-residents-association-ballot.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/homomorphic-tallying-of-votes-in-a-residents-association-ballot.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/homomorphic-tallying-of-votes-in-a-residents-association-ballot/

### FAIL jittered-retry-delays-for-air-quality-sensors-reconnecting-after-a-power-outage
- titulo: Jittered retry delays for air quality sensors reconnecting after a power outage
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/jittered-retry-delays-for-air-quality-sensors-reconnecting-after-a-power-outage.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/jittered-retry-delays-for-air-quality-sensors-reconnecting-after-a-power-outage.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/jittered-retry-delays-for-air-quality-sensors-reconnecting-after-a-power-outage/

### FAIL kalman-gain-tuning-for-a-rowing-boat-track-smoothed-after-club-races
- titulo: Kalman gain tuning for a rowing boat track smoothed after club races
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/kalman-gain-tuning-for-a-rowing-boat-track-smoothed-after-club-races.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/kalman-gain-tuning-for-a-rowing-boat-track-smoothed-after-club-races.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/kalman-gain-tuning-for-a-rowing-boat-track-smoothed-after-club-races/

### FAIL knowledge-distillation-for-a-bird-call-recogniser-on-a-solar-recorder
- titulo: Knowledge distillation for a bird call recogniser on a solar recorder
- disciplina: Dragonfly Computer Science
- url: https://d-fly.pages.dev/papers/knowledge-distillation-for-a-bird-call-recogniser-on-a-solar-recorder.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/knowledge-distillation-for-a-bird-call-recogniser-on-a-solar-recorder.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/knowledge-distillation-for-a-bird-call-recogniser-on-a-solar-recorder/
