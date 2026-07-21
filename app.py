import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(
    page_title="Energy Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .title-section {
        color: #1f77b4;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title-section">⚡ Energy Monitoring Dashboard</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("📊 Dashboard Settings")
st.sidebar.markdown("---")

# File upload
uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or XLSX File",
    type=['csv', 'xlsx', 'xls'],
    help="Upload your energy data file (CSV or XLSX format)"
)

# Template info
st.sidebar.markdown("---")
st.sidebar.subheader("📅 Data Format Info")
st.sidebar.info("""
**Supported Columns:**
- SEU (Strategic Energy Unit)
- Base Line 2025 (TOE)
- Monthly data: Electric, Coal, Gas, Diesel (TOE)
- Months: Jan-Dec 2026

**Current Data:** Jan-Jun 2026
**Ready for:** Jul-Dec 2026
""")

# Default data structure
DEFAULT_DEPARTMENTS = ["Food 1", "Food 2", "Natpro", "Pharma 1", "Pharma 2", "Pharma 3"]
DEFAULT_MONTHS = ["January", "February", "March", "April", "May", "June"]
ENERGY_TYPES = ["Electric", "Coal", "Gas", "Diesel"]

def parse_uploaded_file(file):
    """Parse uploaded CSV or XLSX file"""
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        else:
            # Read without header to preserve structure
            df = pd.read_excel(file, header=None)
        return df
    except Exception as e:
        st.error(f"Error reading file: {str(e)}")
        return None

def clean_and_prepare_data(df):
    """Clean and prepare data for analysis - handles complex Excel structure"""
    try:
        # Find rows containing department names
        dept_rows = {}
        for idx, row in df.iterrows():
            for dept in DEFAULT_DEPARTMENTS:
                if dept in str(row.values):
                    dept_rows[dept] = idx
                    break
        
        if not dept_rows:
            st.warning("Could not find department data in file")
            return None
        
        st.write("**DEBUG: Found departments at rows:**", dept_rows)
        
        # Process each department
        prepared_data = []
        for dept, row_idx in dept_rows.items():
            row_values = list(df.iloc[row_idx].values)
            
            st.write(f"**DEBUG: {dept} raw values (first 30):**")
            st.write(row_values[:30])
            
            row_dict = {'Department': dept}
            
            # Find department name position
            dept_pos = -1
            for i, v in enumerate(row_values):
                if dept in str(v):
                    dept_pos = i
                    break
            
            st.write(f"**DEBUG: {dept} found at position {dept_pos}**")
            
            # Extract values after department name
            if dept_pos >= 0:
                values_after_dept = row_values[dept_pos + 1:]
                
                # Convert to numeric
                numeric_values = []
                for v in values_after_dept:
                    try:
                        if pd.isna(v) or v == '' or v is None:
                            numeric_values.append(np.nan)
                        elif isinstance(v, str):
                            clean_val = str(v).replace(',', '.') if ',' in str(v) else str(v)
                            numeric_values.append(float(clean_val))
                        else:
                            numeric_values.append(float(v))
                    except (ValueError, AttributeError):
                        numeric_values.append(np.nan)
                
                st.write(f"**DEBUG: {dept} numeric values: {numeric_values[:30]}**")
                
                # First value should be Baseline
                if len(numeric_values) > 0 and pd.notna(numeric_values[0]):
                    row_dict['Baseline'] = numeric_values[0]
                    energy_values = numeric_values[1:]
                    
                    st.write(f"**DEBUG: {dept} Baseline={row_dict['Baseline']}, energy values count={len(energy_values)}**")
                    
                    # Distribute values: Electric, Coal, Gas, Diesel for each month
                    month_idx = 0
                    val_idx = 0
                    
                    while month_idx < len(DEFAULT_MONTHS) and val_idx < len(energy_values):
                        month = DEFAULT_MONTHS[month_idx]
                        
                        for energy_type in ENERGY_TYPES:
                            col_name = f'{month}_{energy_type}'
                            if val_idx < len(energy_values):
                                v = energy_values[val_idx]
                                row_dict[col_name] = v if pd.notna(v) else 0
                                val_idx += 1
                            else:
                                row_dict[col_name] = 0
                        
                        month_idx += 1
            
            # Ensure all columns exist
            for month in DEFAULT_MONTHS:
                for energy_type in ENERGY_TYPES:
                    col_name = f'{month}_{energy_type}'
                    if col_name not in row_dict:
                        row_dict[col_name] = 0
            
            prepared_data.append(row_dict)
        
        result_df = pd.DataFrame(prepared_data)
        return result_df
    
    except Exception as e:
        st.error(f"Error processing data: {str(e)}")
        import traceback
        st.error(traceback.format_exc())
        return None

