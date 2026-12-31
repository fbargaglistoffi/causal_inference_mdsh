# UCLA BIOSTAT M235 | 5 From Identification to Estimation
# Each example runs independently.

# 01. Stratification by age ----
set.seed(42)
n <- 2000
age <- sample(c("Younger", "Older"), n, replace = TRUE)
W <- rbinom(n, 1, ifelse(age == "Older", 0.7, 0.3))
Y <- 120 + 15 * (age == "Older") - 5 * W + rnorm(n, sd = 10)

means <- tapply(Y, list(age, W), mean)
by_age <- means[, "1"] - means[, "0"]
c(crude = mean(Y[W == 1]) - mean(Y[W == 0]),
  adjusted = weighted.mean(by_age, table(age)))

# 02. Standardization ----
set.seed(42)
n <- 3000
X <- rnorm(n)
W <- rbinom(n, 1, plogis(0.5 * X))
Y <- 1 + (2 + 0.5 * X) * W + 1.5 * X + rnorm(n)

fit <- lm(Y ~ W * X)
treated <- predict(fit, data.frame(W = 1, X))
control <- predict(fit, data.frame(W = 0, X))
c(regression = coef(lm(Y ~ W + X))[[2]],
  standardized = mean(treated - control))

# 03. Matching and balance ----
library(MatchIt)
set.seed(42)
n <- 2000
X1 <- rnorm(n)
X2 <- rnorm(n)
W <- rbinom(n, 1, plogis(-1 + 0.8 * X1 + 0.6 * X2))
Y <- 3 * W + 1.5 * X1 + X2 + rnorm(n)
patients <- data.frame(W, X1, X2, Y)

fit <- matchit(W ~ X1 + X2, data = patients, method = "nearest")
plot(summary(fit), threshold = 0.1)
pairs <- match.data(fit)
c(crude = mean(Y[W == 1]) - mean(Y[W == 0]),
  matched_ATT = with(pairs, mean(Y[W == 1]) - mean(Y[W == 0])))

# 04. Inverse probability weighting ----
set.seed(42)
n <- 3000
X <- rnorm(n)
W <- rbinom(n, 1, plogis(0.8 * X))
Y <- 2 * W + 1.5 * X + rnorm(n)

p <- fitted(glm(W ~ X, family = binomial))
weight <- ifelse(W == 1, 1 / p, 1 / (1 - p))
boxplot(p ~ W, xlab = "Treatment", ylab = "Propensity score")
head(data.frame(W, p, weight)[order(weight, decreasing = TRUE), ])

c(crude = mean(Y[W == 1]) - mean(Y[W == 0]),
  regression = coef(lm(Y ~ W + X))[[2]],
  weighted = weighted.mean(Y[W == 1], weight[W == 1]) -
             weighted.mean(Y[W == 0], weight[W == 0]))
