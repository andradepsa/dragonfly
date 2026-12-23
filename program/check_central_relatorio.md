# Relatorio de erros - check_central v2

Data/hora: 2026-12-23 03:44:08 -03 (America/Sao_Paulo)

## Entrada
- central: https://d-fly.pages.dev
- lote_conferido: 25
- catalogo_total: 10229
- recent: 25
- slugs: 
- ordem: indexador primeiro, verificador depois; sem disparo manual do indexador

## Saida / resumo
- conferidas: 25
- passaram: 0
- falharam: 25
- restantes: 6231

## Prova
- resultado: RESULT: 0/25 passed, 25 failed, remaining needing check: 6231
- arquivos: program/check_central_relatorio.json + program/check_central_relatorio.md
- estado: program/check_central_state.json

## Erro exato por pagina
### FAIL alderfly-sialis-larvae-mud-bottoms
- titulo: Alderflies: Sialis larvae breathing through abdominal filaments in mud
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/alderfly-sialis-larvae-mud-bottoms.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/alderfly-sialis-larvae-mud-bottoms.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/alderfly-sialis-larvae-mud-bottoms/

### FAIL amblypygid-whip-spider-antenniform-legs
- titulo: Amblypygids: whip spiders feeling the dark with antenniform legs
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/amblypygid-whip-spider-antenniform-legs.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/amblypygid-whip-spider-antenniform-legs.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/amblypygid-whip-spider-antenniform-legs/

### FAIL anthopleura-aggregating-anemone-clonal-wars
- titulo: Anthopleura: aggregating anemones waging clonal border wars
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/anthopleura-aggregating-anemone-clonal-wars.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/anthopleura-aggregating-anemone-clonal-wars.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/anthopleura-aggregating-anemone-clonal-wars/

### FAIL branchiuran-argulus-fish-lice-suckers
- titulo: Branchiurans: Argulus fish lice, suction cups and host switching
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/branchiuran-argulus-fish-lice-suckers.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/branchiuran-argulus-fish-lice-suckers.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/branchiuran-argulus-fish-lice-suckers/

### FAIL cassiopea-upside-down-jellyfish-mangroves
- titulo: Cassiopea: upside-down jellyfish farming algae in mangrove shallows
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cassiopea-upside-down-jellyfish-mangroves.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cassiopea-upside-down-jellyfish-mangroves.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cassiopea-upside-down-jellyfish-mangroves/

### FAIL cerianthid-tube-anemone-burrows
- titulo: Cerianthids: tube anemones in felt-like burrows on soft seabeds
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cerianthid-tube-anemone-burrows.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cerianthid-tube-anemone-burrows.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cerianthid-tube-anemone-burrows/

### FAIL clam-shrimp-conchostracan-temporary-waters
- titulo: Clam shrimps: bivalved conchostracans filtering temporary waters
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/clam-shrimp-conchostracan-temporary-waters.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/clam-shrimp-conchostracan-temporary-waters.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/clam-shrimp-conchostracan-temporary-waters/

### FAIL corallimorpharian-mushroom-anemone-reefs
- titulo: Corallimorpharians: mushroom anemones between corals and anemones
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/corallimorpharian-mushroom-anemone-reefs.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/corallimorpharian-mushroom-anemone-reefs.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/corallimorpharian-mushroom-anemone-reefs/

### FAIL cranchiid-glass-squid-transparency-buoyancy
- titulo: Cranchiid glass squids: transparency, ammonium buoyancy and deep drift
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cranchiid-glass-squid-transparency-buoyancy.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cranchiid-glass-squid-transparency-buoyancy.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cranchiid-glass-squid-transparency-buoyancy/

### FAIL cumacean-comma-shrimp-sediment-plankton
- titulo: Cumaceans: comma shrimps emerging from sediment at night
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cumacean-comma-shrimp-sediment-plankton.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cumacean-comma-shrimp-sediment-plankton.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cumacean-comma-shrimp-sediment-plankton/

### FAIL cycliophoran-symbion-lobster-mouthparts
- titulo: Cycliophorans: Symbion on lobster mouthparts and a baroque life cycle
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cycliophoran-symbion-lobster-mouthparts.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cycliophoran-symbion-lobster-mouthparts.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cycliophoran-symbion-lobster-mouthparts/

### FAIL dipluran-two-pronged-bristletail-soil
- titulo: Diplurans: two-pronged bristletails sensing soil with cerci
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/dipluran-two-pronged-bristletail-soil.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/dipluran-two-pronged-bristletail-soil.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/dipluran-two-pronged-bristletail-soil/

### FAIL echiuran-spoon-worm-proboscis-sediment
- titulo: Echiurans: spoon worms sweeping sediment with a grooved proboscis
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/echiuran-spoon-worm-proboscis-sediment.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/echiuran-spoon-worm-proboscis-sediment.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/echiuran-spoon-worm-proboscis-sediment/

