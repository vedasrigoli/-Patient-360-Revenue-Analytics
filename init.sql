-- database/init.sql

-- 1. PATIENTS
-- Core demographics. We use UUID for IDs because Synthea generates UUID strings.
CREATE TABLE IF NOT EXISTS patients (
    id UUID PRIMARY KEY,
    birthdate DATE,
    deathdate DATE,
    ssn VARCHAR(20),
    drivers VARCHAR(20),
    passport VARCHAR(20),
    prefix VARCHAR(10),
    first VARCHAR(50),
    last VARCHAR(50),
    suffix VARCHAR(10),
    maiden VARCHAR(50),
    marital CHAR(1),
    race VARCHAR(50),
    ethnicity VARCHAR(50),
    gender CHAR(1),
    birthplace VARCHAR(100),
    address VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50),
    county VARCHAR(50),
    fips VARCHAR(10),
    zip VARCHAR(10),
    lat DECIMAL(10,6),
    lon DECIMAL(10,6),
    healthcare_expenses DECIMAL(10, 2), -- Summary cost column
    healthcare_coverage DECIMAL(10, 2)  -- Summary coverage column
);

-- 2. ENCOUNTERS
-- A visit to the doctor. Critical for "Churn Analysis" (Date of visit).
CREATE TABLE IF NOT EXISTS encounters (
    id UUID PRIMARY KEY,
    date TIMESTAMP,
    patient UUID, -- We will link this to patients.id later
    code VARCHAR(50), -- SNOMED Code for the visit type
    description VARCHAR(255), -- e.g. "Wellness Visit"
    base_encounter_cost DECIMAL(10, 2), -- Cost before insurance
    total_claim_cost DECIMAL(10, 2),    -- The billed amount (Revenue)
    payer_coverage DECIMAL(10, 2),      -- How much insurance paid
    reasoncode VARCHAR(50),             -- Diagnosis code linked to visit
    reasondescription VARCHAR(255)
);

-- 3. MEDICATIONS
-- Prescriptions. Critical for "Product Basket Analysis".
CREATE TABLE IF NOT EXISTS medications (
    start DATE,
    stop DATE,
    patient UUID,
    payer UUID,
    encounter UUID,
    code VARCHAR(50), -- RxNorm Code
    description VARCHAR(255), -- e.g. "Metformin"
    base_cost DECIMAL(10, 2),
    payer_coverage DECIMAL(10, 2),
    dispenses INT,
    totalcost DECIMAL(10, 2),
    reasoncode VARCHAR(50),
    reasondescription VARCHAR(255)
);

-- 4. CONDITIONS
-- Diagnoses. Critical for grouping revenue by "Medical Condition".
CREATE TABLE IF NOT EXISTS conditions (
    start DATE,
    stop DATE,
    patient UUID,
    encounter UUID,
    code VARCHAR(50),
    description VARCHAR(255) -- e.g. "Diabetes"
);

-- 5. PAYERS
-- Insurance companies. Good for analyzing revenue sources.
CREATE TABLE IF NOT EXISTS payers (
    id UUID PRIMARY KEY,
    name VARCHAR(255),
    address VARCHAR(100),
    city VARCHAR(50),
    state_headquartered VARCHAR(50),
    zip VARCHAR(10),
    phone VARCHAR(20)
);

-- OPTIONAL: Create indexes to make the Analytics Queries faster
-- This is a great "Bonus Task" for interns to discover on their own.
CREATE INDEX IF NOT EXISTS idx_encounters_patient ON encounters(patient);
CREATE INDEX IF NOT EXISTS idx_conditions_patient ON conditions(patient);