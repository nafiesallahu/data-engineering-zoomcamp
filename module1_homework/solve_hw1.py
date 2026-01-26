"""
Module 1 Homework (Docker & SQL) helper.

Computes answers for Q3–Q6 using DuckDB directly on the Parquet + zones CSV.

Usage:
  python module1_homework/solve_hw1.py \
    --trips data/green_tripdata_2025-11.parquet \
    --zones data/taxi_zone_lookup.csv
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

import duckdb


@dataclass(frozen=True)
class Answers:
    q3_short_trips: int
    q4_longest_trip_pickup_day: str
    q5_biggest_pickup_zone: str
    q6_largest_tip_dropoff_zone: str


def _sql_quote_path(path: str) -> str:
    # DuckDB doesn't support parameters for read_parquet/read_csv_auto in CREATE VIEW.
    # Minimal safe quoting for file paths.
    return "'" + path.replace("'", "''") + "'"


def compute_answers(trips_path: str, zones_path: str) -> Answers:
    con = duckdb.connect()

    con.execute(
        f"CREATE OR REPLACE VIEW trips AS "
        f"SELECT * FROM read_parquet({_sql_quote_path(trips_path)});"
    )
    con.execute(
        f"CREATE OR REPLACE VIEW zones AS "
        f"SELECT * FROM read_csv_auto({_sql_quote_path(zones_path)});"
    )

    # Homework filter: lpep_pickup_datetime in [2025-11-01, 2025-12-01)
    flt = (
        "lpep_pickup_datetime >= TIMESTAMP '2025-11-01' "
        "AND lpep_pickup_datetime < TIMESTAMP '2025-12-01'"
    )

    q3 = con.execute(
        f"""
        SELECT COUNT(*)::BIGINT
        FROM trips
        WHERE {flt}
          AND trip_distance <= 1
        """
    ).fetchone()[0]

    q4 = con.execute(
        f"""
        SELECT CAST(lpep_pickup_datetime AS DATE) AS pickup_day
        FROM trips
        WHERE {flt}
          AND trip_distance < 100
        ORDER BY trip_distance DESC, lpep_pickup_datetime ASC
        LIMIT 1
        """
    ).fetchone()[0]

    q5 = con.execute(
        """
        SELECT z."Zone" AS pickup_zone,
               SUM(t.total_amount) AS total_amount_sum
        FROM trips t
        JOIN zones z ON t.PULocationID = z.LocationID
        WHERE CAST(t.lpep_pickup_datetime AS DATE) = DATE '2025-11-18'
        GROUP BY 1
        ORDER BY 2 DESC
        LIMIT 1
        """
    ).fetchone()[0]

    q6 = con.execute(
        f"""
        SELECT zdo."Zone" AS dropoff_zone,
               MAX(t.tip_amount) AS max_tip
        FROM trips t
        JOIN zones zpu ON t.PULocationID = zpu.LocationID
        JOIN zones zdo ON t.DOLocationID = zdo.LocationID
        WHERE {flt}
          AND zpu."Zone" = 'East Harlem North'
        GROUP BY 1
        ORDER BY 2 DESC, 1 ASC
        LIMIT 1
        """
    ).fetchone()[0]

    return Answers(
        q3_short_trips=int(q3),
        q4_longest_trip_pickup_day=str(q4),
        q5_biggest_pickup_zone=str(q5),
        q6_largest_tip_dropoff_zone=str(q6),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--trips", default="data/green_tripdata_2025-11.parquet")
    parser.add_argument("--zones", default="data/taxi_zone_lookup.csv")
    args = parser.parse_args()

    ans = compute_answers(args.trips, args.zones)

    print("Q3 (trip_distance <= 1):", ans.q3_short_trips)
    print("Q4 (pickup day, longest trip < 100mi):", ans.q4_longest_trip_pickup_day)
    print("Q5 (pickup zone, biggest total_amount on 2025-11-18):", ans.q5_biggest_pickup_zone)
    print("Q6 (dropoff zone with largest tip; pickup zone = East Harlem North):", ans.q6_largest_tip_dropoff_zone)


if __name__ == "__main__":
    main()

