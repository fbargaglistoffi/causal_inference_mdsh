# UCLA BIOSTAT M235 | 6 Effect Modification and Mediation
# Each example runs independently.

# 01. Average and subgroup effects ----
set.seed(42)
n <- 2000
younger <- runif(n) < 0.5
treated <- runif(n) < 0.5
score <- 50 + treated * ifelse(younger, 5, -5) + rnorm(n, sd = 5)

effect <- function(group) {
  mean(score[group & treated]) - mean(score[group & !treated])
}
young <- effect(younger)
old <- effect(!younger)
overall <- mean(score[treated]) - mean(score[!treated])
effects <- c(Younger = young, Overall = overall, Older = old)
round(effects, 2)
barplot(effects, ylab = "Estimated effect (points)")
abline(h = 0)

# 02. Changing the population mix ----
set.seed(42)
n <- 2000
younger <- runif(n) < 0.5
treated <- runif(n) < 0.5
score <- 50 + treated * ifelse(younger, 5, -5) + rnorm(n, sd = 5)

effect <- function(group) {
  mean(score[group & treated]) - mean(score[group & !treated])
}
young <- effect(younger)
old <- effect(!younger)

share_young <- c(0.25, 0.50, 0.75)
average <- share_young * young + (1 - share_young) * old
data.frame(share_young, average)
