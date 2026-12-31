# UCLA BIOSTAT M235 | 4 Introduction to Causal Diagrams (DAGs)
# Each example runs independently.

# 01. Chains, forks and colliders ----
library(igraph)
paths <- list(
  Chain = graph_from_literal(Smoking -+ Tar -+ Lung_cancer),
  Fork = graph_from_literal(Exercise +- Age -+ Heart_disease),
  Collider = graph_from_literal(Flu -+ Hospitalization +- Hip_fracture)
)
for (name in names(paths)) {
  plot(paths[[name]], main = name, layout = layout_in_circle,
       vertex.label.color = "black", edge.arrow.size = 0.5)
}

# 02. Smoking and lung cancer ----
library(igraph)
g <- graph_from_literal(Smoking -+ Tar -+ Lung_cancer,
                        Smoking +- SES -+ Lung_cancer)
plot(g, layout = layout_in_circle, vertex.label.color = "black",
     edge.arrow.size = 0.5)

# 03. Selection on a collider ----
set.seed(235)
n <- 5000
talent <- rnorm(n)
beauty <- rnorm(n)
fame <- 0.7 * talent + 0.7 * beauty + rnorm(n)
top <- fame > quantile(fame, 0.8)

cor(talent, beauty)
cor(talent[top], beauty[top])
plot(talent, beauty, pch = 16, cex = 0.5, col = "grey80")
points(talent[top], beauty[top], pch = 16, cex = 0.5, col = "steelblue")

# 04. Choosing an adjustment set ----
set.seed(235)
n <- 5000
Z <- rnorm(n)
W <- 0.5 * Z + rnorm(n)
M <- 0.8 * W + rnorm(n)
Y <- 0.6 * M + 0.4 * Z + rnorm(n)

slopes <- c(
  Crude = coef(lm(Y ~ W))[["W"]],
  "Adjust for Z" = coef(lm(Y ~ W + Z))[["W"]],
  "Adjust for Z and M" = coef(lm(Y ~ W + Z + M))[["W"]]
)
round(slopes, 2)
barplot(slopes, ylab = "Estimated effect", col = "steelblue")
abline(h = 0.48, lty = 2)

# Compare correlations before and after blocking each path.
cor(W, Y)
cor(resid(lm(W ~ Z)), resid(lm(Y ~ Z)))
cor(resid(lm(W ~ Z + M)), resid(lm(Y ~ Z + M)))

# 05. Air pollution and childhood asthma ----
library(igraph)
asthma <- graph_from_literal(
  Pollution +- SES -+ Asthma,
  Pollution +- Location -+ Asthma,
  Genetics -+ Asthma,
  Pollution -+ Inflammation -+ Asthma,
  Pollution -+ Hospital_visit +- Asthma
)
coords <- rbind(Pollution = c(-2, 0), Asthma = c(2, 0),
                SES = c(-1, 1), Location = c(0, 1.7), Genetics = c(2, 1),
                Inflammation = c(0, 0), Hospital_visit = c(0, -1))
plot(asthma, layout = coords[V(asthma)$name, ],
     vertex.label.color = "black", edge.arrow.size = 0.5)
