# Knit productivity.Rmd -> productivity.html
# Run from this folder:  Rscript build.R

# Outside RStudio, pandoc isn't on the PATH; borrow the copy bundled with RStudio.
if (!rmarkdown::pandoc_available()) {
  arch <- if (grepl("arm64|aarch64", R.version$arch)) "aarch64" else "x86_64"
  Sys.setenv(RSTUDIO_PANDOC = file.path(
    "/Applications/RStudio.app/Contents/Resources/app/quarto/bin/tools", arch
  ))
}

rmarkdown::render("productivity.Rmd", output_file = "productivity.html")
