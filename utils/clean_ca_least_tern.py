#!/usr/bin/env python
"""Clean the California Least Tern data set.
"""

import datetime as dt
from pathlib import Path

import polars as pl


def main(
    path: Path =
        Path("data/ca_least-tern/CLTE_Data_Master_BIOS_1990-2023 v2.2025.xlsx")
):
    tern = pl.read_excel(path, sheet_id = 2)
    tern = tern.rename(str.lower)

    tern = tern.with_columns(pl.col(pl.String).replace(["NA", "NRNA"], None))
    assert "" not in tern["pred_eggs"].unique().to_list()

    # Columns FIRST_OBSERVED, LAST_OBSERVED, FIRST_NEST, FIRST_CHICK,
    # FIRST_FLEDGE are dates, presumably as Excel date values (days, where
    # day 1 is 1900-01-01).
    #
    # According to the documentation, NA means 0 observed, while NR means not
    # reported by the site, but in the data there are only NRNA values.
    date_cols = [
        "first_observed",
        "last_observed",
        "first_nest",
        "first_chick",
        "first_fledge"
    ]
    tern = tern.with_columns(
        pl.lit(dt.date(1900, 1, 1))
        .dt.offset_by(pl.col(col) + "d")
        .alias(col)
        for col in date_cols
    )

    # The `TOTAL_`, `NONPRED_` and PRED_EGGS, PRED_CHICKS, PRED_FL,
    # PRED_AD columns are counts, whereas all other `PRED_` columns are
    # categorical.
    count_cols = [
        "^(nonpred|total)_.*$",
        "pred_eggs",
        "pred_chicks",
        "pred_fl",
        "pred_ad"
    ]
    tern = tern.with_columns(
        pl.col(count_cols).cast(pl.Int64)
    )

    # Move totals to a separate data frame.
    total_expr = (
        pl.col("site_report_name").is_null() &
        pl.col("updated_site_name").str.contains("TOTAL")
    )
    # NOTE: For now, we don't do anything with the totals.
    #totals = tern.filter(total_expr)
    tern = tern.filter(~total_expr)

    # Predation data is mostly missing before 1997, and the most recent
    # combining of sites was in 1999. So for a simplified version of the data
    # set, start from 2000.
    tern00 = tern.filter(pl.col("year") >= 2000)

    # Drop columns that might be confusing.
    tern00 = tern00.drop("site_report_name", "index_site")
    tern00 = tern00.rename({
        "updated_site_name": "site_name",
        "2013_2018_data_site_name": "site_name_2013_2018",
        "1988_2001_data_site_name": "site_name_1988_2001",
        "sitename_abbr": "site_abbr"
    })

    out_path = "data/2000-2023_ca_least_tern.csv"
    tern00.write_csv(out_path)
    print(f"Wrote '{out_path}'")

    out_path = "data/2000-2023_ca_least_tern.parquet"
    tern00.write_parquet(out_path)
    print(f"Wrote '{out_path}'")


if __name__ == "__main__":
    main()
