# UCLA BIOSTAT M235 | 7 Common Pitfalls in Causal Analysis
# Each example runs independently.

# 01. Exposure measurement error ----
set.seed(42)
n <- 5000
activity <- rnorm(n, 5, 2)
Y <- 3 + 2 * activity + rnorm(n, sd = 3)
reported <- activity + rnorm(n, sd = 2)

actual <- coef(lm(Y ~ activity))[[2]]
noisy <- coef(lm(Y ~ reported))[[2]]
c(actual = actual, reported = noisy, attenuation = noisy / actual)

plot(NA, xlim = c(0, 11), ylim = c(2, 24),
     xlab = "Weekly activity (hours)", ylab = "Predicted outcome")
abline(lm(Y ~ activity), col = "#126290", lwd = 3)
abline(lm(Y ~ reported), col = "#B74827", lwd = 3, lty = 2)
legend("topleft", c("Actual activity", "Reported activity"),
       col = c("#126290", "#B74827"), lwd = 3, lty = 1:2, bty = "n")

# 02. Systematic underreporting ----
set.seed(42)
n <- 2000
age <- rnorm(n, 50, 10)
smoking <- 2 * age + rnorm(n)
Y <- 3 * smoking + rnorm(n)
reported <- smoking - rnorm(n, mean = 1, sd = 0.5)

slope <- function(x) coef(lm(Y ~ x + age))[[2]]
slopes <- c(Actual = slope(smoking), "Shift only" = slope(smoking - 1),
            "Shift + noise" = slope(reported))
x <- barplot(slopes, col = c("#126290", "#00766C", "#B74827"),
             border = NA, ylim = c(0, 3.6), ylab = "Age-adjusted slope")
text(x, slopes, round(slopes, 2), pos = 3)

# 03. Measurement diagram ----
library(igraph)
dag <- graph_from_literal(W -+ Y, W -+ `W*`, U -+ `W*`)
coords <- rbind(W = c(0, 1), Y = c(2, 1), "W*" = c(0, 0), U = c(2, 0))
plot(dag, layout = coords[V(dag)$name, ], rescale = FALSE, asp = 1,
     xlim = c(-0.4, 2.4), ylim = c(-0.4, 1.4), vertex.size = 30,
     vertex.color = c(W = "#126290", Y = "#00766C", "W*" = "#B74827",
                      U = "#24374B")[V(dag)$name],
     vertex.label.color = "white", vertex.frame.color = NA,
     edge.color = "#24374B", edge.width = 2, edge.arrow.size = 0.6)

# 04. Residual confounding ----
set.seed(42)
n <- 5000
X <- rnorm(n)
W <- 0.5 * X + rnorm(n)
Y <- 3 * W + 2 * X + rnorm(n)
proxy <- X + rnorm(n, sd = 1.5)

effects <- c(Crude = coef(lm(Y ~ W))[[2]],
             "Adjust for proxy" = coef(lm(Y ~ W + proxy))[[2]],
             "Adjust for X" = coef(lm(Y ~ W + X))[[2]])
x <- barplot(effects, ylim = c(0, 4.4), ylab = "Estimated effect",
             border = NA, col = c("#B74827", "#126290", "#00766C"))
abline(h = 3, lty = 2, lwd = 2, col = "#24374B")
text(x, effects, round(effects, 2), pos = 3)

# 05. Selection bias ----
set.seed(42)
n <- 10000
W <- rbinom(n, 1, 0.5)
Y <- rnorm(n, 50, 10)
selected <- runif(n) < plogis(-2 + W + 0.05 * Y)

gaps <- c("Full population" = coef(lm(Y ~ W))[[2]],
          "Selected sample" = coef(lm(Y ~ W, subset = selected))[[2]])
x <- barplot(gaps, ylim = c(-1.25, 0.1), ylab = "Mean Y, treated minus control",
             col = c("#126290", "#B74827"), border = NA)
abline(h = 0, col = "#24374B")
text(x, gaps, round(gaps, 2), pos = 1)

# 06. Assignment and receipt ----
library(igraph)
dag <- graph_from_literal(Z -+ W, Z -+ Y, U -+ W, U -+ Y, W -+ Y)
coords <- rbind(Z = c(-1, 0.65), W = c(0, 0), U = c(-1, -0.65), Y = c(1, 0))
plot(dag, layout = coords[V(dag)$name, ], rescale = FALSE, asp = 1,
     xlim = c(-1.4, 1.4), ylim = c(-1, 1), vertex.size = 30,
     vertex.color = c(Z = "#24374B", W = "#126290", U = "#B74827",
                      Y = "#00766C")[V(dag)$name],
     vertex.label.color = "white", vertex.frame.color = NA,
     edge.color = "#24374B", edge.width = 2, edge.arrow.size = 0.6)

# 07. Immortal time bias ----
set.seed(42)
death <- rexp(2000, rate = 0.1)
start <- rexp(2000, rate = 0.2)
ever_treated <- start < death
tapply(death, ever_treated, mean)  # Mean survival in years

# Compare rates by eventual treatment with rates using actual time at risk.
untreated_time <- sum(pmin(death, start))
treated_time <- sum(pmax(death - start, 0))
rates <- 100 * cbind(
  "Ever treated" = 1 / tapply(death, ever_treated, mean),
  "Updated at start" = c(sum(!ever_treated) / untreated_time,
                         sum(ever_treated) / treated_time)
)
colors <- c("#126290", "#00766C")
x <- barplot(rates, beside = TRUE, col = colors, border = NA,
             ylim = c(0, 36), ylab = "Deaths per 100 person-years")
text(x, rates, round(rates, 1), pos = 3)
legend("topright", c("Untreated", "Treated"), fill = colors, bty = "n")

# 08. Ecological fallacy ----
set.seed(42)
country <- rep(1:30, each = 200)
wealth <- rnorm(30, 50, 15)[country]
chocolate <- 0.3 * wealth + rnorm(6000, sd = 10)
achievement <- 0.2 * wealth + rnorm(6000, sd = 8)

averages <- aggregate(cbind(chocolate, achievement) ~ country, FUN = mean)
fit <- lm(achievement ~ chocolate, data = averages)
plot(achievement ~ chocolate, data = averages, pch = 19, col = "#126290",
     xlab = "Country mean chocolate consumption",
     ylab = "Country mean achievement")
abline(fit, lwd = 2, col = "#B74827")
c(country = coef(fit)[[2]],
  individual = coef(lm(achievement ~ chocolate + wealth))[[2]])
