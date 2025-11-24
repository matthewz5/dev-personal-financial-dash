"""
Streamlit Dashboard for Personal Financial Management
"""
import streamlit as st
import pandas as pd
import plotly.express as px # type: ignore
from src.data_fetcher import GoogleSheetsDataFetcher
from src.data_processor import DataProcessor


# Page configuration
st.set_page_config(
    page_title="Personal Financial Dashboard",
    page_icon="💰",
    layout="wide"
)

# Title
st.title("💰 Personal Financial Dashboard")
st.markdown("---")


@st.cache_data
def load_data():
    """Load and process data from Google Sheets"""
    fetcher = GoogleSheetsDataFetcher(credentials_file='credentials.json')
    fetcher.authenticate()
    
    # Fetch data
    data = fetcher.fetch_all()
    
    # Process data
    expenses_df = DataProcessor.process_expenses(data['expenses'], year_filter=2025)
    earnings_df = DataProcessor.process_earnings(data['earnings'], year_filter=2025)
    
    return expenses_df, earnings_df


# Load data
try:
    with st.spinner("Loading data from Google Sheets..."):
        expenses_df, earnings_df = load_data()
    
    # Add month column for filtering
    expenses_df['Month'] = expenses_df['Data'].dt.to_period('M').astype(str)
    earnings_df['Month'] = earnings_df['Data'].dt.to_period('M').astype(str)
    
    # Get unique months sorted
    all_months = sorted(set(expenses_df['Month'].unique()) | set(earnings_df['Month'].unique()))
    
    # Month filter in sidebar
    st.sidebar.header("🔍 Filters")
    selected_month = st.sidebar.selectbox(
        "Select Month",
        options=["All"] + all_months,
        index=0
    )
    
    # Filter data based on selected month
    if selected_month != "All":
        expenses_filtered = expenses_df[expenses_df['Month'] == selected_month].copy()
        earnings_filtered = earnings_df[earnings_df['Month'] == selected_month].copy()
    else:
        expenses_filtered = expenses_df.copy()
        earnings_filtered = earnings_df.copy()
    
    # Display current filter
    if selected_month != "All":
        st.info(f"📅 Showing data for: **{selected_month}**")
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_expenses = expenses_filtered['Valor_total'].sum()
        st.metric("Total Expenses", f"R$ {total_expenses:,.2f}")
    
    with col2:
        total_earnings = earnings_filtered['Valor'].sum()
        st.metric("Total Earnings", f"R$ {total_earnings:,.2f}")
    
    with col3:
        st.metric("Expense Records", len(expenses_filtered))
    
    with col4:
        st.metric("Earning Records", len(earnings_filtered))
    
    st.markdown("---")
    
    # Expense Charts
    st.subheader("📊 Expenses Analysis")
    
    # Additional filters in sidebar for chart interaction
    st.sidebar.markdown("---")
    st.sidebar.subheader("🎯 Expense Filters")
    
    tipo_options = ["All"] + sorted(expenses_filtered['Tipo_de_gasto'].unique().tolist())
    selected_tipo = st.sidebar.selectbox(
        "Filter by Tipo de Gasto",
        options=tipo_options,
        index=0
    )
    
    categoria_options = ["All"] + sorted(expenses_filtered['Categoria'].unique().tolist())
    selected_categoria = st.sidebar.selectbox(
        "Filter by Categoria",
        options=categoria_options,
        index=0
    )
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.markdown("### By Expense Type (Tipo de Gasto)")
        tipo_data = expenses_filtered.groupby('Tipo_de_gasto')['Valor_total'].sum().reset_index()
        fig_tipo = px.pie(
            tipo_data,
            values='Valor_total',
            names='Tipo_de_gasto',
            hole=0.4,
            title='',
        )
        fig_tipo.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_tipo, use_container_width=True, key="chart_tipo")
    
    with chart_col2:
        st.markdown("### By Category (Categoria)")
        categoria_data = expenses_filtered.groupby('Categoria')['Valor_total'].sum().reset_index()
        fig_categoria = px.pie(
            categoria_data,
            values='Valor_total',
            names='Categoria',
            hole=0.4,
            title='',
        )
        fig_categoria.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_categoria, use_container_width=True, key="chart_categoria")
    
    # Apply chart filters
    expenses_table = expenses_filtered.copy()
    filter_info = []
    
    if selected_tipo != "All":
        expenses_table = expenses_table[expenses_table['Tipo_de_gasto'] == selected_tipo]
        filter_info.append(f"**Tipo:** {selected_tipo}")
    
    if selected_categoria != "All":
        expenses_table = expenses_table[expenses_table['Categoria'] == selected_categoria]
        filter_info.append(f"**Categoria:** {selected_categoria}")
    
    if filter_info:
        st.info(f"🔍 Table filtered by: {' | '.join(filter_info)}")
    
    st.markdown("---")
    
    # Expenses Table
    st.subheader("📊 Expenses Data")
    st.dataframe(
        expenses_table.drop('Month', axis=1).sort_values('Data', ascending=False),
        width='stretch',
        height=400
    )
    
    # Download button for expenses
    st.download_button(
        label="Download Expenses CSV",
        data=expenses_table.drop('Month', axis=1).to_csv(index=False).encode('utf-8'),
        file_name=f'expenses_{selected_month}.csv',
        mime='text/csv',
    )
    
    st.markdown("---")
    
    # Earnings Table
    st.subheader("💵 Earnings Data")
    st.dataframe(
        earnings_filtered.drop('Month', axis=1).sort_values('Data', ascending=False),
        width='stretch',
        height=400
    )
    
    # Download button for earnings
    st.download_button(
        label="Download Earnings CSV",
        data=earnings_filtered.drop('Month', axis=1).to_csv(index=False).encode('utf-8'),
        file_name=f'earnings_{selected_month}.csv',
        mime='text/csv',
    )
    
except Exception as e:
    st.error(f"❌ Error loading data: {e}")
    st.info("Make sure you have:")
    st.markdown("""
    - Valid `credentials.json` file in the project root
    - Proper configuration in `.env.local` file
    - Shared your Google Sheet with the service account email
    """)
