# BIOSTAT M235 | Optional checks for the eight research tracks
# Install once if needed with install.packages("sandwich").
# Rscript check_results.R                       # all tracks, public course data
# Rscript check_results.R 3                     # Chicago only
# Rscript check_results.R research-incubator 3  # local files, omit 3 for all
# Use the same classroom files and units as the course calculators.
# The intervals describe sampling uncertainty. Confounding and other bias can remain.

if (!requireNamespace("sandwich", quietly = TRUE)) stop('Run install.packages("sandwich") first.')
args <- commandArgs(trailingOnly = TRUE)
is_track <- grepl("^[1-8]$", args)
if (sum(is_track) > 1 || sum(!is_track) > 1 || any(!is_track & !dir.exists(args))) {
  stop("Provide at most one track number (1 to 8) and one research-incubator directory.")
}
tracks <- if (any(is_track)) as.integer(args[is_track]) else 1:8
root <- if (any(!is_track)) args[!is_track] else paste0(
  "https://raw.githubusercontent.com/fbargaglistoffi/causal_inference_mdsh/",
  "7a983ea4fae21de0777f90edd776ca71a7302f37/research-incubator")
folders <- c("01-air-pollution", "02-wildfire-smoke", "03-extreme-heat",
             "04-maternal-health", "05-healthcare-access", "06-camden-hotspotting",
             "07-smoking-cessation", "08-personalized-medicine")
units <- c("Annual age-adjusted deaths per 1,000 residents aged 65+",
           "Respiratory encounters per day", "Next-day nonaccidental deaths",
           "Preterm births, percentage points", "Preventable stays per 100,000 fee-for-service Medicare enrollees",
           "180-day readmission, percentage points", "12-month documented abstinence, percentage points",
           "30-day mortality, percentage points")

# Newey-West with Bartlett weights through 14 calendar days. Insert zero scores
# for days outside the analysis so that gaps between seasons stay intact.
daily_se <- function(fit, id) {
  day <- as.Date(sub("^[^_]+_", "", id))
  stopifnot(!anyNA(day), !anyDuplicated(day))
  influence <- sandwich::estfun(fit) %*% (sandwich::bread(fit)[, 2] / nobs(fit))
  s <- numeric(as.integer(max(day) - min(day)) + 1)
  s[as.integer(day - min(day)) + 1] <- influence
  v <- sum(s^2)
  for (k in 1:14) v <- v + 2 * (1 - k / 15) * sum(head(s, -k) * tail(s, -k))
  sqrt(v)
}

check_track <- function(i) {
  read_data <- function(name = "no_code.csv") {
    read.csv(file.path(root, folders[i], name), stringsAsFactors = FALSE)
  }
  d <- read_data()
  stopifnot(!anyNA(d), !anyDuplicated(d$unit_id), all(d[[2]] %in% 0:1))
  cat("\n", folders[i], " | ", units[i], "\n", sep = "")

  # The first three columns give the row ID, treatment and outcome.
  # Estimate the difference for treatment 1 minus 0 with equal row weights.
  model <- function(data, adjust = NULL, outcome = names(data)[3]) {
    fit <- lm(reformulate(c(names(data)[2], adjust), outcome), data, na.action = na.fail)
    critical <- qnorm(.975)
    if (i %in% c(1, 4, 5)) {
      state <- if (i == 4) data$state else substr(data$unit_id, 8, 9)
      se <- sqrt(sandwich::vcovCL(fit, cluster = state, type = "HC1", cadjust = TRUE)[2, 2])
      critical <- qt(.975, length(unique(state)) - 1)
    } else if (i %in% c(2, 3)) {
      se <- daily_se(fit, data$unit_id)
    } else {
      se <- sqrt(sandwich::vcovHC(fit, type = "HC1")[2, 2])
    }
    scale <- if (i >= 6) 100 else 1
    b <- unname(coef(fit)[2]) * scale
    half <- critical * se * scale
    c(n = nobs(fit), difference = b, lower95 = b - half, upper95 = b + half)
  }

  covariates <- function(x) names(x)[-(1:3)]
  if (i <= 3) {
    check <- read_data("check.csv")
    results <- rbind("Unadjusted" = model(d), "Adjusted" = model(d, covariates(d)))
    if (i == 1) {
      common <- d[d$unit_id %in% check$unit_id, ]
      results <- rbind(results, "2013-15, common sample" = model(common, covariates(common)),
                       "2009, common sample" = model(check, covariates(check)))
    } else {
      # The Chicago check removes a month, so it has one fewer indicator.
      results <- rbind(results, model(check, covariates(check)))
      rownames(results)[3] <- if (i == 2) "No Camp Fire windows" else "No July 1995 pairs"
    }
  } else if (i == 4) {
    stopifnot(all(table(d$county_fips, d$year) == 1))
    both <- tapply(d$pm25_mean_gt9, d$county_fips, function(x) length(unique(x)) == 2)
    cat(sum(both), "of", length(both), "counties cross the cutoff.\n")
    fixed <- c("factor(county_fips)", "factor(year)")
    results <- rbind("All counties" = model(d, fixed),
                     "Without California" = model(subset(d, state != "CA"), fixed))
  } else if (i == 5) {
    # Restore the earlier rate from per 1,000 to per 100,000 for comparison.
    baseline <- setdiff(covariates(d), "preventable_stays_2015_per_1000")
    d$prior <- 100 * d$preventable_stays_2015_per_1000
    d$state <- substr(d$unit_id, 8, 9)
    access <- function(x) rbind(
      "2015 unadjusted" = model(x, outcome = "prior"),
      "2019 unadjusted" = model(x),
      "2019 baseline" = model(x, baseline),
      "Add 2015 stays" = model(x, c(baseline, "prior")),
      "Also add state" = model(x, c(baseline, "prior", "factor(state)")))
    zero <- read_data("sources/physician_zeros_2016.csv")
    omit <- d$unit_id %in% sprintf("county_%05d", zero$county_fips)
    cat("Including", sum(omit), "counties reporting zero physicians\n")
    print(round(access(d), 4))
    cat("Excluding those counties\n")
    results <- access(d[!omit, ])
  } else if (i %in% c(6, 7)) {
    # Compare randomized offers regardless of uptake. In CARES, no test
    # means no documented pass. Actual smoking status is unknown.
    results <- rbind("Offer minus control" = model(d))
  } else {
    # SUPPORT is observational. The classroom file is restricted to age 65+.
    results <- rbind("Unadjusted" = model(d), "15 covariates" = model(d, covariates(d)))
  }
  print(round(results, 4))
}

for (i in tracks) check_track(i)
