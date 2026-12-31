# UCLA BIOSTAT M235 | 4 Introduction to Causal Diagrams (DAGs)
# Each example runs independently.

# 01. Chains, forks and colliders ----
library(igraph)
paths <- list(
  Chain = graph_from_literal(Smoking -+ Tar -+ Lung_cancer),
  Fork = graph_from_literal(Exercise +- Age -+ Heart_disease),
  Collider = graph_from_literal(Flu -+ Hospitalization +- Hip_fracture)
)
g <- disjoint_union(paths)
xy <- cbind(rep(c(-1, 0, 1), 3), rep(1:-1, each = 3))
old <- par(mar = c(0.6, 0.5, 0.6, 0.5))
plot(g, layout = xy, rescale = FALSE, asp = NA,
     xlim = c(-2, 1.4), ylim = c(-1.5, 1.5),
     vertex.label.family = "sans", vertex.shape = "rectangle",
     vertex.size = 75, vertex.size2 = 44,
     vertex.color = rep(c("#126290", "#00766C", "#126290"), 3),
     vertex.label = gsub("_", " ", V(g)$name), vertex.label.cex = 0.88,
     vertex.label.color = "white", vertex.frame.color = NA,
     edge.color = "#24374B", edge.width = 2, edge.arrow.size = 0.55)
text(-2, 1:-1, names(paths), adj = 0, font = 2, col = "#24374B")
par(old)

# 02. Smoking and lung cancer ----
library(igraph)
g <- graph_from_literal(Smoking -+ Tar -+ Lung_cancer,
                        Smoking +- SES -+ Lung_cancer)
xy <- rbind(Smoking = c(-1, 0), Lung_cancer = c(1, 0),
            SES = c(0, 1), Tar = c(0, -1))
old <- par(mar = rep(0.5, 4))
plot(g, layout = xy[V(g)$name, ], rescale = FALSE, asp = NA,
     xlim = c(-1.4, 1.4), ylim = c(-1.4, 1.4),
     vertex.label.family = "sans", vertex.shape = "rectangle",
     vertex.size = 75, vertex.size2 = 40,
     vertex.label = gsub("_", " ", V(g)$name), vertex.label.color = "white",
     vertex.color = c("#126290", "#00766C", "#126290", "#B74827"),
     vertex.frame.color = NA, edge.color = "#24374B",
     edge.width = 2, edge.arrow.size = 0.6)
par(old)

# 03. Selection on a collider ----
set.seed(235)
n <- 5000
talent <- rnorm(n)
beauty <- rnorm(n)
fame <- 0.7 * talent + 0.7 * beauty + rnorm(n)
top <- fame > quantile(fame, 0.8)

cor(talent, beauty)
cor(talent[top], beauty[top])
show <- sample(n, 400)
plot(talent[show], beauty[show], xlab = "Talent", ylab = "Beauty",
     pch = 16, cex = 0.8, col = ifelse(top[show], "#126290", "#D2DEE6"))
abline(lm(beauty ~ talent, subset = top), col = "#126290", lwd = 2)
legend("topleft", c("Top fifth", "Others"), pch = 16, bty = "n",
       col = c("#126290", "#D2DEE6"))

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
x <- barplot(slopes, names.arg = c("Crude", "Adjust for Z", "Adjust for Z and M"),
             ylab = "Estimated effect", ylim = c(0, 0.8), border = NA,
             col = c("#126290", "#00766C", "#126290"))
text(x, slopes, sprintf("%.2f", slopes), pos = 3, col = "#24374B")
abline(h = 0.48, lty = 2, col = "#B74827")
text(x[3], 0.48, "Total effect", pos = 3, col = "#B74827")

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
xy <- rbind(Pollution = c(-1, 0), Asthma = c(1, 0), Genetics = c(1, 1.2),
            SES = c(0, 1.5), Location = c(0, 0.5),
            Inflammation = c(0, -0.5), Hospital_visit = c(0, -1.5))
old <- par(mar = rep(0.5, 4))
plot(asthma, layout = xy[V(asthma)$name, ], rescale = FALSE, asp = NA,
     xlim = c(-1.4, 1.4), ylim = c(-1.9, 1.9),
     vertex.label.family = "sans", vertex.shape = "rectangle",
     vertex.size = 72, vertex.size2 = 46,
     vertex.label = gsub("_", " ", V(asthma)$name), vertex.label.color = "white",
     vertex.color = c("#126290", "#B74827", "#126290", "#B74827",
                      "#24374B", "#00766C", "#24374B"),
     vertex.frame.color = NA, edge.color = "#24374B",
     edge.width = 2, edge.arrow.size = 0.55)
par(old)
