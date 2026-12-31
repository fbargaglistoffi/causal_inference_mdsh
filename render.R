# Run from the repository root. R examples are optional, static code blocks.
bookdown::render_book("index.Rmd", output_format = "bookdown::gitbook", clean = TRUE)
stopifnot(file.copy("sensitivity-analysis.Rhtml", "docs/sensitivity-analysis.html", overwrite = TRUE))

# Keep source code and package names out of the default lesson search results.
search_file <- "docs/search_index.json"
pages <- jsonlite::read_json(search_file, simplifyVector = FALSE)
pages <- Filter(function(row) row[[1]] != "404.html", pages)
for (i in seq_along(pages)) {
  page <- xml2::read_html(file.path("docs", pages[[i]][[1]]), encoding = "UTF-8")
  content <- xml2::xml_find_first(page, "//section[@id='section-']")
  stopifnot(!inherits(content, "xml_missing"))
  labs <- xml2::xml_find_all(content, ".//details[@class='r-lab']")
  stopifnot(!length(xml2::xml_find_all(labs, "self::*[@open]")))
  xml2::xml_remove(labs)
  stopifnot(!length(xml2::xml_find_all(content, ".//pre/code[contains(@class,'sourceCode r')]")))
  pages[[i]][[3]] <- trimws(gsub("[[:space:]]+", " ", xml2::xml_text(content)))
}
jsonlite::write_json(pages, search_file, auto_unbox = TRUE)

# Keep bookmarks into earlier editions useful when a chapter changes its name.
aliases <- c(
  "effect-modification-and-interaction" = "effect-modification-and-mediation.html",
  "course-overview" = "index.html",
  "course-assessment" = "assignments.html",
  "class-materials" = "index.html#schedule",
  "presentation-of-final-projects" = "assignments.html#symposium",
  "final-project-presentations" = "assignments.html#symposium"
)
for (old in names(aliases)) {
  target <- aliases[[old]]
  stopifnot(file.exists(file.path("docs", sub("#.*", "", target))))
  writeLines(sprintf(paste0('<!doctype html><html lang="en"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<title>Causal Inference · BIOSTAT M235</title>',
    '<meta http-equiv="refresh" content="0;url=%s"><link rel="canonical" href="%s">',
    '</head><body><a href="%s">Continue to the current M235 course page</a></body></html>'),
    target, target, target), file.path("docs", paste0(old, ".html")))
}
