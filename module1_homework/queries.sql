-- Module 1 Homework (Docker & SQL)
-- Queries for Q3–Q6.
--
-- These are DuckDB-friendly. In Postgres, replace read_parquet/read_csv_auto
-- with tables you loaded into Postgres.

-- Load sources (DuckDB):
-- CREATE OR REPLACE VIEW trips AS SELECT * FROM read_parquet('data/green_tripdata_2025-11.parquet');
-- CREATE OR REPLACE VIEW zones AS SELECT * FROM read_csv_auto('data/taxi_zone_lookup.csv');

-- Common filter for November 2025: [2025-11-01, 2025-12-01)
-- WHERE lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
--   AND lpep_pickup_datetime <  TIMESTAMP '2025-12-01'

-- Q3. Counting short trips
SELECT COUNT(*)::BIGINT AS short_trips
FROM trips
WHERE lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
  AND lpep_pickup_datetime <  TIMESTAMP '2025-12-01'
  AND trip_distance <= 1;

-- Q4. Longest trip for each day (return the pickup day of the single longest trip)
SELECT CAST(lpep_pickup_datetime AS DATE) AS pickup_day
FROM trips
WHERE lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
  AND lpep_pickup_datetime <  TIMESTAMP '2025-12-01'
  AND trip_distance < 100
ORDER BY trip_distance DESC, lpep_pickup_datetime ASC
LIMIT 1;

-- Q5. Biggest pickup zone by total_amount SUM on 2025-11-18
SELECT z."Zone" AS pickup_zone,
       SUM(t.total_amount) AS total_amount_sum
FROM trips t
JOIN zones z ON t.PULocationID = z.LocationID
WHERE CAST(t.lpep_pickup_datetime AS DATE) = DATE '2025-11-18'
GROUP BY 1
ORDER BY 2 DESC
LIMIT 1;

-- Q6. Largest tip: pickup zone = East Harlem North; return dropoff zone with max tip_amount
SELECT zdo."Zone" AS dropoff_zone,
       MAX(t.tip_amount) AS max_tip
FROM trips t
JOIN zones zpu ON t.PULocationID = zpu.LocationID
JOIN zones zdo ON t.DOLocationID = zdo.LocationID
WHERE t.lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
  AND t.lpep_pickup_datetime <  TIMESTAMP '2025-12-01'
  AND zpu."Zone" = 'East Harlem North'
GROUP BY 1
ORDER BY 2 DESC, 1 ASC
LIMIT 1;

