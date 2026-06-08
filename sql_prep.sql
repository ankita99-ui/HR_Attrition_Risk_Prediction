CREATE OR REPLACE TABLE hr_attrition_analytics AS
SELECT
    Age,
    MonthlyIncome,
    YearsAtCompany,
    OverTime,
    Attrition,
    CASE
        WHEN YearsAtCompany <= 1 THEN '0-1 Years'
        WHEN YearsAtCompany BETWEEN 2 AND 4 THEN '2-4 Years'
        WHEN YearsAtCompany BETWEEN 5 AND 9 THEN '5-9 Years'
        ELSE '10+ Years'
    END AS tenure_band,
    CASE
        WHEN MonthlyIncome < 3000 THEN 'Low'
        WHEN MonthlyIncome BETWEEN 3000 AND 7000 THEN 'Medium'
        ELSE 'High'
    END AS income_band,
    CASE
        WHEN OverTime IN ('Yes','yes','YES') THEN 1
        WHEN OverTime IN ('No','no','NO') THEN 0
        ELSE TRY_CAST(OverTime AS INTEGER)
    END AS overtime_flag,
    CASE
        WHEN Attrition IN ('Yes','yes','YES') THEN 1
        WHEN Attrition IN ('No','no','NO') THEN 0
        ELSE TRY_CAST(Attrition AS INTEGER)
    END AS attrition_flag
FROM HR_Employee_Attrition
WHERE Attrition IS NOT NULL
  AND Age BETWEEN 18 AND 65
  AND MonthlyIncome > 0;