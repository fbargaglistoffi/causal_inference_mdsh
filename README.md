# Causal Inference

UCLA BIOSTAT M235 · MDSH · Winter 2027

- [Course website and weekly schedule](https://fbargaglistoffi.github.io/causal_inference_mdsh/)
- [Causal Research Incubator](research-incubator/) · Eight research tracks and datasets
- [Causal Inference app](https://causalapp.streamlit.app/) · [Save an analysis report](https://fbargaglistoffi.github.io/causal_inference_mdsh/setup.html#browser-tools)
- [Classroom results](research-incubator/results.md) · [Optional R checks](research-incubator/check_results.R)
- [Assignment 1 study pool](research-incubator/peer-review-studies/)
- [Assignments and grading](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html)

## Final project

Use your causal diagram and the literature to justify your adjustment set. Discuss one additional baseline variable. See the [project requirements](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html#symposium) for observational studies and randomized offers. Adding an external variable is optional extra credit.

## Updating the website

The bookdown chapters and their order are listed in `_bookdown.yml`. Edit the corresponding `.Rmd` source. Each module has a separate commented slide link near the top. Replace the old URL with the approved deck, then remove the surrounding `<!--` and `-->` for that module only. The symposium link in `final_project.Rmd` is a placeholder until that file is ready.

Keep each module to links for readings, course materials and relevant tools. Place self-contained R examples in one closed `<details class="r-lab"><summary>Optional R programming</summary>` at the end of the module. When a module has multiple examples, wrap each one in a nested `<details class="r-example"><summary>Example title</summary>` with its own closing `</details>`. Add a short caption in `<!-- plot: What to notice in the plot. -->` before each R code fence. Each example should run independently and produce one plot. For a single example, use a bold title without another menu. Close the outer panel with `</details>`. The build runs the examples to generate SVG previews in `docs/r/plots/` and creates the downloadable scripts in `docs/r/` from the same code. Keep lecture notes and discussion prompts out of the resource list.

With Pandoc and the R packages `bookdown`, `xml2`, `jsonlite`, `htmltools`, `svglite`, `igraph` and `MatchIt` installed, run `Rscript render.R` from the repository root. Preview the affected pages, then commit the sources and updated `docs/` files together. The build refreshes search, the sensitivity explorer and redirects for renamed pages.

The [track calculator](study-intervals.Rhtml) reads the trial and SUPPORT files for Tracks 6–8, the classroom and check files for Tracks 1–3, the complete [Track 4 panel](research-incubator/04-maternal-health/) and the [Track 5 county files](research-incubator/05-healthcare-access/). When refreshing the panel, update the classroom CSV checksum in the calculator and its version prefix in the [R example](research-incubator/04-maternal-health/panel.R). For Track 5, keep the two file checksums and their [R version prefixes](research-incubator/05-healthcare-access/access.R) in sync with the [manifest](research-incubator/05-healthcare-access/validation.json). Keep variable names and calendar groups in sync with the builders for [air and smoke](research-incubator/scripts/build_air_smoke.py), [heat](research-incubator/scripts/build_heat.py) and the [county panel](research-incubator/scripts/build_county_projects.py). The book build copies the tool into `docs/` and includes `research-incubator/results.md` in a collapsed section. After a data update, run `Rscript research-incubator/check_results.R research-incubator` with the `sandwich` package installed. Check the results, update the data revision in the script and refresh the affected calculator checksums.
