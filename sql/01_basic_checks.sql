SELECT
    COUNT(*) AS total_nav_records,
    COUNT(DISTINCT amfi_code) AS total_funds,
    MIN(date) AS first_date,
    MAX(date) AS last_date
FROM nav_history;