import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_cleaning_pipeline():
    print("=" * 60)
    print("PHASE 1: AUDITABLE DATA CLEANING PIPELINE")
    print("=" * 60)
    
    raw_path = 'data/raw/ev_market_raw.csv'
    cleaned_path = 'data/cleaned/ev_market_cleaned.csv'
    
    df_raw = pd.read_csv(raw_path)
    
    print("\n--- 1. Raw Dataset Inspection ---")
    print(f"Shape: {df_raw.shape}")
    print("\nFirst 5 rows (.head()):")
    print(df_raw.head())
    print("\nData Types (.info()):")
    df_raw.info()
    print("\nSummary Statistics (.describe()):")
    print(df_raw.describe(include='all'))
    
    row_log = []
    initial_rows = len(df_raw)
    row_log.append(f"Initial raw rows: {initial_rows}")
    print(f"\n[AUDIT LOG] Initial row count: {initial_rows}")
    
    # Missing values report
    print("\n--- 2. Missing Values Check (isnull().sum()) ---")
    missing_report = df_raw.isnull().sum()
    print(missing_report)
    
    # Standardize column names
    print("\n--- 3. Standardize Column Names ---")
    df = df_raw.copy()
    # Map raw columns to requested clean schema: year, state, vehicle_category, ev_type, registrations
    col_map = {
        'Year': 'year',
        'State': 'state',
        'Vehicle_Category': 'vehicle_category',
        'Vehicle_Type': 'ev_type',
        'EV_Sales_Quantity': 'registrations'
    }
    df = df.rename(columns=col_map)
    # Keep only relevant clean columns
    keep_cols = ['year', 'state', 'vehicle_category', 'ev_type', 'registrations']
    df = df[keep_cols]
    print(f"Standardized columns: {list(df.columns)}")
    
    # Handle missing values
    if df.isnull().sum().sum() > 0:
        df = df.dropna().copy()
        print(f"[AUDIT LOG] Rows after dropping missing values: {len(df)}")
        row_log.append(f"Rows after drop missing: {len(df)}")
    else:
        print("[AUDIT LOG] No missing values found in key columns.")
        row_log.append(f"Rows after drop missing: {len(df)}")
        
    # Check duplicates
    print("\n--- 4. Duplicates Check & Removal ---")
    dup_count = df.duplicated().sum()
    print(f"Duplicates detected: {dup_count}")
    if dup_count > 0:
        df = df.drop_duplicates().copy()
    print(f"[AUDIT LOG] Rows after dedup: {len(df)}")
    row_log.append(f"Rows after dedup: {len(df)}")
    
    # Trim whitespace and standardize casing
    print("\n--- 5. String Normalization (Trimming & Casing) ---")
    for col in ['state', 'vehicle_category', 'ev_type']:
        df[col] = df[col].astype(str).str.strip().str.title()
    
    # Convert and validate registrations numeric
    print("\n--- 6. Numeric & Value Bounds Validation ---")
    df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce').fillna(0).astype(int)
    
    # Flag and remove negative registrations
    neg_count = (df['registrations'] < 0).sum()
    print(f"Negative registration records flagged: {neg_count}")
    if neg_count > 0:
        df = df[df['registrations'] >= 0].copy()
    print(f"[AUDIT LOG] Rows after filtering negative registrations: {len(df)}")
    row_log.append(f"Rows after negative check: {len(df)}")
    
    # Convert and validate year
    df['year'] = pd.to_numeric(df['year'], errors='coerce').astype(int)
    df = df[(df['year'] >= 2000) & (df['year'] <= 2030)].copy()
    print(f"[AUDIT LOG] Rows after year validation: {len(df)}")
    row_log.append(f"Rows after valid year check: {len(df)}")
    
    # Final Validation Assertions
    assert df.isnull().sum().sum() == 0, "Validation Error: Missing values remain!"
    assert df.duplicated().sum() == 0, "Validation Error: Duplicate rows remain!"
    assert (df['registrations'] < 0).sum() == 0, "Validation Error: Negative registrations remain!"
    
    print("\n--- 7. Export Cleaned Dataset ---")
    df.to_csv(cleaned_path, index=False)
    print(f"Cleaned dataset successfully exported to: {cleaned_path}")
    print(f"Final Cleaned Rows: {len(df)}")
    print(f"Total Cleaned Registrations Volume: {df['registrations'].sum():,}")
    
    return df, row_log

