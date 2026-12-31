# Causal Inference

UCLA BIOSTAT M235 · MDSH · Winter 2027

- [Course website and weekly schedule](https://fbargaglistoffi.github.io/causal_inference_mdsh/)
- [Causal Research Incubator](research-incubator/) · Eight research tracks and datasets
- [Assignment 1 study pool](research-incubator/peer-review-studies/)
- [Assignments and grading](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html)

## Updating the website

The bookdown chapters and their order are listed in `_bookdown.yml`. Edit the corresponding `.Rmd` source. Each module has a separate commented slide link near the top. Replace the old URL with the approved deck, then remove the surrounding `<!--` and `-->` for that module only. The symposium link in `final_project.Rmd` is a placeholder until that file is ready.

Follow the lecture sequence and use the same worked examples in each module. Place all R examples in one closed `<details class="r-lab"><summary>Optional R programming</summary>` at the very end, after the project activity. Use static R code fences and close the panel with `</details>`. Students should be able to work through the lesson without opening it.

With Pandoc and the R packages `bookdown`, `xml2` and `jsonlite` installed, run `Rscript render.R` from the repository root. Preview the affected pages, then commit the sources and updated `docs/` files together. The build refreshes search, the sensitivity explorer and redirects for renamed pages.
