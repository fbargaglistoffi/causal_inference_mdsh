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
barplot(slopes, ylab = "Change in risk score per unit of exercise",
        col = c("grey75", "steelblue"))
abline(h = -0.8, lty = 2)