# Main content
if uploaded_file is not None:
    df = parse_uploaded_file(uploaded_file)
    
    if df is not None:
        st.success(f"✅ File uploaded successfully: {uploaded_file.name}")
        
        st.markdown("---")
        st.subheader("🔍 **DATA ANALYSIS - CHECK THIS FIRST**")
        
        # Show raw data preview for debugging
        with st.expander("📋 Raw Data Preview (Full)", expanded=True):
            st.write("**Entire file preview:**")
            st.dataframe(df, use_container_width=True)
        
        # Prepare data
        data = clean_and_prepare_data(df)
        
        if data is not None and not data.empty:
            st.markdown("---")
            
            # Show processed data
            with st.expander("✅ Processed Data Preview", expanded=True):
                st.dataframe(data, use_container_width=True)
            
            st.markdown("---")
            
            # Tabs for different views
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📊 Overview",
                "📈 Detailed Analysis",
                "🎯 Min/Max Analysis",
                "🥧 Energy Mix",
                "📥 Import Data"
            ])
            
            # ============ TAB 1: OVERVIEW ============
            with tab1:
                st.subheader("Dashboard Overview")
                
                col1, col2, col3, col4 = st.columns(4)
                
                # Calculate metrics
                total_baseline = data['Baseline'].sum()
                total_realized = data[[col for col in data.columns if 'Electric' in col or 'Coal' in col or 'Gas' in col or 'Diesel' in col]].sum().sum()
                num_departments = len(data)
                num_months = len(DEFAULT_MONTHS)
                
                with col1:
                    st.metric(
                        "Total Baseline (TOE)",
                        f"{total_baseline:.0f}",
                        delta=None
                    )
                
                with col2:
                    st.metric(
                        "Departments",
                        f"{num_departments}",
                        delta=None
                    )
                
                with col3:
                    st.metric(
                        "Months Recorded",
                        f"{num_months}",
                        delta=None
                    )
                
                with col4:
                    st.metric(
                        "Energy Types",
                        f"{len(ENERGY_TYPES)}",
                        delta=None
                    )
                
                st.markdown("---")
                
                # Baseline comparison
                st.subheader("📊 Baseline by Department")
                
                fig_baseline = px.bar(
                    data.sort_values('Baseline', ascending=False),
                    x='Department',
                    y='Baseline',
                    title='Base Line 2025 (TOE) by Department',
                    labels={'Baseline': 'TOE', 'Department': 'Department'},
                    color='Baseline',
                    color_continuous_scale='Blues'
                )
                fig_baseline.update_layout(height=400)
                st.plotly_chart(fig_baseline, use_container_width=True)
            
            # ============ TAB 2: DETAILED ANALYSIS ============
            with tab2:
                st.subheader("Detailed Energy Analysis")
                
                # Department selector
                selected_dept = st.selectbox(
                    "Select Department",
                    data['Department'].values
                )
                
                dept_data = data[data['Department'] == selected_dept].iloc[0]
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.metric("Baseline (TOE)", f"{dept_data['Baseline']:.2f}")
                
                with col2:
                    # Calculate total realized
                    realized_cols = [col for col in dept_data.index if any(e in col for e in ENERGY_TYPES)]
                    total_realized_dept = dept_data[realized_cols].sum()
                    st.metric("Total Realized (TOE)", f"{total_realized_dept:.2f}")
                
                st.markdown("---")
                
                # Monthly energy consumption for selected department
                st.subheader(f"Monthly Energy Consumption - {selected_dept}")
                
                monthly_data = []
                for month in DEFAULT_MONTHS:
                    month_dict = {'Month': month}
                    for energy_type in ENERGY_TYPES:
                        col_name = f'{month}_{energy_type}'
                        if col_name in dept_data.index:
                            val = dept_data[col_name]
                            month_dict[energy_type] = val if pd.notna(val) and val != 0 else 0
                        else:
                            month_dict[energy_type] = 0
                    monthly_data.append(month_dict)
                
                monthly_df = pd.DataFrame(monthly_data)
                
                fig_monthly = px.bar(
                    monthly_df,
                    x='Month',
                    y=ENERGY_TYPES,
                    title=f'Energy Mix by Month - {selected_dept}',
                    barmode='stack',
                    color_discrete_map={
                        'Electric': '#1f77b4',
                        'Coal': '#2ca02c',
                        'Gas': '#ff7f0e',
                        'Diesel': '#d62728'
                    }
                )
                fig_monthly.update_layout(height=400)
                st.plotly_chart(fig_monthly, use_container_width=True)
                
                # Data table
                st.dataframe(monthly_df, use_container_width=True)
            
            # ============ TAB 3: MIN/MAX ANALYSIS ============
            with tab3:
                st.subheader("🎯 Minimum & Maximum Analysis")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### ⬆️ MAXIMUM VALUES")
                    
                    max_baseline_dept = data.loc[data['Baseline'].idxmax(), 'Department']
                    max_baseline_val = data['Baseline'].max()
                    st.metric(
                        "Highest Baseline",
                        f"{max_baseline_val:.2f} TOE",
                        f"({max_baseline_dept})"
                    )
                    
                    # Find highest energy type
                    energy_cols = [col for col in data.columns if any(e in col for e in ENERGY_TYPES)]
                    if energy_cols:
                        max_energy_col = data[energy_cols].max().idxmax()
                        max_energy_val = data[energy_cols].max().max()
                        st.metric(
                            f"Highest {max_energy_col.split('_')[1]}",
                            f"{max_energy_val:.2f} TOE",
                            help="Across all departments and months"
                        )
                
                with col2:
                    st.markdown("### ⬇️ MINIMUM VALUES")
                    
                    min_baseline_dept = data.loc[data['Baseline'].idxmin(), 'Department']
                    min_baseline_val = data['Baseline'].min()
                    st.metric(
                        "Lowest Baseline",
                        f"{min_baseline_val:.2f} TOE",
                        f"({min_baseline_dept})"
                    )
                    
                    # Find lowest non-zero energy type
                    energy_cols = [col for col in data.columns if any(e in col for e in ENERGY_TYPES)]
                    if energy_cols:
                        min_energy_col = data[energy_cols].min().idxmin()
                        min_energy_val = data[energy_cols].min().min()
                        st.metric(
                            f"Lowest {min_energy_col.split('_')[1]}",
                            f"{min_energy_val:.2f} TOE",
                            help="Across all departments and months"
                        )
                
                st.markdown("---")
                
                # Department ranking
                st.subheader("Department Rankings")
                
                ranked_data = data[['Department', 'Baseline']].sort_values('Baseline', ascending=False)
                ranked_data['Rank'] = range(1, len(ranked_data) + 1)
                ranked_data['Baseline'] = ranked_data['Baseline'].round(2)
                
                fig_ranking = px.bar(
                    ranked_data,
                    x='Department',
                    y='Baseline',
                    title='Energy Consumption Ranking (Baseline 2025)',
                    labels={'Baseline': 'TOE (Ton of Oil Equivalent)'},
                    color='Rank',
                    color_continuous_scale='Reds_r'
                )
                fig_ranking.update_layout(height=400)
                st.plotly_chart(fig_ranking, use_container_width=True)
                
                st.dataframe(ranked_data[['Rank', 'Department', 'Baseline']], use_container_width=True)
            
            # ============ TAB 4: ENERGY MIX ============
            with tab4:
                st.subheader("🥧 Energy Mix Analysis")
                
                # Aggregate energy types across all departments and months
                energy_totals = {}
                for energy_type in ENERGY_TYPES:
                    cols = [col for col in data.columns if energy_type in col]
                    total = data[cols].sum().sum()
                    energy_totals[energy_type] = total
                
                # Remove zero values
                energy_totals = {k: v for k, v in energy_totals.items() if v > 0}
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.markdown("### Overall Energy Mix")
                    
                    if energy_totals:
                        fig_pie = px.pie(
                            values=list(energy_totals.values()),
                            names=list(energy_totals.keys()),
                            title='Energy Type Distribution (All Departments, Jan-Jun 2026)',
                            color_discrete_map={
                                'Electric': '#1f77b4',
                                'Coal': '#2ca02c',
                                'Gas': '#ff7f0e',
                                'Diesel': '#d62728'
                            }
                        )
                        st.plotly_chart(fig_pie, use_container_width=True)
                    else:
                        st.warning("No energy data to display")
                
                with col2:
                    st.markdown("### Energy Type Summary")
                    
                    if energy_totals:
                        summary_data = []
                        for energy_type, total in sorted(energy_totals.items(), key=lambda x: x[1], reverse=True):
                            percentage = (total / sum(energy_totals.values())) * 100
                            summary_data.append({
                                'Energy Type': energy_type,
                                'Total (TOE)': f"{total:.2f}",
                                'Percentage': f"{percentage:.1f}%"
                            })
                        
                        summary_df = pd.DataFrame(summary_data)
                        st.dataframe(summary_df, use_container_width=True)
                
                st.markdown("---")
                
                # Energy mix per department
                st.subheader("Energy Mix by Department")
                
                dept_energy_mix = []
                for dept in data['Department'].values:
                    dept_row = data[data['Department'] == dept].iloc[0]
                    dept_dict = {'Department': dept}
                    for energy_type in ENERGY_TYPES:
                        cols = [col for col in dept_row.index if energy_type in col]
                        dept_dict[energy_type] = dept_row[cols].sum()
                    dept_energy_mix.append(dept_dict)
                
                dept_energy_df = pd.DataFrame(dept_energy_mix)
                
                fig_dept_mix = px.bar(
                    dept_energy_df,
                    x='Department',
                    y=ENERGY_TYPES,
                    title='Energy Mix by Department (Total Jan-Jun 2026)',
                    barmode='stack',
                    color_discrete_map={
                        'Electric': '#1f77b4',
                        'Coal': '#2ca02c',
                        'Gas': '#ff7f0e',
                        'Diesel': '#d62728'
                    }
                )
                fig_dept_mix.update_layout(height=400)
                st.plotly_chart(fig_dept_mix, use_container_width=True)
            
            # ============ TAB 5: IMPORT DATA ============
            with tab5:
                st.subheader("📥 Current Data Summary")
                
                st.info("""
                **Current Status:**
                - ✅ Months Available: January - June 2026
                - 📅 Ready for: July - December 2026
                - 📊 Departments: 6 (Food 1, Food 2, Natpro, Pharma 1, Pharma 2, Pharma 3)
                - ⚡ Energy Types: 4 (Electric, Coal, Gas, Diesel)
                """)
                
                st.markdown("---")
                st.subheader("📋 How to Add Data for Jul-Dec 2026")
                
                st.markdown("""
                1. **Download Template** or use existing file format
                2. **Add new columns** for months:
                   - July 2026 Electric/Coal/Gas/Diesel
                   - August 2026 Electric/Coal/Gas/Diesel
                   - ... (until December 2026)
                3. **Upload updated file** using the upload button
                4. **Dashboard will automatically update** with new data
                
                **File Format Requirements:**
                - CSV or XLSX format
                - Include department names in first column
                - Base Line 2025 value required
                - Monthly values: Electric, Coal, Gas, Diesel (TOE)
                """)
                
                st.markdown("---")
                
                st.subheader("📊 Current Data Preview")
                st.dataframe(data, use_container_width=True)
                
                # Download current data
                csv = data.to_csv(index=False)
                st.download_button(
                    label="📥 Download Current Data as CSV",
                    data=csv,
                    file_name="energy_data_current.csv",
                    mime="text/csv"
                )
else:
    # Welcome message
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        # Welcome to Energy Dashboard! ⚡
        
        This dashboard helps you monitor and analyze energy consumption across your facilities.
        
        ## Features:
        - 📊 **Upload & Analyze** energy data from CSV/XLSX files
        - 📈 **Track Performance** against baseline targets
        - 🎯 **Min/Max Analysis** to identify peak consumption
        - 🥧 **Energy Mix Visualization** showing electric, coal, gas, and diesel usage
        - 📅 **Future-Ready** for data updates (July-December 2026)
        
        ## Getting Started:
        1. **Upload your energy data file** using the sidebar
        2. **Choose a tab** to view different analyses
        3. **Update data** as new months become available
        
        ---
        
        **Supported File Formats:** CSV, XLSX, XLS
        
        **Current Data:** January - June 2026
        """)
    
    with col2:
        st.info("""
        ### Quick Stats
        
        **Departments:** 6
        
        **Energy Types:** 4
        
        **Current Period:** 
        Jan - Jun 2026
        
        **Status:** 
        Ready for uploads
        """)
