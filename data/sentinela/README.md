# Sentinela do JSON (standalone, separate from production)

Folder of the central verifier/corrector, inside the JSON folder (`data/`).
Program: `program/check_central.py` (+ vendored `json-repair` 0.64.0, MIT,
in `program/vendor/json_repair/`). History: `program/check_central_state.json`.
Broken paper JSON corrected by json-repair is saved in `corrigidos/<slug>.json`.
Nothing in production calls this; disabling it cannot affect publishing.
