# P0 scripts

The scripts that fill the P0 tables (`../p0_A_tables.md`, `../p0_B_tables.md`) from existing run rows. They are read only (CPU, `qcbobs.readout.rows`).
Their printed outputs and CSVs are in `runs/ST24_20261207_001/p0/` (outside git); run them from that folder.

| script | table |
|---|---|
| recount.py, detail.py, e10ff.py | 1-a recount (.5 vs .8), 1-c |
| xi_o5.py, xi_variants.py | 2-c ξ-robustness, O5 sharpness |
| type_min.py, layer_loc.py, per_model.py | 1-b switch table (type-level minimal sets, layer localization, per model) |
