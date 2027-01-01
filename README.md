# Causal Inference

UCLA BIOSTAT M235 · MDSH · Winter 2027

- [Course modules and project deadlines](https://fbargaglistoffi.github.io/causal_inference_mdsh/)
- [Causal Research Incubator](research-incubator/) · Eight research tracks and datasets
- [Causal Inference app](https://causalapp.streamlit.app/) · [Save an analysis report](https://fbargaglistoffi.github.io/causal_inference_mdsh/setup.html#browser-tools)
- [Classroom results](research-incubator/results.md) · [Optional R checks](research-incubator/check_results.R)
- [Homework 1 reading pool](research-incubator/peer-review-studies/)
- [Assignments and grading](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html)

## Course milestones

The seven modules span nine teaching weeks. The pace is flexible.

- **Week 2.** Form a team of three or four, choose a track, rank two papers and set up GitHub.
- **Week 3 · [Homework 1](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html#assignment-1).** Submit a team research proposal (up to two pages, excluding references) and an individual paper appraisal of up to 400 words.
- **Week 6 · [Homework 2](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html#assignment-2).** Submit a team protocol (up to three pages, excluding references) with a causal diagram, adjustment plan and descriptive checks. Individually, explain the main threat to identification and how to address it.
- **Week 9.** Reproduce another team’s result and exchange feedback.
- **Week 10.** Submit your final report and present your findings.

## Final project

Use one practiced method. Report the estimate, units and 95% confidence interval. Discuss effect modification and mediation conceptually. Use your causal diagram and the literature to justify your adjustment set. Discuss one additional baseline variable. See the [project requirements](https://fbargaglistoffi.github.io/causal_inference_mdsh/assignments.html#symposium) for observational studies and randomized offers. Adding an external variable is optional extra credit.

## Updating the website

The bookdown chapters and their order are listed in `_bookdown.yml`. Edit the corresponding `.Rmd` source. Each module has a separate commented slide link near the top. Replace the old URL with the approved deck, then remove the surrounding `<!--` and `-->` for that module only. The symposium link in `final_project.Rmd` is a placeholder until that file is ready.

Keep each module to links for readings, course materials and relevant tools. Place self-contained R examples in one closed `<details class="r-lab"><summary>Optional R programming</summary>` at the end of the module. When a module has multiple examples, wrap each one in a nested `<details class="r-example"><summary>Example title</summary>` with its own closing `</details>`. Add a short caption in `<!-- plot: What to notice in the plot. -->` before each R code fence. Each example should run independently and produce one plot. For a single example, use a bold title without another menu. Close the outer panel with `</details>`. The build runs the examples to generate SVG previews in `docs/r/plots/` and creates the downloadable scripts in `docs/r/` from the same code. Keep lecture notes and discussion prompts out of the resource list.

With Pandoc and the R packages `bookdown`, `xml2`, `jsonlite`, `htmltools`, `svglite`, `igraph` and `MatchIt` installed, run `Rscript render.R` from the repository root. Preview the affected pages, then commit the sources and updated `docs/` files together. The build refreshes search, the sensitivity explorer and redirects for renamed pages.

The [track calculator](study-intervals.Rhtml) reads the trial and SUPPORT files for Tracks 6–8, the classroom and check files for Tracks 1–3, the complete [Track 4 panel](research-incubator/04-maternal-health/) and the [Track 5 county files](research-incubator/05-healthcare-access/). When refreshing the panel, update the classroom CSV checksum in the calculator and its version prefix in the [R example](research-incubator/04-maternal-health/panel.R). For Track 5, keep the two file checksums and their [R version prefixes](research-incubator/05-healthcare-access/access.R) in sync with the [manifest](research-incubator/05-healthcare-access/validation.json). Keep variable names and calendar groups in sync with the builders for [air and smoke](research-incubator/scripts/build_air_smoke.py), [heat](research-incubator/scripts/build_heat.py) and the [county panel](research-incubator/scripts/build_county_projects.py). The book build copies the tool into `docs/`. Keep the reference estimates off the website. After a data update, run `Rscript research-incubator/check_results.R research-incubator` with the `sandwich` package installed. Check the results, update the data revision in the script and refresh the affected calculator checksums.
