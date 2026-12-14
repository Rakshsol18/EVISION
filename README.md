# EVISION: Indian Electric Vehicle Market Analysis
> **Portfolio Piece for Audit & Assurance – Data & Analytics Interview**  
> *Focusing on Data Cleaning Auditability, SQL Verification, Reconciliation, & Prudent Analytics Interpretation.*

---

## 📌 Project Overview
**EVISION** is an end-to-end data analytics and audit integrity project examining the electric vehicle (EV) market landscape across Indian states and vehicle categories from 2014 to 2024. Designed specifically for an **Audit & Assurance – Data & Analytics** framework, this project emphasizes:
1. **Auditable Cleaning Lineage**: Complete row-count logging at every data transformation stage.
2. **Data Validation Assertions**: Rigorous checks enforcing zero missing values, zero duplicates, non-negative volume bounds, and valid date bounds.
3. **SQL Analysis & Window Functions**: Relational database queries analyzing market trends, category distributions, state volumes, and windowed YoY growth (`LAG`).
4. **Pandas vs. SQL Reconciliation**: Formal reconciliation verifying total registrations across Pandas and MySQL down to the single digit (`3,563,459`).
5. **Cautious Data Interpretation**: Market opportunity matrix and consumer proxy segmentation utilizing prudent assurance language.

---

## 📊 Dataset Metadata & Provenance (Phase 0)

