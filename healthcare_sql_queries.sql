-- ============================================================
-- Healthcare Patient Data — SQL Analysis Queries
-- Compatible with: PostgreSQL / MySQL / SQLite
-- ============================================================
-- SETUP: Import healthcare_cleaned.csv as table: healthcare_patients
-- ============================================================


-- ============================================================
-- TABLE SETUP (SQLite / PostgreSQL)
-- ============================================================
/*
CREATE TABLE healthcare_patients (
    Name                TEXT,
    Age                 INTEGER,
    Gender              TEXT,
    Blood_Type          TEXT,
    Medical_Condition   TEXT,
    Date_of_Admission   DATE,
    Doctor              TEXT,
    Hospital            TEXT,
    Insurance_Provider  TEXT,
    Billing_Amount      FLOAT,
    Room_Number         INTEGER,
    Admission_Type      TEXT,
    Discharge_Date      DATE,
    Medication          TEXT,
    Test_Results        TEXT,
    Length_of_Stay      INTEGER,
    Admission_Year      INTEGER,
    Admission_Month     INTEGER
);
*/


-- ============================================================
-- QUERY 1: Total Patients & Average Billing Overview
-- ============================================================
SELECT
    COUNT(*)                          AS total_patients,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing,
    ROUND(MAX(Billing_Amount), 2)     AS max_billing,
    ROUND(MIN(Billing_Amount), 2)     AS min_billing,
    ROUND(AVG(Length_of_Stay), 1)     AS avg_stay_days
FROM healthcare_patients;


-- ============================================================
-- QUERY 2: Patient Count & Avg Billing by Medical Condition
-- ============================================================
SELECT
    Medical_Condition,
    COUNT(*)                          AS patient_count,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing,
    ROUND(AVG(Length_of_Stay), 1)     AS avg_stay_days
FROM healthcare_patients
GROUP BY Medical_Condition
ORDER BY avg_billing DESC;


-- ============================================================
-- QUERY 3: Top 5 Highest Billing Records
-- ============================================================
SELECT
    Name,
    Age,
    Medical_Condition,
    Insurance_Provider,
    ROUND(Billing_Amount, 2)          AS billing_amount,
    Length_of_Stay
FROM healthcare_patients
ORDER BY Billing_Amount DESC
LIMIT 5;


-- ============================================================
-- QUERY 4: Admission Type vs Test Results Breakdown
-- ============================================================
SELECT
    Admission_Type,
    Test_Results,
    COUNT(*)                          AS patient_count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY Admission_Type), 1) AS pct_within_admission
FROM healthcare_patients
GROUP BY Admission_Type, Test_Results
ORDER BY Admission_Type, patient_count DESC;


-- ============================================================
-- QUERY 5: Insurance Provider — Coverage & Avg Billing
-- ============================================================
SELECT
    Insurance_Provider,
    COUNT(*)                          AS patients_covered,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing,
    ROUND(SUM(Billing_Amount), 2)     AS total_billed
FROM healthcare_patients
GROUP BY Insurance_Provider
ORDER BY patients_covered DESC;


-- ============================================================
-- QUERY 6: Monthly Admission Trends
-- ============================================================
SELECT
    Admission_Year,
    Admission_Month,
    COUNT(*)                          AS admissions
FROM healthcare_patients
GROUP BY Admission_Year, Admission_Month
ORDER BY Admission_Year, Admission_Month;


-- ============================================================
-- QUERY 7: Gender-wise Distribution per Medical Condition
-- ============================================================
SELECT
    Medical_Condition,
    Gender,
    COUNT(*)                          AS patient_count,
    ROUND(AVG(Age), 1)                AS avg_age,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing
FROM healthcare_patients
GROUP BY Medical_Condition, Gender
ORDER BY Medical_Condition, Gender;


-- ============================================================
-- QUERY 8: Most Prescribed Medications per Condition
-- ============================================================
SELECT
    Medical_Condition,
    Medication,
    COUNT(*)                          AS prescription_count
FROM healthcare_patients
GROUP BY Medical_Condition, Medication
ORDER BY Medical_Condition, prescription_count DESC;


-- ============================================================
-- QUERY 9: Age Group Analysis
-- ============================================================
SELECT
    CASE
        WHEN Age < 20  THEN 'Under 20'
        WHEN Age < 40  THEN '20-39'
        WHEN Age < 60  THEN '40-59'
        WHEN Age < 80  THEN '60-79'
        ELSE '80+'
    END                               AS age_group,
    COUNT(*)                          AS patient_count,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing,
    ROUND(AVG(Length_of_Stay), 1)     AS avg_stay
FROM healthcare_patients
GROUP BY age_group
ORDER BY age_group;


-- ============================================================
-- QUERY 10: Hospital Performance
-- ============================================================
SELECT
    Hospital,
    COUNT(*)                          AS total_patients,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing,
    ROUND(AVG(Length_of_Stay), 1)     AS avg_stay_days
FROM healthcare_patients
GROUP BY Hospital
ORDER BY total_patients DESC
LIMIT 10;


-- ============================================================
-- QUERY 11: Abnormal Test Results — High Risk Patients
-- ============================================================
SELECT
    Medical_Condition,
    COUNT(*)                          AS abnormal_cases,
    ROUND(AVG(Age), 1)                AS avg_age,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing
FROM healthcare_patients
WHERE Test_Results = 'Abnormal'
GROUP BY Medical_Condition
ORDER BY abnormal_cases DESC;


-- ============================================================
-- QUERY 12: Doctor Workload
-- ============================================================
SELECT
    Doctor,
    COUNT(*)                          AS patients_handled,
    ROUND(AVG(Billing_Amount), 2)     AS avg_billing_per_patient
FROM healthcare_patients
GROUP BY Doctor
ORDER BY patients_handled DESC
LIMIT 10;
