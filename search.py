import streamlit as st
import pandas as pd
import database

def show():
    st.subheader("🔍 Search Pipelines")
    
    # Filter controls
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        search_query = st.text_input("Search by name, ID, business unit, or owner...", placeholder="e.g., customer_sales_etl_001")
    with col2:
        # The IS_ACTIVE column is now in the header, so it's always available.
        status_filter = st.selectbox("All Statuses", ["All", "Y", "N"])
    with col3:
        layer_filter = st.selectbox("All Layers", ["All", "L0", "L1", "L2"])
    with col4:
        all_pipelines = database.get_all_pipelines()
        all_units = sorted(list(set(p.get('BUSINESS_UNIT') for p in all_pipelines if p.get('BUSINESS_UNIT'))))
        unit_filter = st.selectbox("All Units", ["All"] + all_units)

    # Filter data based on selections
    df = pd.DataFrame(all_pipelines)

    # Check for columns before filtering to prevent KeyError
    if 'IS_ACTIVE' not in df.columns:
        df['IS_ACTIVE'] = None
    if 'ETL_LAYER' not in df.columns:
        df['ETL_LAYER'] = None
    if 'BUSINESS_UNIT' not in df.columns:
        df['BUSINESS_UNIT'] = None

    if search_query:
        df = df[df.apply(lambda row: search_query.lower() in str(row).lower(), axis=1)]
    if status_filter != "All":
        df = df[df['IS_ACTIVE'] == status_filter]
    if layer_filter != "All":
        df = df[df['ETL_LAYER'] == layer_filter]
    if unit_filter != "All":
        df = df[df['BUSINESS_UNIT'] == unit_filter]

    st.write(f"Pipeline Results ({len(df)} of {len(all_pipelines)} pipelines)")

    # FIX: Safely check for the existence of columns before accessing them
    if 'LOAD_TYPE' not in df.columns:
        df['LOAD_TYPE'] = None
    if 'PB_LOAD_TYPE' not in df.columns:
        df['PB_LOAD_TYPE'] = None
    if 'UPDATED_TS' not in df.columns:
        df['UPDATED_TS'] = None
    if 'PRODUCT_OWNER' not in df.columns:
        df['PRODUCT_OWNER'] = None
    if 'DATA_FLOW_GROUP_ID' not in df.columns:
        df['DATA_FLOW_GROUP_ID'] = None

    df['LOAD_TYPE_MERGED'] = df.apply(lambda row: row['LOAD_TYPE'] if pd.notna(row['LOAD_TYPE']) else row['PB_LOAD_TYPE'] if pd.notna(row['PB_LOAD_TYPE']) else None, axis=1)

    # Display results
    df['Status'] = df['IS_ACTIVE'].apply(lambda s: "🟢 Active" if s == 'Y' else "🔴 Inactive" if s == 'N' else "🟡 Draft")
    df['Layer'] = df['ETL_LAYER']
    df['Last Updated'] = df['UPDATED_TS']
    df['Owner'] = df['PRODUCT_OWNER']
    df['Pipeline'] = df['DATA_FLOW_GROUP_ID']
    df['Ingestion Mode'] = df['LOAD_TYPE_MERGED']

    df_display = df[['Pipeline', 'Status', 'Layer', 'BUSINESS_UNIT', 'Ingestion Mode', 'Last Updated', 'Owner']].copy()
    df_display.rename(columns={'BUSINESS_UNIT': 'Business Unit', 'PRODUCT_OWNER': 'Owner'}, inplace=True)
    
    if not df_display.empty:
        st.dataframe(df_display, use_container_width=True)
    else:
        st.info("No pipelines match the current filters.")
