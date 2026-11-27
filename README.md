# Productivity, bank concentration and Basel III

Open `productivity.html`. It covers output per hour since 1990 for the UK, the US, Western Europe and Australia, how much of each country's credit ran through its five largest banks, real credit before and after Basel III, and the literature.

## Files

| File | What it is |
| --- | --- |
| `productivity.html` | The page. Self-contained; charts are embedded. |
| `lending_paper.pdf` | Longer paper: did Basel III reduce total credit? |
| `lending_blog.html` | Short summary of the longer paper. |
| `index.html` | Redirects to `productivity.html`. |
| `build/` | Everything needed to rebuild the above. |

Inside `build/`:

| File | What it is |
| --- | --- |
| `productivity.Rmd` | Data download, calculations, charts and tables for the page. |
| `build.R` | Knits the page. |
| `data/` | Copies of the last downloads, used if a source is unreachable, and the calculated values. |
| `data_log.md` | Source, definition and pull date for each series, and anything substituted. |
| `figures/` | The page's figures as PNG and SVG. |
| `lending/` | Source of the longer paper and its summary; see its own README. |

## Rebuild

```sh
Rscript build/build.R
```

Needs R with `rmarkdown`, `dplyr`, `tidyr`, `ggplot2`, `jsonlite`, `readxl` and `svglite`, plus pandoc (the script uses the copy bundled with RStudio if pandoc is not on the PATH).

The source documents the longer paper cites are not in the repository; `build/lending/sources/manifest.csv` lists where each came from.

Sources: OECD Productivity Database and Economic Outlook, ONS series LZVB, BIS total credit statistics and consumer prices, ECB structural indicators and the BIS CGFS Papers No 60 dataset; see `build/data_log.md`.
