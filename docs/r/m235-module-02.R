# UCLA BIOSTAT M235 | 2 Randomized Controlled Trials
# Each example runs independently.

# 01. Assignment and baseline balance ----
set.seed(42)
n <- 2000
baseline <- rnorm(n, 130, 15)
y0 <- baseline + rnorm(n, sd = 5)
y1 <- y0 - 10

selected <- runif(n) < plogis((baseline - 130) / 15)
random <- runif(n) < 0.5
difference <- function(y, treated) mean(y[treated]) - mean(y[!treated])

compare <- function(treated) {
  observed <- ifelse(treated, y1, y0)
  c(baseline_gap = difference(baseline, treated),
    estimated_effect = difference(observed, treated))
}
gaps <- rbind(Selected = compare(selected), Randomized = compare(random))
gaps

colors <- c("#126290", "#00766C")
plot(1:2, gaps[1, ], type = "n", xlim = c(0.8, 2.8), ylim = c(-13, 15),
     xaxt = "n", xlab = "", ylab = "Drug minus placebo (mmHg)")
axis(1, at = 1:2, labels = c("Baseline", "Follow-up"))
abline(h = 0, col = "#D2DEE6")
abline(h = -10, col = "#B74827", lty = 2)
text(1, -10, "True effect", pos = 3, col = "#B74827")
for (i in 1:2) {
  lines(1:2, gaps[i, ], type = "b", pch = 19, lwd = 2, col = colors[i])
  text(2, gaps[i, 2] + 0.6, rownames(gaps)[i], pos = 4, col = colors[i])
}

# 02. Confidence intervals ----
set.seed(42)
n <- 2000
baseline <- rnorm(n, 130, 15)
y0 <- baseline + rnorm(n, sd = 5)
y1 <- y0 - 10
invisible(runif(n))  # Skip the nonrandom assignment draw to reproduce the same trial.
random <- runif(n) < 0.5
drug <- y1[random]
placebo <- y0[!random]
estimate <- mean(drug) - mean(placebo)
se <- sqrt(var(drug) / length(drug) + var(placebo) / length(placebo))
intervals <- rbind(Normal = estimate + c(-1, 1) * 1.96 * se,
                   Welch = t.test(drug, placebo)$conf.int)
intervals

rows <- c(2, 1)
colors <- c("#126290", "#00766C")
plot(rep(estimate, 2), rows, type = "n", xlim = c(-11, -7.5),
     ylim = c(0.5, 2.7), yaxt = "n", ylab = "", xlab = "Drug minus placebo (mmHg)")
abline(v = -10, col = "#B74827", lty = 2)
text(-10, 2.5, "True effect", pos = 4, col = "#B74827")
segments(intervals[, 1], rows, intervals[, 2], rows, col = colors, lwd = 3)
points(rep(estimate, 2), rows, col = colors, pch = 19, cex = 1.4)
text(estimate, rows, rownames(intervals), pos = 3, offset = 0.8, col = colors)

# 03. Repeated randomization ----
set.seed(42)
n <- 2000
baseline <- rnorm(n, 130, 15)
y0 <- baseline + rnorm(n, sd = 5)
y1 <- y0 - 10
invisible(runif(n))  # Skip the nonrandom assignment draw to reproduce the same trial.
random <- runif(n) < 0.5
drug <- y1[random]
placebo <- y0[!random]
se <- sqrt(var(drug) / length(drug) + var(placebo) / length(placebo))

estimates <- replicate(1000, {
  treated <- runif(n) < 0.5
  mean(y1[treated]) - mean(y0[!treated])
})
c(average = mean(estimates), spread = sd(estimates), single_trial_se = se)
hist(estimates, breaks = 30, main = "", border = "white", col = "#126290",
     xlab = "Estimated effect (mmHg)", ylab = "Number of trials")
abline(v = -10, col = "#B74827", lwd = 2)
mtext("True effect", side = 3, at = -10, col = "#B74827")

# 04. Sample size and clinical importance ----
set.seed(42)
trial <- function(per_group, effect) {
  drug <- rnorm(per_group, 130 + effect, 15)
  placebo <- rnorm(per_group, 130, 15)
  test <- t.test(drug, placebo)
  c(estimate = mean(drug) - mean(placebo), lower = test$conf.int[1],
    upper = test$conf.int[2], p = test$p.value)
}
results <- rbind(large_trial = trial(5000, -0.5),
                 small_trial = trial(20, -0.5),
                 larger_effect = trial(20, -15))
results

rows <- 3:1
labels <- c("5,000 per arm, true effect −0.5", "20 per arm, true effect −0.5",
            "20 per arm, true effect −15")
plot(results[, "estimate"], rows, type = "n", xlim = c(-30, 5),
     ylim = c(0.6, 3.6), yaxt = "n", ylab = "", xlab = "Drug minus placebo (mmHg)")
abline(v = 0, col = "#B74827", lty = 2)
text(-30, rows + 0.27, labels, adj = 0)
segments(results[, "lower"], rows, results[, "upper"], rows, col = "#126290", lwd = 3)
points(results[, "estimate"], rows, pch = 19, col = "#126290", cex = 1.3)

# 05. Health insurance lottery ----
set.seed(2008)
offered <- runif(10000) < 0.5
enrolled <- offered & runif(10000) < 0.6
visit <- rbinom(10000, 1, 0.50 + 0.08 * enrolled)
debt <- rbinom(10000, 1, 0.30 - 0.05 * enrolled)

itt <- function(outcome) {
  test <- t.test(outcome[offered], outcome[!offered])
  100 * c(estimate = mean(outcome[offered]) - mean(outcome[!offered]),
          lower = test$conf.int[1], upper = test$conf.int[2])
}
results <- rbind(doctor_visit = itt(visit), medical_debt = itt(debt))
results

rows <- c(2, 1)
colors <- c("#126290", "#00766C")
plot(results[, "estimate"], rows, type = "n", xlim = c(-7, 8),
     ylim = c(0.5, 2.6), yaxt = "n", ylab = "",
     xlab = "Offer minus no offer (percentage points)")
abline(v = 0, col = "#B74827", lty = 2)
segments(results[, "lower"], rows, results[, "upper"], rows, col = colors, lwd = 3)
points(results[, "estimate"], rows, pch = 19, col = colors, cex = 1.4)
labels <- sprintf("%s  %+.1f", c("Doctor visit", "Medical debt"), results[, "estimate"])
text(results[, "estimate"], rows, labels, pos = 3, offset = 0.8, col = colors)
