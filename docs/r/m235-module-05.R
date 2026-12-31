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
gap <- mean(Y[W == 1]) - mean(Y[W == 0])
effects <- c(Crude = gap, by_age, Adjusted = weighted.mean(by_age, table(age)))
round(effects, 2)

x <- barplot(effects, col = c("#B74827", "#126290", "#126290", "#00766C"),
             border = NA, ylim = c(-8, 4), ylab = "Difference (mmHg)")
abline(h = 0)
abline(h = -5, lty = 2, lwd = 2)
text(x, effects, round(effects, 1), pos = 3,
     col = ifelse(effects > 0, "#24374B", "white"))
text(mean(x), -5, "True effect = -5", pos = 1)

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

effect <- treated - control
plot(X, effect, type = "n", xlab = "Baseline X",
     ylab = "Predicted treatment effect")
ends <- c(which.min(X), which.max(X))
lines(X[ends], effect[ends], lwd = 3, col = "#126290")
abline(h = mean(effect), lty = 2, col = "#B74827", lwd = 2)
legend("topleft", c("At each X", "Standardized mean"),
       col = c("#126290", "#B74827"), lty = 1:2, lwd = 2, bty = "n")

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
balance <- summary(fit)
vars <- c("X1", "X2")
before <- abs(balance$sum.all[vars, "Std. Mean Diff."])
after <- abs(balance$sum.matched[vars, "Std. Mean Diff."])
plot(before, 2:1, xlim = c(0, max(before) * 1.1), ylim = c(0.5, 2.8),
     xlab = "Absolute standardized mean difference", ylab = "",
     yaxt = "n", type = "n")
axis(2, 2:1, vars, las = 1)
abline(v = 0.1, lty = 2)
segments(before, 2:1, after, 2:1, lwd = 3, col = "#D2DEE6")
points(before, 2:1, pch = 17, cex = 1.4, col = "#126290")
points(after, 2:1, pch = 16, cex = 1.4, col = "#00766C")
legend("topright", c("Before", "After"), col = c("#126290", "#00766C"),
       pch = c(17, 16), bty = "n", horiz = TRUE)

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
plot(p, weight, type = "n", xlim = c(0, 1), ylim = c(0, max(weight)),
     xlab = "Propensity score", ylab = "Inverse probability weight")
for (group in 0:1) {
  scores <- seq(min(p[W == group]), max(p[W == group]), length.out = 150)
  w <- if (group == 1) 1 / scores else 1 / (1 - scores)
  lines(scores, w, col = c("#B74827", "#126290")[group + 1], lwd = 3)
}
legend("top", c("Treated", "Untreated"), col = c("#126290", "#B74827"),
       lwd = 3, bty = "n")

head(data.frame(W, p, weight)[order(weight, decreasing = TRUE), ])

c(crude = mean(Y[W == 1]) - mean(Y[W == 0]),
  regression = coef(lm(Y ~ W + X))[[2]],
  weighted = weighted.mean(Y[W == 1], weight[W == 1]) -
             weighted.mean(Y[W == 0], weight[W == 0]))
