# UCLA BIOSTAT M235 | 3 Observational Studies
# Each example runs independently.

# 01. Adjusting for age ----
set.seed(235)
n <- 2000
age <- rnorm(n)  # standardized age
exercise <- -0.6 * age + rnorm(n)
risk <- -0.8 * exercise + 0.5 * age + rnorm(n)

slopes <- c(
  Crude = coef(lm(risk ~ exercise))[["exercise"]],
  Adjusted = coef(lm(risk ~ exercise + age))[["exercise"]]
)
round(slopes, 2)
old <- par(mar = c(3.7, 5.6, 1.4, 1.2))
plot(slopes, 2:1, xlim = c(-1.12, -0.65), ylim = c(0.4, 2.6),
     xlab = "Risk score change per unit of exercise", ylab = "",
     yaxt = "n", pch = 19, cex = 1.7, col = c("#126290", "#00766C"))
axis(2, at = 2:1, labels = names(slopes), las = 1, tick = FALSE)
abline(v = -0.8, lty = 2, col = "#B74827")
text(-0.8, 2.5, "True effect", pos = 2, col = "#B74827")
text(slopes, 2:1, sprintf("%.2f", slopes), pos = 2, offset = 0.8, col = "#24374B")
par(old)
