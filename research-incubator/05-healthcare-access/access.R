# BIOSTAT M235 | Track 5 | Optional R example
# Source this script in RStudio or run Rscript access.R [local Track 5 folder].
# Set include_zero to FALSE to repeat the analysis without zero-physician counties.
include_zero <- TRUE
args <- commandArgs(trailingOnly = TRUE)
root <- paste0("https://raw.githubusercontent.com/fbargaglistoffi/",
               "causal_inference_mdsh/main/research-incubator/05-healthcare-access/")
source_file <- function(path, version) {
  if (length(args)) return(file.path(args[1], path))
  paste0(root, path, "?v=", version)
}
d <- read.csv(source_file("no_code.csv", "b6f09809"))
zeros <- read.csv(source_file("sources/physician_zeros_2016.csv", "3c340f7a"),
                  colClasses = c(county_fips = "character"))
d$state <- substr(d$unit_id, 8, 9)
d$zero <- d$unit_id %in% paste0("county_", zeros$county_fips)
stopifnot(nrow(d) == 3059, !anyNA(d), !anyDuplicated(d$unit_id),
          sum(d$zero) == 168, all(d$primary_care_lt60[d$zero] == 1))
if (!include_zero) d <- d[!d$zero, ]

# Do the two groups include counties with similar baseline poverty rates?
supply <- factor(d$primary_care_lt60, levels = c(1, 0),
                 labels = c("Fewer than 60", "At least 60"))
print(table(supply))
boxplot(d$saipe_poverty_pct_all_ages ~ supply, col = c("#b8dcd8", "#69b4b0"),
        border = "#124960", ylab = "Baseline poverty rate (%)",
        xlab = "Primary care physicians per 100,000 residents",
        main = "Baseline poverty by physician supply", bty = "n")
