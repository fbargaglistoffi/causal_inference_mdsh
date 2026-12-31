# Causal Inference

UCLA BIOSTAT M235 · MDSH · Winter 2027

- [Course website and weekly schedule](https://fbargaglistoffi.github.io/causal_inference_mdsh/)
- [Causal Research Incubator](research-incubator/) · Eight research tracks and datasets
- [Assignment 1 study pool](research-incubator/peer-review-studies/)
- [Assignments and grading](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html)

## Updating the website

The bookdown chapters and their order are listed in `_bookdown.yml`. Edit the corresponding `.Rmd` source. Each module has a separate commented slide link near the top. Replace the old URL with the approved deck, then remove the surrounding `<!--` and `-->` for that module only. The symposium link in `final_project.Rmd` is a placeholder until that file is ready.

Keep each module to links for readings, course materials and relevant tools. Place self-contained R examples in one closed `<details class="r-lab"><summary>Optional R programming</summary>` at the end of the module. When a module has multiple examples, wrap each one in a nested `<details class="r-example"><summary>Example title</summary>` with its own closing `</details>`. Use one static R code fence per example. For a single example, use a bold title without another menu. Close the outer panel with `</details>`. The build generates the downloadable scripts in `docs/r/` from the same code. Keep lecture notes and discussion prompts out of the resource list.

With Pandoc and the R packages `bookdown`, `xml2` and `jsonlite` installed, run `Rscript render.R` from the repository root. Preview the affected pages, then commit the sources and updated `docs/` files together. The build refreshes search, the sensitivity explorer and redirects for renamed pages.
