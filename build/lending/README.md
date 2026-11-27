# Did Basel III reduce total credit?

Revised 27 November 2026. The active paper and blog focus on total credit after substitution. The earlier country/concentration analysis is preserved only in `archive/2026-11-26/`.

- `paper.pdf`: working-paper-style research synthesis.
- `blog.html`: concise summary in the repository's existing article style, with a model-results table.
- `paper.tex` and `blog.template.html`: editable sources.
- `analysis/evidence.csv`: evidence, source locations, coverage and identification limits.
- `tables/model_accounting.csv`: reconstructed bank/total-credit and replacement calculations.
- `tables/bcbs_audit.csv`: three year-five CET1 estimates and approximate confidence intervals.
- `sources/manifest.csv`: public PDF versions, original links and SHA-256 hashes.
- `analysis/validation.json`: build and document checks.

The balance of evidence favours a negative transition effect, clearest for exposed European firms. Complete replacement was not universal: some exposed firms still lost credit after switching lenders. Empirical migration and model results show that substitution can substantially reduce the aggregate loss. The evidence does not identify the sign or size of the worldwide total-credit effect. The paper distinguishes observed outcomes, relative causal estimates, capital-ratio associations and model counterfactuals.

## Rebuild

From this directory, use the supplied environment:

```sh
.venv/bin/python build.py
```

For a fresh environment, install `requirements.txt` and Tectonic (the supplied local binary is `.tools/tectonic`). The initial Tectonic run may need network access for its TeX bundle. Subsequent builds use the cache. `build.py` regenerates the figure, calculations, PDF and HTML, then validates arithmetic, source hashes, citations and local links. Browser screenshots use Playwright and local Chrome separately; they are not required for rebuilding.

The numerical work reconstructs published tables; confidential bank/firm regressions are not replicated. Model replacement figures are not empirical estimates of the actual aggregate Basel III effect. This is a targeted evidence synthesis, not an exhaustive systematic review or an NBER publication.

Retrieved primary documents are retained for local verification. Consult their original links and reuse terms when distributing materials. Source files from the previous version remain available, including documents no longer cited in the revised paper; the evidence ledger identifies those used now.
