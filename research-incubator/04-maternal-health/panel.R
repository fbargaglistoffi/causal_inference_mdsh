# BIOSTAT M235 | Track 4 | Optional R example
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
counts <- with(d, table(year, pm25_mean_gt9))
print(counts)
both <- tapply(d$pm25_mean_gt9, d$county_fips, function(x) length(unique(x)) == 2)
cat(sum(both), "counties have years in both groups.\n")

# How much within-county exposure variation is available for the comparison?
barplot(t(counts), col = c("#b8dcd8", "#124960"), border = NA,
        main = "Prior-year PM2.5 exposure by birth year",
        xlab = "Birth year", ylab = "Number of counties", ylim = c(0, 700),
        legend.text = c("At or below 9", "Above 9"),
        args.legend = list(x = "top", horiz = TRUE, bty = "n", title = "PM2.5 (micrograms per cubic meter)"))