def run_python_eda(df):
    print("\n" + "=" * 60)
    print("PHASE 2: PYTHON EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 60)
    
    total_registrations = df['registrations'].sum()
    num_states = df['state'].nunique()
    num_categories = df['vehicle_category'].nunique()
    years_covered = sorted(df['year'].unique())
    
    print(f"Overall Market Summary:")
    print(f"  - Total EV Registrations: {total_registrations:,}")
    print(f"  - Number of States/UTs: {num_states}")
    print(f"  - Number of Vehicle Categories: {num_categories}")
    print(f"  - Years Covered: {years_covered[0]} to {years_covered[-1]}")
    
    # Styling for charts
    sns.set_theme(style="whitegrid", palette="muted")
    os.makedirs('visuals', exist_ok=True)
    
    # 1. Yearly Growth Analysis
    print("\n--- 1. Yearly Registrations & YoY Growth ---")
    yearly = df.groupby("year")["registrations"].sum().reset_index()
    yearly["yoy_growth_pct"] = yearly["registrations"].pct_change() * 100
    print(yearly.to_string(index=False))
    
    plt.figure(figsize=(10, 6), dpi=300)
    ax1 = plt.gca()
    bars = ax1.bar(yearly['year'].astype(str), yearly['registrations'] / 1e3, color='#2b5c8f', alpha=0.85, width=0.5, label='Registrations (Thousands)')
    ax1.set_xlabel('Year', fontsize=12, fontweight='bold', labelpad=10)
    ax1.set_ylabel('EV Registrations (Thousands)', fontsize=12, fontweight='bold', color='#2b5c8f')
    ax1.tick_params(axis='y', labelcolor='#2b5c8f')
    
    # Annotate bar counts
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax1.annotate(f'{height:.1f}K',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9, fontweight='bold')

    plt.title('Indian EV Market - Yearly Registration Growth (2014-2024)', fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig('visuals/yearly_growth.png')
    plt.close()
    print("Saved chart: visuals/yearly_growth.png")
    
    # 2. Category Analysis
    print("\n--- 2. Vehicle Category Analysis ---")
    cat_df = df.groupby("vehicle_category")["registrations"].sum().reset_index().sort_values("registrations", ascending=False)
    cat_df['share_pct'] = (cat_df['registrations'] / total_registrations) * 100
    print(cat_df.to_string(index=False))
    
    plt.figure(figsize=(9, 5.5), dpi=300)
    palette = sns.color_palette("viridis", len(cat_df))
    ax = sns.barplot(data=cat_df, x='vehicle_category', y='registrations', hue='vehicle_category', palette=palette, legend=False)
    plt.title('EV Registrations by Vehicle Category', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Vehicle Category', fontsize=12, fontweight='bold')
    plt.ylabel('Total Registrations', fontsize=12, fontweight='bold')
    
    for p in ax.patches:
        height = p.get_height()
        pct = (height / total_registrations) * 100
        ax.annotate(f'{int(height):,}\n({pct:.1f}%)',
                    xy=(p.get_x() + p.get_width() / 2, height),
                    xytext=(0, 5), textcoords="offset points",
                    ha='center', va='bottom', fontsize=10, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig('visuals/category_analysis.png')
    plt.close()
    print("Saved chart: visuals/category_analysis.png")
    
    # 3. State Analysis (Top 10 States by Registration Volume)
    print("\n--- 3. Top 10 States by Registration Volume ---")
    state_df = df.groupby("state")["registrations"].sum().reset_index().sort_values("registrations", ascending=False).head(10)
    print(state_df.to_string(index=False))
    
    plt.figure(figsize=(10, 6), dpi=300)
    ax = sns.barplot(data=state_df, y='state', x='registrations', hue='state', palette="mako", legend=False)
    plt.title('Top 10 Indian States by EV Registration Volume', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Total Registrations', fontsize=12, fontweight='bold')
    plt.ylabel('State / UT', fontsize=12, fontweight='bold')
    
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(f' {int(width):,}',
                    xy=(width, p.get_y() + p.get_height() / 2),
                    xytext=(5, 0), textcoords="offset points",
                    ha='left', va='center', fontsize=9, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig('visuals/state_analysis.png')
    plt.close()
    print("Saved chart: visuals/state_analysis.png")
    
    # 4. Consumer Segmentation (Proxy Only)
    print("\n--- 4. Consumer Segmentation (Proxy Analysis) ---")
    print("Note: Vehicle category is used as a proxy for consumer use-case segment.")
    proxy_map = {
        '2-Wheelers': 'Personal Mobility & Micro-Commuting',
        '3-Wheelers': 'Commercial Passenger & Last-Mile Goods Transit',
        '4-Wheelers': 'Private Passenger & Fleet Mobility',
        'Bus': 'Public Transit & Corporate Fleet Shuttles',
        'Others': 'Specialized & Industrial Utility Vehicles'
    }
    cat_df['consumer_proxy_segment'] = cat_df['vehicle_category'].map(proxy_map).fillna('Other Mobility')
    print(cat_df[['vehicle_category', 'consumer_proxy_segment', 'registrations', 'share_pct']].to_string(index=False))
    
    # 5. Market Opportunity Framing Matrix
    print("\n--- 5. Market Opportunity Framing (State-Level Matrix) ---")
    # State volume vs 3-year CAGR or recent YoY growth rate
    recent_years = df[df['year'] >= 2021]
    state_pivot = recent_years.pivot_table(index='state', columns='year', values='registrations', aggfunc='sum').fillna(0)
    
    state_opp = pd.DataFrame()
    state_opp['total_volume'] = df.groupby('state')['registrations'].sum()
    
    if 2021 in state_pivot.columns and 2023 in state_pivot.columns:
        state_opp['growth_21_23_pct'] = ((state_pivot[2023] - state_pivot[2021]) / state_pivot[2021].replace(0, np.nan)) * 100
    else:
        state_opp['growth_21_23_pct'] = 0
        
    vol_median = state_opp['total_volume'].median()
    growth_median = state_opp['growth_21_23_pct'].median()
    
    def classify_opportunity(row):
        high_vol = row['total_volume'] >= vol_median
        high_growth = row['growth_21_23_pct'] >= growth_median
        if high_vol and high_growth:
            return 'High Volume / High Growth (Established Opportunity)'
        elif high_vol and not high_growth:
            return 'High Volume / Low Growth (Mature / Saturated Market)'
        elif not high_vol and high_growth:
            return 'Low Volume / High Growth (Emerging Opportunity)'
        else:
            return 'Low Volume / Low Growth (Niche / Low Priority)'
            
    state_opp['opportunity_quadrant'] = state_opp.apply(classify_opportunity, axis=1)
    print(state_opp.head(10).to_string())
    
    return yearly, cat_df, state_df, state_opp

if __name__ == '__main__':
    df_clean, audit_log = run_cleaning_pipeline()
    run_python_eda(df_clean)
