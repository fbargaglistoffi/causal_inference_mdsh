# Optional source preparation. Students can use the bundled aggregate rates.
# Call from repository root with the CDC WONDER export and NCHS workbook.
args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 2L)
root <- "research-incubator"
output <- file.path(root, "01-air-pollution", "sources")
dir.create(output, showWarnings = FALSE)
county_id <- function(x) {
  x <- sprintf("%05d", as.integer(x))
  x[x == "46113"] <- "46102" # Shannon County renamed Oglala Lakota County
  x
}
geo <- read.csv(gzfile(file.path(root, "panels/data/processed/pm25_gl03_county_year.csv.gz")),
                colClasses = c(county_fips = "character"))
ids <- sort(unique(geo$county_fips))
stopifnot(length(ids) == 3108L)

# Restrict to public, reliable age-adjusted rates. Export no counts or populations.
m <- read.csv(args[1], check.names = FALSE, colClasses = "character")
m <- m[m$Year %in% c(2006:2009, 2013:2015), ]
rates <- suppressWarnings(as.numeric(m[["Age Adjusted Rate"]]))
deaths <- suppressWarnings(as.numeric(m$Deaths))
ok <- is.finite(rates)
stopifnot(all(deaths[ok] >= 20), all(rates[ok] >= 0))
m <- data.frame(county_fips = county_id(m[["County Code"]]), year = as.integer(m$Year),
                mortality65_age_adjusted_per_100k = round(rates, 1))
m <- m[m$county_fips %in% ids, ]
stopifnot(!anyDuplicated(m[1:2]), nrow(m) == length(ids) * 7L)
# Pre- and post-merger figures do not describe the same county.
m$mortality65_age_adjusted_per_100k[m$county_fips == "51019"] <- NA_real_
write.csv(m[order(m$county_fips, m$year), ], file.path(output, "mortality65.csv"),
          row.names = FALSE, na = "", quote = FALSE)

u <- readxl::read_excel(args[2], col_types = "text")
u <- data.frame(county_fips = county_id(u[["FIPS code"]]),
                nchs_2006 = suppressWarnings(as.integer(u[["2006 code"]])))
u <- unique(u[u$county_fips %in% ids, ]) # Both South Dakota codes have class 6.
stopifnot(!anyDuplicated(u$county_fips), setequal(u$county_fips, ids),
          all(u$nchs_2006 %in% 1:6))
write.csv(u[order(u$county_fips), ], file.path(output, "urban_rural.csv"),
          row.names = FALSE, quote = FALSE)
