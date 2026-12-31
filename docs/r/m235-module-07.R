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

# 02. Systematic underreporting ----
set.seed(42)
n <- 2000
age <- rnorm(n, 50, 10)
smoking <- 2 * age + rnorm(n)
Y <- 3 * smoking + rnorm(n)
reported <- smoking - rnorm(n, mean = 1, sd = 0.5)

c(actual = coef(lm(Y ~ smoking + age))[[2]],
  reported = coef(lm(Y ~ reported + age))[[2]])

# 03. Measurement diagram ----
library(igraph)
dag <- graph_from_literal(W -+ Y, W -+ `W*`, U -+ `W*`)
plot(dag, vertex.size = 28)

# 04. Residual confounding ----
set.seed(42)
n <- 5000
X <- rnorm(n)
W <- 0.5 * X + rnorm(n)
Y <- 3 * W + 2 * X + rnorm(n)
proxy <- X + rnorm(n, sd = 1.5)

c(crude = coef(lm(Y ~ W))[[2]],
  adjusted = coef(lm(Y ~ W + X))[[2]],
  proxy = coef(lm(Y ~ W + proxy))[[2]])

# 05. Selection bias ----
set.seed(42)
n <- 10000
W <- rbinom(n, 1, 0.5)
Y <- rnorm(n, 50, 10)
selected <- runif(n) < plogis(-2 + W + 0.05 * Y)

c(population = coef(lm(Y ~ W))[[2]],
  selected = coef(lm(Y ~ W, subset = selected))[[2]])
boxplot(Y[W == 0], Y[W == 1], Y[selected & W == 0], Y[selected & W == 1],
        names = c("All 0", "All 1", "Selected 0", "Selected 1"),
        ylab = "Outcome", xlab = "Sample and treatment status")

# 06. Assignment and receipt ----
library(igraph)
dag <- graph_from_literal(Z -+ W, Z -+ Y, U -+ W, U -+ Y, W -+ Y)
positions <- rbind(Z = c(-1, 1), W = c(0, 0), Y = c(1, 0), U = c(-1, -1))
plot(dag, layout = positions[V(dag)$name, ], vertex.size = 28)

# 07. Immortal time bias ----
set.seed(42)
death <- rexp(2000, rate = 0.1)
start <- rexp(2000, rate = 0.2)
ever_treated <- start < death
tapply(death, ever_treated, mean)  # Mean survival in years

# Deaths per person-year with treatment status updated at initiation
untreated_time <- sum(pmin(death, start))
treated_time <- sum(pmax(death - start, 0))
c(untreated = sum(!ever_treated) / untreated_time,
  treated = sum(ever_treated) / treated_time)

# 08. Ecological fallacy ----
set.seed(42)
country <- rep(1:30, each = 200)
wealth <- rnorm(30, 50, 15)[country]
chocolate <- 0.3 * wealth + rnorm(6000, sd = 10)
achievement <- 0.2 * wealth + rnorm(6000, sd = 8)

averages <- aggregate(cbind(chocolate, achievement) ~ country, FUN = mean)
fit <- lm(achievement ~ chocolate, data = averages)
plot(achievement ~ chocolate, data = averages,
     xlab = "Mean chocolate consumption", ylab = "Mean achievement")
abline(fit)
c(country = coef(fit)[[2]],
  individual = coef(lm(achievement ~ chocolate + wealth))[[2]])
