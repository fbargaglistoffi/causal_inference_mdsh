# UCLA BIOSTAT M235 | 1 Foundations of Causal Thinking
# Each example runs independently.

# 01. Prediction and treatment choice ----
treated <- c(0, 0, 1, 1)
observed <- c(4, 7, 5, 3)
predicted <- c(4, 7, 5, 3)

compare <- function(effect) {
  # Hold observed scores fixed and vary the unobserved alternatives.
  y0 <- observed - treated * effect
  y1 <- y0 + effect
  seen <- ifelse(treated == 1, y1, y0)
  stopifnot(all(seen == observed))
  c(prediction_error = mean(abs(predicted - seen)),
    ATE = mean(y1 - y0))
}

results <- rbind(Benefit = compare(-2), Harm = compare(2))
results
effect <- results[, "ATE"]
x <- barplot(effect, col = c("#00766C", "#B74827"), border = NA,
             ylim = c(-3, 3), ylab = "Mean change in symptom score")
abline(h = 0, col = "#24374B")
text(x, effect, sprintf("%+g", effect), pos = c(1, 3))

# 02. Simpson’s paradox ----
patients <- cbind(A = c(1400, 100), B = c(50, 500))
deaths <- cbind(A = c(191, 38), B = c(6, 102))
rates <- rbind(deaths / patients, colSums(deaths) / colSums(patients))
rownames(rates) <- c("Mild", "Severe", "Overall")
round(100 * rates, 1)

pct <- t(100 * rates)
x <- barplot(pct, beside = TRUE, col = c("#126290", "#B74827"),
             border = NA, ylim = c(0, 50), ylab = "Mortality (%)",
             legend.text = c("A", "B"),
             args.legend = list(horiz = TRUE, bty = "n"))
text(x, pct, sprintf("%.1f", pct), pos = 3, cex = 0.9)

# 03. Aspirin and pain scores ----
with_aspirin <- 25
without_aspirin <- c(75, 25)
with_aspirin - without_aspirin

scores <- rbind(without_aspirin, with_aspirin)
x <- barplot(scores, beside = TRUE, border = NA, ylim = c(0, 100),
             names.arg = c("Scenario 1", "Scenario 2"),
             col = c("#126290", "#00766C"), ylab = "Pain score",
             legend.text = c("Without aspirin", "With aspirin"),
             args.legend = list(horiz = TRUE, bty = "n", cex = 0.9))
text(x, scores, scores, pos = 3)

# 04. Follow-up reminders ----
usual <- c(0, 0, 1, 1)
offer <- c(1, 1, 1, 0)
offer - usual
mean(offer - usual)
mean(offer) / mean(usual)

pct <- 100 * c("Usual care" = mean(usual), "Reminder" = mean(offer))
x <- barplot(pct, col = c("#126290", "#00766C"), border = NA,
             ylim = c(0, 100), ylab = "Completed a visit (%)")
text(x, pct, paste0(pct, "%"), pos = 3)

# 05. Hormone replacement therapy ----
y0 <- c(5, 8, 6, 15, 12, 18)
y1 <- c(8, 10, 9, 18, 14, 21)
w <- c(1, 1, 1, 0, 0, 0)
observed <- ifelse(w == 1, y1, y0)
gap <- mean(observed[w == 1]) - mean(observed[w == 0])
effects <- c("Observed difference" = gap, "True ATE" = mean(y1 - y0))
effects
x <- barplot(effects, col = c("#126290", "#00766C"), border = NA,
             ylim = c(-8, 5), ylab = "Difference in outcome")
abline(h = 0, col = "#24374B")
text(x, effects, sprintf("%+.2f", effects), pos = c(1, 3))
