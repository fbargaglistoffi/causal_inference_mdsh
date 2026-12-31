# Optional refresh of the NMMAPS extract. Run from the repository root with R + digest.
# Source: A. Gasparrini and B. Armstrong, dlnm 2.4.10, GPL (>= 2).
args <- commandArgs(trailingOnly = TRUE)
url <- "https://raw.githubusercontent.com/cran/dlnm/81ea8e8cc73d01bb43e0c5e4318348f15b0bdc01/data/chicagoNMMAPS.rda"
path <- if (length(args)) args[1] else tempfile(fileext = ".rda")
if (!length(args)) download.file(url, path, mode = "wb")
stopifnot(digest::digest(file = path, algo = "sha256") ==
  "8218f662cfd3bc8263e2c6001f2df668b0beb980ef1082a1d5af18a501dbb07f")
src <- new.env()
load(path, envir = src)
x <- src$chicagoNMMAPS[c("date", "temp", "dptp", "death", "cvd", "resp")]
stopifnot(nrow(x) == 5114, !anyNA(x), all(diff(as.Date(x$date)) == 1))
# Preserve full precision for the quantile and ties.
x$temp <- sprintf("%.17g", x$temp)
x$dptp <- sprintf("%.17g", x$dptp)
write.csv(x, "research-incubator/03-extreme-heat/sources/chicago_daily.csv",
          row.names = FALSE, quote = FALSE)
