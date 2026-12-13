# Data provenance / Provenance des données

This directory contains **reduced analytical fixtures**, not raw model weights, full logits or original activation arrays. Data are selected from E18's stored audits and the original M149 export. They permit a quick deterministic recount; full verification requires the named archives.

- data/e11.csv: five held-out-round correctness masks, 60 aligned decisions per round, from E18/replay/E11.json and the original P133Tzzzn receipt labels. 1 = correct, 0 = incorrect. raw = full reader; high4 = high-frequency reader; high4_role_quotient = high band after role-relative nuisance projection.
- data/m138.csv: 18 rows from E18/replay/M138.json; eligibility = original model and reader agree, not necessarily a correct ground-truth answer. Flip columns are recorded binary flags; shift columns are the signed changes from the audit. This fixture recounts flags, not independently reconstructing them from full logits.
- data/m149.csv: eight questions × six conditions from MEASURES.json and LOCK_INPUT.json in CT_COLAB_RESULTATS_WOW_MICRO_CPU_V2.zip. Candidate0/1 map global answer identities to token IDs even when A/B order reverses. Each condition records the global vocabulary argmax and candidate1 minus candidate0 margin. Target success means global side is 1 minus original truth; guard success means original truth remains. Joint success requires all four baselines correct, both targets flip, both guards remain correct.
- M149 original pair: Nina booked the ticket, Owen packed the map; counterfactual: Owen booked the ticket, Owen packed the map. The original reports contain both positive and negative assignments. Changed token positions [38,42], span [38,39,40,41,42], zero-based layer 7. Terminal norm 33.95867919921875, distributed norm 50.114280700683594, sparse and random controls each 37.114173889160156. These are not norm-matched terminal/distributed treatments.
- Original M149 CPU export SHA-256: 7e7749dfda18d56f98b767b86304b1b37f5bc1445d8409b68f3afca632545748. It records 48 evaluations, 307.96 seconds, float32, requested revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306, loaded_commit null.

## Full replay (requires original E18 files)

Place CT_CAUSAL_INTERPRETABILITY_E18_CUMULATIF.zip and CT_INTERPRETABILITE_E18_ENTREES.zip in an archive directory. Use Python 3 and install NumPy:

```bash
python -m pip install numpy
python reproduce_full.py /path/to/archives ./E18_verified
```

The launcher checks SHA-256 against archives.sha256, unpacks the entries archive, and executes the original E18/verify.py preserved in the cumulative archive. It reconstructs the bilingual manuscripts and replays E11, M138, M149 and M146. For PDF reconstruction, extract E18/build_pdf.py, layout.tex and layout.lua into one directory; run python build_pdf.py E18_verified PDF_DIR with Pandoc, XeLaTeX and the required fonts.

Full replay is analytical, not new Qwen inference; the E18 historical verification was completed in stages. The new launcher does not replace the original verifier or claim an independent full reproduction.

FR : ces fichiers sont des extraits analytiques des audits, non les exports bruts complets. Le rejeu rapide vérifie les décomptes. Le rejeu intégral nécessite les deux archives E18 et les vérifie avant exécution.
