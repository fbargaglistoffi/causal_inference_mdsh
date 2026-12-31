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
x <- barplot(effects, ylab = "Estimated effect (points)", border = NA,
             col = c("#00766C", "#52667A", "#B74827"), ylim = c(-7, 7))
abline(h = 0)
text(x, effects, sprintf("%+.2f", effects), pos = ifelse(effects > 0, 3, 1))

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

pct <- 100 * share_young
plot(pct, average, type = "o", pch = 16, lwd = 2, col = "#126290",
     xaxt = "n", xlim = c(20, 80), ylim = c(-4, 4),
     xlab = "Younger adults in the population", ylab = "Average effect (points)")
axis(1, pct, paste0(pct, "%"))
abline(h = 0, lty = 2)
text(pct, average, sprintf("%+.2f", average), pos = 3)
