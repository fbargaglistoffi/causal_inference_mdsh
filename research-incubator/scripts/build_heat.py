"""Build the Chicago heat study from the bundled NMMAPS daily extract."""
import hashlib
import json
from pathlib import Path

import pandas as pd

TARGET = Path(__file__).resolve().parents[1] / "03-extreme-heat"
SOURCE = TARGET / "sources" / "chicago_daily.csv"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def heat():
    d = pd.read_csv(SOURCE, parse_dates=["date"], float_precision="round_trip")
    assert d.date.equals(pd.Series(pd.date_range("1987-01-01", "2000-12-31")))
    assert not d.isna().any().any()
    d.rename(columns={"temp": "temp_c", "dptp": "dew_point", "death": "deaths"}, inplace=True)
    d.insert(0, "unit_id", "ch_" + d.date.dt.strftime("%Y-%m-%d"))
    # Lead on the full calendar so September 30 pairs with October 1.
    d["outcome_date"] = d.date.shift(-1)
    d["deaths_next_day"] = d.deaths.shift(-1).astype("Int64")
    use = d.date.dt.month.between(5, 9)
    cutoff = d.loc[use, "temp_c"].quantile(.95, interpolation="linear")
    d["in_season"] = use.astype(int)
    d["heat_gt_p95"] = d.temp_c.gt(cutoff).astype(int).where(use).astype("Int64")
    july = d.date.dt.strftime("%Y-%m").eq("1995-07")
    d["july_1995_window"] = (july | july.shift(-1, fill_value=False)).astype(int)

    # Use Sunday and May 1987 as reference categories in both models.
    weekday = (d.loc[use, "outcome_date"].dt.dayofweek + 1) % 7
    month = d.loc[use, "date"].dt.strftime("%Y_%m")
    w, y = "heat_gt_p95", "deaths_next_day"
    app = pd.concat([d.loc[use, ["unit_id", w, y, "dew_point"]],
                     pd.get_dummies(weekday, prefix="weekday", drop_first=True, dtype=int),
                     pd.get_dummies(month, prefix="ym", drop_first=True, dtype=int)], axis=1)
    check = app.loc[d.loc[use, "july_1995_window"].eq(0)].drop(columns="ym_1995_07")
    assert (len(app), app[w].sum(), len(check), check[w].sum()) == (2142, 108, 2110, 100)
    assert not app.isna().any().any()
    d.to_csv(TARGET / "research.csv.gz", index=False, compression={"method":"gzip", "mtime":0})
    app.to_csv(TARGET / "no_code.csv", index=False)
    check.to_csv(TARGET / "check.csv", index=False)
    info = dict(
        design="Chicago, May–September 1987–2000. Mean temperature above the pooled 95th percentile and next-day nonaccidental deaths.",
        treatment=w, outcome=y, candidate_covariates=list(app.columns[3:]),
        cutoff_c=float(cutoff), research_rows=len(d), eligible_rows=int(use.sum()),
        no_code_rows=len(app), excluded_in_no_code=len(d)-len(app), missing_among_eligible=0,
        treatment_counts_no_code={str(k):int(v) for k,v in app[w].value_counts().items()},
        check_design="Same cutoff. Exclude exposure or outcome in July 1995 and drop its month indicator.",
        check_rows=len(check),
        treatment_counts_check={str(k):int(v) for k,v in check[w].value_counts().items()},
        missing_by_field_research={k:int(v) for k,v in d.isna().sum().items()},
        input_sha256={}, local_sources_sha256={SOURCE.name:sha(SOURCE)},
        file_sha256={f:sha(TARGET / f) for f in ["research.csv.gz","no_code.csv","check.csv"]})
    (TARGET / "validation.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n")
    print(TARGET.name, len(d), len(app), info["treatment_counts_no_code"], cutoff)