### FAIL entoproct-kamptozoan-stalked-filter-feeders
- titulo: Entoprocts: stalked kamptozoans filtering water with anus inside the crown
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/entoproct-kamptozoan-stalked-filter-feeders.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/entoproct-kamptozoan-stalked-filter-feeders.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/entoproct-kamptozoan-stalked-filter-feeders/

### FAIL gastrotrich-interstitial-sand-grains-cilia
- titulo: Gastrotrichs between sand grains: cilia, adhesive tubes and interstitial life
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/gastrotrich-interstitial-sand-grains-cilia.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/gastrotrich-interstitial-sand-grains-cilia.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/gastrotrich-interstitial-sand-grains-cilia/

### FAIL gnathostomulid-jaw-worm-sulfidic-sand
- titulo: Gnathostomulids: jaw worms grazing microbes in sulfidic sand
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/gnathostomulid-jaw-worm-sulfidic-sand.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/gnathostomulid-jaw-worm-sulfidic-sand.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/gnathostomulid-jaw-worm-sulfidic-sand/

### FAIL grylloblattid-ice-crawler-mountain-snowfields
- titulo: Grylloblattids: ice crawlers hunting at the edge of mountain snowfields
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/grylloblattid-ice-crawler-mountain-snowfields.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/grylloblattid-ice-crawler-mountain-snowfields.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/grylloblattid-ice-crawler-mountain-snowfields/

### FAIL amborella-trichopoda-new-caledonia-flowering-plant-sister
- titulo: Amborella trichopoda in New Caledonia and the sister lineage of flowering plants
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/amborella-trichopoda-new-caledonia-flowering-plant-sister.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/amborella-trichopoda-new-caledonia-flowering-plant-sister.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/amborella-trichopoda-new-caledonia-flowering-plant-sister/

### FAIL blastocladiella-emersonii-zoospores-pond-fungi-life-cycle
- titulo: Blastocladiella emersonii swims as zoospores between pond substrates
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/blastocladiella-emersonii-zoospores-pond-fungi-life-cycle.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/blastocladiella-emersonii-zoospores-pond-fungi-life-cycle.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/blastocladiella-emersonii-zoospores-pond-fungi-life-cycle/

### FAIL byblis-liniflora-rainbow-plant-sticky-tentacles-australia
- titulo: Byblis liniflora rainbow plant traps insects on sticky tentacles in northern Australia
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/byblis-liniflora-rainbow-plant-sticky-tentacles-australia.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/byblis-liniflora-rainbow-plant-sticky-tentacles-australia.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/byblis-liniflora-rainbow-plant-sticky-tentacles-australia/

### FAIL cephalotus-follicularis-albany-pitcher-plant-swamp-australia
- titulo: Cephalotus follicularis Albany pitcher plant hunts ants in swampy Australian heath
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cephalotus-follicularis-albany-pitcher-plant-swamp-australia.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cephalotus-follicularis-albany-pitcher-plant-swamp-australia.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cephalotus-follicularis-albany-pitcher-plant-swamp-australia/

### FAIL cetraria-islandica-iceland-moss-tundra-edible-lichen
- titulo: Cetraria islandica Iceland moss sustains tundra food webs and northern traditions
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cetraria-islandica-iceland-moss-tundra-edible-lichen.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cetraria-islandica-iceland-moss-tundra-edible-lichen.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cetraria-islandica-iceland-moss-tundra-edible-lichen/

### FAIL chaetoceros-debilis-diatom-chains-setae-cold-seas
- titulo: Chaetoceros debilis diatom chains bristle with setae in cold seas
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/chaetoceros-debilis-diatom-chains-setae-cold-seas.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/chaetoceros-debilis-diatom-chains-setae-cold-seas.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/chaetoceros-debilis-diatom-chains-setae-cold-seas/

### FAIL chrysothrix-candelaris-sulphur-dust-lichen-old-oaks
- titulo: Chrysothrix candelaris sulphur dust lichen paints old oaks bright yellow
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/chrysothrix-candelaris-sulphur-dust-lichen-old-oaks.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/chrysothrix-candelaris-sulphur-dust-lichen-old-oaks.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/chrysothrix-candelaris-sulphur-dust-lichen-old-oaks/

### FAIL cladophora-glomerata-blanket-weed-river-nutrient-indicator
- titulo: Cladophora glomerata blanket weed signals nutrient enrichment in rivers and lakes
- disciplina: Dragonfly Biology
- url: https://d-fly.pages.dev/papers/cladophora-glomerata-blanket-weed-river-nutrient-indicator.html
- erro: paper JSON wrong content-type (text/html; charset=utf-8) at https://d-fly.pages.dev/data/cladophora-glomerata-blanket-weed-river-nutrient-indicator.json (central served non-JSON, e.g. SPA HTML, where data/<slug>.json should be; worker throws Error 1101)
- erro: central page HTTP 404  at https://d-fly.pages.dev/articles/cladophora-glomerata-blanket-weed-river-nutrient-indicator/
