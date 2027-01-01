# BIOSTAT M235 | Track 4 | Optional R example
# Install once if needed: install.packages("sandwich")
# Run in RStudio, or use Rscript panel.R [path/to/no_code.csv].
args <- commandArgs(trailingOnly = TRUE)
file <- if (length(args)) args[1] else paste0(
  "https://raw.githubusercontent.com/fbargaglistoffi/causal_inference_mdsh/",
  "main/research-incubator/04-maternal-health/no_code.csv?v=a8ca02bb")
d <- read.csv(file, colClasses = c(county_fips = "character"))
stopifnot(nrow(d) == 5166, !anyNA(d), all(table(d$county_fips, d$year) == 1),
          all(d$pm25_lag1_exposure_year == d$year - 1),
          all(d$pm25_mean_gt9 == (d$pm25_lag1_ug_m3 > 9)))

# Check whether both exposure levels occur in each birth year.
print(with(d, table(year, pm25_mean_gt9)))
both <- tapply(d$pm25_mean_gt9, d$county_fips, function(x) length(unique(x)) == 2)
cat(sum(both), "counties have years in both groups.\n")

# Every county-year has equal weight. Retain counties that never cross the cutoff.
estimate <- function(data) {
  fit <- lm(preterm_birth_pct ~ pm25_mean_gt9 + factor(county_fips) + factor(year),
            data = data)
  b <- unname(coef(fit)["pm25_mean_gt9"])
  v <- sandwich::vcovCL(fit, cluster = data$state, type = "HC1", cadjust = TRUE)
  se <- sqrt(v["pm25_mean_gt9", "pm25_mean_gt9"])
  g <- length(unique(data$state))
  half <- qt(.975, df = g - 1) * se
  c(n = nrow(data), difference = b, lower = b - half, upper = b + half)
}
results <- rbind("All counties" = estimate(d),
                 "Without California" = estimate(subset(d, state != "CA")))
print(round(results, 4))

# Differences in percentage points with approximate state-clustered 95% intervals.
draw <- function(x) {
  old <- par(mar = c(4.2, 10.5, 2.8, 1.3), las = 1, bty = "n")
  on.exit(par(old))
  y <- c(2, 1)
  plot(x[, "difference"], y, type = "n", xlim = range(0, x[, c("lower", "upper")]),
       ylim = c(.5, 2.5), yaxt = "n", ylab = "",
       xlab = "Difference in preterm birth rates (percentage points)",
       main = "Prior-year PM2.5 above 9 vs. at or below 9")
  axis(2, at = y, labels = rownames(x), tick = FALSE, cex.axis = .85)
  abline(v = 0, lty = 2, col = "#52667a")
  segments(x[, "lower"], y, x[, "upper"], y, lwd = 3, col = "#006962")
  points(x[, "difference"], y, pch = 19, col = "#112f4a", cex = 1.3)
}
draw(results)
