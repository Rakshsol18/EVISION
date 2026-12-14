-- EVISION Analytical Queries
USE evision;

-- 1. Total registrations
SELECT SUM(registrations) AS total_registrations FROM ev_market;

-- 2. Year-wise registrations
SELECT year, SUM(registrations) AS total_registrations
FROM ev_market GROUP BY year ORDER BY year;

-- 3. Category-wise registrations
SELECT vehicle_category, SUM(registrations) AS total_registrations
FROM ev_market GROUP BY vehicle_category ORDER BY total_registrations DESC;

-- 4. Top 10 states
SELECT state, SUM(registrations) AS total_registrations
FROM ev_market GROUP BY state ORDER BY total_registrations DESC LIMIT 10;

-- 5. Year-over-year growth by state (window function)
SELECT
    state, year,
    SUM(registrations) AS total_registrations,
    LAG(SUM(registrations)) OVER (PARTITION BY state ORDER BY year) AS prev_year_registrations,
    ROUND(
        (SUM(registrations) - LAG(SUM(registrations)) OVER (PARTITION BY state ORDER BY year))
        / LAG(SUM(registrations)) OVER (PARTITION BY state ORDER BY year) * 100.0, 2
    ) AS yoy_growth_pct
FROM ev_market GROUP BY state, year ORDER BY state, year;
