# BIOSTAT M235 | Track 5 | Optional R example
# Install once if needed: install.packages("sandwich")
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

# Both plotted outcomes use the same units. Only the app covariate was rescaled.
d$prior <- 100 * d$preventable_stays_2015_per_1000
d$current <- d$preventable_stays_per_100k
d$low <- d$primary_care_lt60
print(table(d$low))
print(aggregate(cbind(prior, current) ~ low, d, mean))

# Use the same counties throughout. The last model adds state indicators.
baseline <- c("saipe_median_household_income_kusd", "saipe_poverty_pct_all_ages",
              "acs5_bachelors_plus_pct_25plus", "age65plus_pct", "smoking_pct",
              "nh_black_pct", "hispanic_pct", "uninsured_under65_pct", "unemployment_pct")
compare <- function(outcome, adjust = NULL) {
  fit <- lm(reformulate(c("low", adjust), outcome), data = d, na.action = na.fail)
  b <- unname(coef(fit)["low"])
  v <- sandwich::vcovCL(fit, cluster = d$state, type = "HC1", cadjust = TRUE)
  half <- qt(.975, df = length(unique(d$state)) - 1) * sqrt(v["low", "low"])
  c(difference = b, lower = b - half, upper = b + half)
}
results <- rbind("2015 unadjusted" = compare("prior"),
                 "2019 unadjusted" = compare("current"),
                 "2019 baseline" = compare("current", baseline),
                 "Add 2015 stays" = compare("current", c(baseline, "prior")),
                 "Also add state" = compare("current", c(baseline, "prior", "factor(state)")))
print(round(results, 2))

# The 2015 gap is descriptive. Physician supply may have differed before 2016.
draw <- function(x) {
  old <- par(mar = c(4.2, 9.5, 2.8, 1.3), las = 1, bty = "n")
  on.exit(par(old))
  y <- rev(seq_len(nrow(x)))
  plot(x[, "difference"], y, type = "n", xlim = range(0, x[, c("lower", "upper")]),
       ylim = c(.5, 5.5), yaxt = "n", ylab = "",
       xlab = "Stays per 100,000 Medicare enrollees",
       main = "Lower minus higher physician supply")
  axis(2, at = y, labels = rownames(x), tick = FALSE, cex.axis = .82)
  abline(v = 0, lty = 2, col = "#52667a")
  segments(x[, "lower"], y, x[, "upper"], y, lwd = 3, col = "#006962")
  points(x[, "difference"], y, pch = 19, col = "#112f4a", cex = 1.2)
}
draw(results)
