# Knit build/productivity.Rmd -> productivity.html in the project folder.
# Run from the project folder:  Rscript build/build.R

# Outside RStudio, pandoc isn't on the PATH; borrow the copy bundled with RStudio.
if (!rmarkdown::pandoc_available()) {
  arch <- if (grepl("arm64|aarch64", R.version$arch)) "aarch64" else "x86_64"
  Sys.setenv(RSTUDIO_PANDOC = file.path(
    "/Applications/RStudio.app/Contents/Resources/app/quarto/bin/tools", arch
  ))
}

args <- commandArgs(FALSE)
here <- dirname(normalizePath(sub("^--file=", "", args[grep("^--file=", args)])))
rmarkdown::render(file.path(here, "productivity.Rmd"), output_file = "productivity.html",
                  output_dir = dirname(here))
