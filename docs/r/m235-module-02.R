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
rbind(selected = compare(selected), randomized = compare(random))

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
estimate + c(-1, 1) * 1.96 * se
t.test(drug, placebo)$conf.int
boxplot(list(Drug = drug, Placebo = placebo), ylab = "Blood pressure (mmHg)")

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
hist(estimates, main = "Repeated trials", xlab = "Estimated effect (mmHg)")
abline(v = -10, col = "blue", lwd = 2)

# 04. Sample size and clinical importance ----
set.seed(42)
trial <- function(per_group, effect) {
  drug <- rnorm(per_group, 130 + effect, 15)
  placebo <- rnorm(per_group, 130, 15)
  test <- t.test(drug, placebo)
  c(estimate = mean(drug) - mean(placebo), lower = test$conf.int[1],
    upper = test$conf.int[2], p = test$p.value)
}
rbind(large_trial = trial(5000, -0.5),
      small_trial = trial(20, -0.5),
      larger_effect = trial(20, -15))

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
rbind(doctor_visit = itt(visit), medical_debt = itt(debt))
