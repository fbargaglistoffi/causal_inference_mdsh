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

rbind(benefit = compare(-2), harm = compare(2))

# 02. Simpson’s paradox ----
patients <- cbind(A = c(1400, 100), B = c(50, 500))
deaths <- cbind(A = c(191, 38), B = c(6, 102))
rates <- rbind(deaths / patients, colSums(deaths) / colSums(patients))
rownames(rates) <- c("Mild", "Severe", "Overall")
round(100 * rates, 1)

# 03. Aspirin and pain scores ----
with_aspirin <- 25
without_aspirin <- c(75, 25)
with_aspirin - without_aspirin

# 04. Follow-up reminders ----
usual <- c(0, 0, 1, 1)
offer <- c(1, 1, 1, 0)
offer - usual
mean(offer - usual)
mean(offer) / mean(usual)

# 05. Hormone replacement therapy ----
y0 <- c(5, 8, 6, 15, 12, 18)
y1 <- c(8, 10, 9, 18, 14, 21)
w <- c(1, 1, 1, 0, 0, 0)
observed <- ifelse(w == 1, y1, y0)
mean(observed[w == 1]) - mean(observed[w == 0])
mean(y1 - y0)