| Metadata Attribute | Detail |
| :--- | :--- |
| **Dataset Title** | Electric Vehicle Sales by State in India |
| **Data Origin** | MoRTH Vahan Sewa Portal (Ministry of Road Transport and Highways, Govt. of India) |
| **Repository Source** | [GitHub Raw Source Link](https://raw.githubusercontent.com/Abhijeet107/Electric-Vehicle-Sales-by-State-in-India/main/Electric%20Vehicle%20Sales%20by%20State%20in%20India.csv) |
| **Kaggle Reference** | [Kaggle - Electric Vehicle Sales by State in India](https://www.kaggle.com/datasets/georgeroy/electric-vehicle-sales-by-state-in-india) |
| **Access Date** | September 16, 2026 |
| **Raw Volume** | 96,845 raw records |
| **Time Period** | 2014 – 2024 (11 Fiscal Years) |
| **Geographic Scope** | 34 Indian States & Union Territories |

---

## 📁 Directory Structure

```text
EVISION/
├── data/
│   ├── raw/
│   │   └── ev_market_raw.csv           # Unmodified source CSV (96,845 rows)
│   └── cleaned/
│       └── ev_market_cleaned.csv       # Validated & cleaned audit output (13,863 rows)
├── notebooks/
│   └── EVISION_Analysis.ipynb          # End-to-end Jupyter notebook with audit logs & charts
├── sql/
│   ├── create_database.sql             # SQL script initializing 'evision' DB
│   ├── create_tables.sql               # Relational DDL for 'ev_market' table
│   └── analysis_queries.sql            # Analytical queries 1-5 (including windowed YoY growth)
├── visuals/
│   ├── yearly_growth.png               # High-res chart: EV registration growth (2014-2024)
│   ├── category_analysis.png           # High-res chart: Vehicle category distribution
│   └── state_analysis.png              # High-res chart: Top 10 registration volume states
├── clean_and_analyze.py                # Automated Python cleaning & EDA pipeline
├── setup_mysql.py                      # Database loading, query execution, & reconciliation script
├── requirements.txt                    # Project dependency specification
└── README.md                           # Audit documentation & findings summary
```

---

## 🛠️ Installation & Execution Guide

### Prerequisites
- **Python 3.10+**
- **MySQL Server 8.0+** (Optional: script includes automated embedded SQL fallback for verification)

### Step 1: Clone / Navigate to Project Directory
```bash
cd "C:\Users\RAKSHITHA S N\.gemini\antigravity\scratch\EVISION"
```

### Step 2: Install Python Dependencies
```bash
python -m pip install -r requirements.txt
```

### Step 3: Run Data Cleaning & Python EDA Pipeline
```bash
python clean_and_analyze.py
```
*Outputs clean CSV to `data/cleaned/ev_market_cleaned.csv` and charts to `visuals/`.*

### Step 4: Run MySQL Setup & Reconciliation Script
```bash
python setup_mysql.py
```
*Creates `evision` DB, `ev_market` table, ingests clean CSV, runs analysis queries, and prints formal audit reconciliation report.*

---

## 🔍 Auditable Cleaning Lineage (Row-Count Log)

To ensure full auditability, every data transformation step records its row count:

| Transformation Stage | Row Count | Operational Details |
| :--- | :---: | :--- |
| **1. Raw CSV Ingestion** | `96,845` | Unprocessed dataset loaded |
| **2. Null Handling** | `96,845` | Zero null values detected in key columns |
| **3. Deduplication** | `13,863` | `82,982` duplicate metric records removed |
| **4. String Standardization** | `13,863` | Whitespace trimmed; title-cased `state`, `vehicle_category`, `ev_type` |
| **5. Numeric Bounds Filter** | `13,863` | Validated non-negative `registrations` (0 negative records found) |
| **6. Year Validation** | `13,863` | Validated date range (2014–2024) |
| **Final Clean Output** | **`13,863`** | Exported to `data/cleaned/ev_market_cleaned.csv` |

---

## 📈 Summary of Key Analytical Findings

### 1. Overall Market Volume & YoY Growth
- **Total EV Registrations (2014–2024)**: **3,563,459 units**.
- **Growth Surge**: Adoption expanded exponentially from **1,877 units** in 2014 to a peak of **1,516,778 units** in 2023.
- **YoY Peak**: 2022 witnessed a **+209.9% YoY surge**, driven by post-pandemic policy incentives and battery cost drops.

### 2. Vehicle Category Composition
- **2-Wheelers (50.44% / 1,797,563 units)**: Dominates the Indian EV landscape, proving that personal micro-mobility leads adoption.
- **3-Wheelers (45.06% / 1,605,827 units)**: Form the backbone of commercial last-mile passenger and goods transport.
- **4-Wheelers (4.09% / 145,812 units)**: Emerging private passenger and fleet adoption segment.
- **Buses & Others (0.40% / 14,257 units)**: Public transport and specialized industrial utility applications.

### 3. Top 10 States by Registration Volume
*(Prudently described as "states with higher registration volumes", not "best states".)*
1. **Uttar Pradesh**: 728,199 units (Lead driver in 3W e-rickshaw adoption)
2. **Maharashtra**: 399,876 units
3. **Karnataka**: 313,339 units
4. **Delhi**: 264,179 units
5. **Rajasthan**: 226,651 units
6. **Bihar**: 212,763 units
7. **Tamil Nadu**: 205,257 units
8. **Gujarat**: 175,467 units
9. **Assam**: 151,534 units
10. **Kerala**: 132,463 units

### 4. Consumer Segmentation (Proxy Analysis)
Vehicle categories serve as a proxy for market use-case:
- **2W**: Personal commuting & low-cost suburban mobility.
- **3W**: Commercial e-rickshaws, urban passenger shuttles, & e-commerce goods delivery.
- **4W**: Urban middle-class personal cars & ride-hailing taxi fleets.
- **Buses**: Municipal green transit fleets & corporate commuter shuttles.

### 5. Market Opportunity Matrix
State volume crossed against growth rate highlights four distinct operational patterns:
- **High Volume / High Growth (Established Opportunity)**: *e.g., Chhattisgarh* (High adoption + accelerating growth).
- **High Volume / Low Growth (Mature Market)**: *e.g., Uttar Pradesh, Assam, Bihar* (Large base, stabilizing growth rate).
- **Low Volume / High Growth (Emerging Opportunity)**: *e.g., Chandigarh, Goa, Arunachal Pradesh* (Rapid growth on smaller base).
- **Low Volume / Low Growth (Niche Market)**: *e.g., Andaman & Nicobar Islands*.

---

## 🧮 Pandas vs. MySQL Reconciliation Result

In audit and assurance, validating that transformation pipelines preserve total financial or metric volume is critical.

$$\text{Reconciliation Discrepancy} = \text{Total Registrations}_{\text{Pandas}} - \text{Total Registrations}_{\text{MySQL}}$$

```text
============================================================
AUDIT RECONCILIATION RESULT
============================================================
Pandas DataFrame Total Registrations : 3,563,459
MySQL Table Total Registrations     : 3,563,459
Variance / Discrepancy             : 0
RECONCILIATION STATUS: MATCH CONFIRMED (100% Data Integrity).
```
**Conclusion**: Zero variance confirmed across Python Pandas data processing and SQL relational database ingestion.

---

## ⚠️ Data Limitations & Audit Disclaimers

1. **Proxy Segmentation**: Demographic attributes (e.g., consumer age, household income, gender) were not present in the official registration dataset. All consumer segmentation figures represent **use-case proxy mappings** based on vehicle category.
2. **Geographic Granularity**: Data is aggregated at state and annual levels. Regional sub-district or city-level nuances are not reflected.
3. **Phase 2 Stretch Note (Manufacturer Layer)**: OEM/Manufacturer data is published by VAHAN as a separate maker-wise export. Any cross-merging of manufacturer datasets must account for reporting latency differences between state category exports and maker-wise exports.
4. **Prudent Language Standard**: High registration volume indicates historical adoption patterns and potential areas for further operational investigation, rather than proven future commercial performance.
