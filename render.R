# Run from the repository root. The build executes each module example to make its plot.
bookdown::render_book("index.Rmd", output_format = "bookdown::gitbook", clean = TRUE)
stopifnot(file.copy("sensitivity-analysis.Rhtml", "docs/sensitivity-analysis.html", overwrite = TRUE))
stopifnot(file.copy("study-intervals.Rhtml", "docs/study-intervals.html", overwrite = TRUE))

# Keep source code and package names out of the default lesson search results.
search_file <- "docs/search_index.json"
pages <- jsonlite::read_json(search_file, simplifyVector = FALSE)
pages <- Filter(function(row) row[[1]] != "404.html", pages)
# Use the rendered code as the single source for the .R download and copy buttons.
dir.create("docs/r", showWarnings = FALSE)
dir.create("docs/r/plots", showWarnings = FALSE)

# Run the same code students copy, with a fresh workspace and a consistent canvas.
example_figure <- function(code, heading, caption, path) {
  tmp <- tempfile(fileext = "-%03d.svg")
  pattern <- sub("%03d", "*", tmp, fixed = TRUE)
  on.exit(unlink(Sys.glob(pattern)))
  svglite::svglite(tmp, width = 6.4, height = 3.8, pointsize = 12, bg = "white")
  tryCatch({
    par(mar = c(3.7, 4.1, 1.4, 1.2), mgp = c(2.35, .65, 0), bty = "l", las = 1,
        col.axis = "#40566A", col.lab = "#24374B", fg = "#24374B", tcl = -.25)
    eval(parse(text = code), envir = new.env(parent = globalenv()))
  }, finally = dev.off())
  files <- Sys.glob(pattern)
  if (length(files) != 1L) stop("Expected one plot for ", heading)
  output <- file.path("docs", path)
  stopifnot(file.copy(files, output, overwrite = TRUE))
  url <- paste0(path, "?v=", substr(unname(tools::md5sum(output)), 1, 12))
  paste0('<figure class="r-plot"><a href="', url, '" target="_blank" rel="noopener" ',
         'title="Open full-size plot"><img src="', url, '" width="640" height="380" ',
         'loading="lazy" decoding="async" alt="Enlarge plot for ',
         htmltools::htmlEscape(heading, attribute = TRUE), '"></a><figcaption>',
         htmltools::htmlEscape(caption), '</figcaption></figure>')
}

lab_headers <- list()
for (i in seq_along(pages)) {
  page <- xml2::read_html(file.path("docs", pages[[i]][[1]]), encoding = "UTF-8")
  content <- xml2::xml_find_first(page, "//section[@id='section-']")
  stopifnot(!inherits(content, "xml_missing"))
  labs <- xml2::xml_find_all(content, ".//details[@class='r-lab']")
  # Each numbered module and the setup guide end with a single closed R menu.
  numbered <- length(xml2::xml_find_all(content, ".//h1/span[@class='header-section-number']")) > 0L
  if (numbered || pages[[i]][[1]] == "setup.html") {
    stopifnot(length(labs) == 1L,
              trimws(xml2::xml_text(xml2::xml_find_first(labs, "./summary"))) == "Optional R programming",
              !length(xml2::xml_find_all(labs, "following::*[ancestor::section[@id='section-']]")))
  }
  stopifnot(!length(xml2::xml_find_all(labs, "self::*[@open]")))
  if (numbered) {
    number <- as.integer(xml2::xml_text(xml2::xml_find_first(content, ".//h1/span[@class='header-section-number']")))
    title <- trimws(xml2::xml_text(xml2::xml_find_first(content, ".//h1")))
    blocks <- xml2::xml_find_all(labs, ".//pre/code")
    examples <- xml2::xml_find_all(labs, "./details[@class='r-example']")
    labels <- if (length(examples)) xml2::xml_find_all(examples, "./summary") else xml2::xml_find_all(labs, "./p/strong")
    n <- length(blocks)
    stopifnot(n > 0, length(labels) == n, !length(xml2::xml_find_all(examples, "self::*[@open]")))
    if (n > 1L) stopifnot(length(examples) == n, all(vapply(examples, function(e) length(xml2::xml_find_all(e, ".//pre")), integer(1)) == 1L))
    headings <- trimws(xml2::xml_text(labels))
    code <- xml2::xml_text(blocks)
    source_file <- list.files(pattern = sprintf("^%02d_.*[.]Rmd$", number))
    stopifnot(length(source_file) == 1L)
    source_lines <- readLines(source_file, encoding = "UTF-8")
    captions <- grep("^<!-- plot: .+ -->$", source_lines, value = TRUE)
    captions <- sub("^<!-- plot: (.+) -->$", "\\1", captions)
    stopifnot(length(captions) == n)
    figures <- vapply(seq_len(n), function(j) {
      example_figure(code[j], headings[j], captions[j], sprintf("r/plots/m%02d-%02d.svg", number, j))
    }, character(1))
    path <- sprintf("r/m235-module-%02d.R", number)
    sections <- sprintf("# %02d. %s ----\n%s", seq_len(n), headings, code)
    script <- c(paste("# UCLA BIOSTAT M235 |", title), "# Each example runs independently.",
                "", paste(sections, collapse = "\n\n"))
    writeLines(enc2utf8(script), file.path("docs", path), useBytes = TRUE)
    lab_headers[[pages[[i]][[1]]]] <- list(
      figures = figures,
      count = if (n == 1L) "1 example" else paste(n, "examples"),
      links = paste0('<div class="r-tools"><a href="setup.html#r-setup">R setup</a>',
        '<a class="r-download" download href="', path, '">',
        '<i class="fa fa-download" aria-hidden="true"></i> Download .R file</a></div>')
    )
  }
  xml2::xml_remove(labs)
  # Keep the optional answer check out of search previews.
  xml2::xml_remove(xml2::xml_find_all(content, ".//details[@id='results-check']"))
  stopifnot(!length(xml2::xml_find_all(content, ".//pre")))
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

# Refresh the stylesheet for returning students when the course design changes.
version <- substr(unname(tools::md5sum("docs/style.css")), 1, 12)
stopifnot(file.copy("r-labs.js", "docs/r-labs.js", overwrite = TRUE))
lab_js <- sprintf('<script src="r-labs.js?v=%s"></script>', substr(unname(tools::md5sum("r-labs.js")), 1, 12))
for (file in c(vapply(pages, function(x) x[[1]], character(1)), "404.html")) {
  path <- file.path("docs", file)
  html <- readLines(path, warn = FALSE, encoding = "UTF-8")
  stylesheet <- sprintf('href="style.css?v=%s"', version)
  html <- sub('href="style.css"', stylesheet, html, fixed = TRUE)
  # Replace the hover-only GitBook button on all pages, including initial navigation.
  html[grepl("/plugin-clipboard.js", html, fixed = TRUE)] <- lab_js
  header <- lab_headers[[file]]
  if (!is.null(header)) {
    pos <- which(trimws(html) == "Optional R programming")
    stopifnot(length(pos) == 1L, trimws(html[pos + 1L]) == "</summary>")
    html[pos] <- sprintf('<span>Optional R programming</span><span class="r-count">%s</span>', header$count)
    html <- append(html, header$links, after = pos + 1L)
    starts <- grep('<div class="sourceCode"', html, fixed = TRUE)
    stopifnot(length(starts) == length(header$figures))
    html[starts] <- paste(header$figures, html[starts], sep = "\n")
  }
  writeLines(enc2utf8(html), path, useBytes = TRUE)
}
