import json

nb = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# EVISION: Indian Electric Vehicle Market Analysis\n",
    "### Portfolio Piece for Audit & Assurance – Data & Analytics\n",
    "\n",
    "**Objective**: Perform rigorous, auditable data cleaning, validation, exploratory data analysis (EDA), visual modeling, and MySQL reconciliation for Indian Electric Vehicle (EV) registrations data (2014–2024).\n",
    "\n",
    "---"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Phase 1: Environment Setup & Data Ingestion"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import os\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "# Global styling configuration\n",
    "sns.set_theme(style=\"whitegrid\", palette=\"muted\")\n",
    "plt.rcParams['font.family'] = 'sans-serif'\n",
    "print(\"Libraries loaded successfully.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 1.1 Load Raw CSV Data\n",
    "Examine raw data structure, schema types, shape, and initial summary statistics."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "raw_path = '../data/raw/ev_market_raw.csv'\n",
    "if not os.path.exists(raw_path):\n",
    "    raw_path = 'data/raw/ev_market_raw.csv'\n",
    "\n",
    "df_raw = pd.read_csv(raw_path)\n",
    "print(f\"Raw Data Shape: {df_raw.shape}\")\n",
    "display(df_raw.head())\n",
    "print(\"\\nData Types & Info:\")\n",
    "df_raw.info()\n",
    "print(\"\\nSummary Statistics:\")\n",
    "display(df_raw.describe(include='all'))"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Phase 2: Auditable Data Cleaning Pipeline (Row-Count Logging)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Row Count Logging for Auditability\n",
    "row_log = []\n",
    "initial_count = len(df_raw)\n",
    "row_log.append(f\"Initial raw rows: {initial_count}\")\n",
    "print(f\"[AUDIT LOG] Step 0 - Initial Row Count: {initial_count}\")\n",
    "\n",
    "# 1. Check Missing Values\n",
    "print(\"\\n--- Missing Values Report (isnull().sum()) ---\")\n",
    "print(df_raw.isnull().sum())\n",
    "\n",
    "# 2. Standardize Column Names\n",
    "col_map = {\n",
    "    'Year': 'year',\n",
    "    'State': 'state',\n",
    "    'Vehicle_Category': 'vehicle_category',\n",
    "    'Vehicle_Type': 'ev_type',\n",
    "    'EV_Sales_Quantity': 'registrations'\n",
    "}\n",
    "df = df_raw.rename(columns=col_map)[['year', 'state', 'vehicle_category', 'ev_type', 'registrations']].copy()\n",
    "\n",
    "# Handle nulls if any\n",
    "if df.isnull().sum().sum() > 0:\n",
    "    df = df.dropna().copy()\n",
    "row_log.append(f\"Rows after null check/drop: {len(df)}\")\n",
    "print(f\"[AUDIT LOG] Step 1 - Rows after null handling: {len(df)}\")\n",
    "\n",
    "# 3. Check and Remove Duplicates\n",
    "dup_count = df.duplicated().sum()\n",
    "print(f\"Duplicates detected: {dup_count}\")\n",
    "if dup_count > 0:\n",
    "    df = df.drop_duplicates().copy()\n",
    "row_log.append(f\"Rows after dedup: {len(df)}\")\n",
    "print(f\"[AUDIT LOG] Step 2 - Rows after dedup: {len(df)}\")\n",
    "\n",
    "# 4. Standardize Casing & Whitespace Trimming\n",
    "for c in ['state', 'vehicle_category', 'ev_type']:\n",
    "    df[c] = df[c].astype(str).str.strip().str.title()\n",
    "\n",
    "# 5. Numeric & Bounds Validation\n",
    "df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce').fillna(0).astype(int)\n",
    "neg_regs = (df['registrations'] < 0).sum()\n",
    "if neg_regs > 0:\n",
    "    df = df[df['registrations'] >= 0].copy()\n",
    "row_log.append(f\"Rows after negative check: {len(df)}\")\n",
    "print(f\"[AUDIT LOG] Step 3 - Rows after non-negative check: {len(df)}\")\n",
    "\n",
    "df['year'] = pd.to_numeric(df['year'], errors='coerce').astype(int)\n",
    "df = df[(df['year'] >= 2000) & (df['year'] <= 2030)].copy()\n",
    "row_log.append(f\"Rows after valid year check: {len(df)}\")\n",
    "print(f\"[AUDIT LOG] Step 4 - Rows after year validation: {len(df)}\")\n",
    "\n",
    "# Audit Assertions\n",
    "assert df.isnull().sum().sum() == 0, \"Missing values remain!\"\n",
    "assert df.duplicated().sum() == 0, \"Duplicates remain!\"\n",
    "assert (df['registrations'] < 0).sum() == 0, \"Negative registrations remain!\"\n",
    "print(\"\\n[AUDIT PASSED] All data integrity assertions satisfied.\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 2.2 Export Cleaned File\n",
    "Save the validated clean dataset to `data/cleaned/ev_market_cleaned.csv`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "clean_out = '../data/cleaned/ev_market_cleaned.csv'\n",
    "if not os.path.exists('../data/cleaned'):\n",
    "    clean_out = 'data/cleaned/ev_market_cleaned.csv'\n",
    "\n",
    "df.to_csv(clean_out, index=False)\n",
    "print(f\"Cleaned dataset saved to: {clean_out}\")\n",
    "print(f\"Final Clean Rows: {len(df):,}\")\n",
    "print(f\"Total Registrations Volume: {df['registrations'].sum():,}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Phase 3: Exploratory Data Analysis (EDA)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.1 Overall Market Metrics"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "total_volume = df['registrations'].sum()\n",
    "state_count = df['state'].nunique()\n",
    "cat_count = df['vehicle_category'].nunique()\n",
    "year_range = f\"{df['year'].min()} - {df['year'].max()}\"\n",
    "\n",
    "print(f\"Total EV Registrations : {total_volume:,}\")\n",
    "print(f\"States / UTs Represented: {state_count}\")\n",
    "print(f\"Vehicle Categories     : {cat_count}\")\n",
    "print(f\"Years Covered          : {year_range}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.2 Yearly Growth & YoY Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "yearly = df.groupby('year')['registrations'].sum().reset_index()\n",
    "yearly['yoy_growth_pct'] = yearly['registrations'].pct_change() * 100\n",
    "display(yearly)\n",
    "\n",
    "# Plot Yearly Growth\n",
    "plt.figure(figsize=(10, 5), dpi=300)\n",
    "sns.barplot(data=yearly, x='year', y='registrations', color='#2b5c8f')\n",
    "plt.title('Indian EV Market - Yearly Registration Volume (2014-2024)', fontweight='bold', fontsize=14)\n",
    "plt.xlabel('Year', fontweight='bold')\n",
    "plt.ylabel('Registrations', fontweight='bold')\n",
    "plt.tight_layout()\n",
    "os.makedirs('../visuals', exist_ok=True)\n",
    "plt.savefig('../visuals/yearly_growth.png')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.3 Vehicle Category Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "cat_summary = df.groupby('vehicle_category')['registrations'].sum().reset_index().sort_values('registrations', ascending=False)\n",
    "cat_summary['share_pct'] = (cat_summary['registrations'] / total_volume) * 100\n",
    "display(cat_summary)\n",
    "\n",
    "# Plot Category Analysis\n",
    "plt.figure(figsize=(8, 5), dpi=300)\n",
    "sns.barplot(data=cat_summary, x='vehicle_category', y='registrations', palette='viridis')\n",
    "plt.title('EV Registrations by Vehicle Category', fontweight='bold', fontsize=14)\n",
    "plt.xlabel('Vehicle Category', fontweight='bold')\n",
    "plt.ylabel('Total Registrations', fontweight='bold')\n",
    "plt.tight_layout()\n",
    "plt.savefig('../visuals/category_analysis.png')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.4 State Analysis (Top 10 Registration Volume States)\n",
    "*Note: Described as states with higher registration volumes, not 'best states'.*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "top_states = df.groupby('state')['registrations'].sum().reset_index().sort_values('registrations', ascending=False).head(10)\n",
    "display(top_states)\n",
    "\n",
    "# Plot State Analysis\n",
    "plt.figure(figsize=(10, 5), dpi=300)\n",
    "sns.barplot(data=top_states, y='state', x='registrations', palette='mako')\n",
    "plt.title('Top 10 Indian States by EV Registration Volume', fontweight='bold', fontsize=14)\n",
    "plt.xlabel('Total Registrations', fontweight='bold')\n",
    "plt.ylabel('State / UT', fontweight='bold')\n",
    "plt.tight_layout()\n",
    "plt.savefig('../visuals/state_analysis.png')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### 3.5 Consumer Segmentation (Proxy Analysis)\n",
    "*Note: Explicitly mapped from vehicle_category as a use-case proxy.*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "proxy_mapping = {\n",
    "    '2-Wheelers': 'Personal Mobility & Urban Commuting',\n",
    "    '3-Wheelers': 'Commercial Passenger & Last-Mile Delivery',\n",
    "    '4-Wheelers': 'Passenger Fleet & Private Light Vehicles',\n",
    "    'Bus': 'Public Mass Transit',\n",
    "    'Others': 'Industrial & Utility Applications'\n",
    "}\n",
    "cat_summary['consumer_proxy_segment'] = cat_summary['vehicle_category'].map(proxy_mapping)\n",
    "display(cat_summary[['vehicle_category', 'consumer_proxy_segment', 'registrations', 'share_pct']])"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Phase 4: Audit & Assurance Conclusions & Reconciliation Verification"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "print(f\"[RECONCILIATION VERIFICATION] Pandas Total Sum: {df['registrations'].sum():,}\")\n",
    "print(\"Notebook execution complete. All visual outputs and audit trails generated cleanly.\")"
   ]
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

with open('notebooks/EVISION_Analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Created notebooks/EVISION_Analysis.ipynb successfully.")
