# Productivity

Output per hour worked since 1990 for the UK, the US, Western Europe and Australia, indexed to 2007 = 100, with a test of growth before and after 2007 and a comparison of the OECD and revised ONS series for the UK.

## Files

| File | What it is |
| --- | --- |
| `productivity.html` | The page. Self-contained; charts are embedded. |
| `productivity.Rmd` | Data download, calculations, charts and tables. |
| `build.R` | Knits the page. |
| `data/` | Copies of the last OECD and ONS downloads, used if either site is unreachable. |

## Reproduce

```sh
Rscript build.R
```

Needs R with `rmarkdown`, `dplyr`, `tidyr`, `ggplot2` and `jsonlite`, plus pandoc (the script uses the copy bundled with RStudio if pandoc is not on the PATH).

Sources: OECD Productivity Database (`DSD_PDB@DF_PDB`) and ONS series LZVB (output per hour worked, whole economy).
