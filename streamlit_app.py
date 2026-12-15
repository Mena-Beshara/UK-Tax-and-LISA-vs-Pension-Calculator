"""
Streamlit App Entry Point
Usage: streamlit run streamlit_app.py
"""
import sys
from pathlib import Path

# Add project root to Python path for proper imports
project_root = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_root))

import streamlit as st  
import numpy as np  
import pandas as pd  

# Now import the modular components with correct path
from uk_tax_savings.tax_calculator import calculate_tax_and_ni, pension_relief_rate
from uk_tax_savings.config import (
    LISA_ANNUAL_CAP, LISA_GROWTH_DEFAULT, PENSION_GROWTH_DEFAULT,
)
from uk_tax_savings.modeling.predict import run_savings_projection  
from uk_tax_savings.plots import (  
    display_tax_analysis,   
    display_savings_projection_charts,   
    display_data_table  
)  

# --- Page Configuration ---  
st.set_page_config(  
    page_title="UK Tax & Savings Calculator",  
    layout="wide",  
    initial_sidebar_state="expanded"  
)  

# --- Title & Intro ---  
st.title("💷 UK Tax, LISA & Pension Calculator")  
st.markdown("""  
This application calculates your **Effective Tax Percentage** and projects the growth of a **LISA vs. Pension** based on your contributions and tax relief benefits.  
""")  

# --- Sidebar Inputs ---  
st.sidebar.header("User Inputs")  

try:  
    income_pre_tax = st.sidebar.number_input(  
        "Total Yearly Income (£)",   
        min_value=0,   
        value=35000,   
        step=1000,  
        help="Enter your total gross income before tax."  
    )  
      
    age = st.sidebar.number_input(  
        "Current Age",   
        min_value=18,   
        max_value=49,   
        value=25,  
        step=1,  
        help="Make your first LISA payment before 40. From 40 to 49 this assumes an existing account."
    )  
      
    weekly_payments = st.sidebar.number_input(  
        "Weekly Contribution (£)",   
        min_value=0.0,   
        value=50.0,   
        step=10.0  
    )  
      
    st.sidebar.subheader("Growth rates")
    lisa_growth_input = st.sidebar.number_input(
        "LISA growth (yearly %)",
        help="Default 7%, for a stocks-and-shares LISA. The model takes "
             "its 1% yearly fee separately.",
        min_value=0.0,
        value=round(LISA_GROWTH_DEFAULT * 100, 2),
        step=0.5
    )
    pension_growth_input = st.sidebar.number_input(
        "Pension growth (yearly %)",
        help="Default 4%. The model charges no fee on the pension.",
        min_value=0.0,
        value=round(PENSION_GROWTH_DEFAULT * 100, 2),
        step=0.5
    )
    growth_rate = lisa_growth_input / 100
    pension_growth_rate = pension_growth_input / 100

except Exception as e:  
    st.error(f"Error in input values: {e}")  
    st.stop()  

# --- Core Logic Execution ---  

# 1. Run Tax Calculation  
tax_data = calculate_tax_and_ni(income_pre_tax)  
tax_data['income_pre_tax'] = income_pre_tax  

# 2. Run Savings Projection  
comparison_df = run_savings_projection(  
    age=age + 1,
    weekly_payments=weekly_payments,  
    growth_rate=growth_rate,
    relief_rate=pension_relief_rate(income_pre_tax),
    pension_growth_rate=pension_growth_rate,
)
if growth_rate != pension_growth_rate:
    st.caption(f"The LISA grows at {growth_rate:.1%} a year and the pension at "
               f"{pension_growth_rate:.1%}, so part of the gap comes from the growth "
               "rates. Set them equal to compare the two products alone.")
st.caption("The model charges 1% a year on the LISA only, starting after the first deposit. "
           "It applies one pension relief rate to the whole payment and assumes all relief is reinvested. "
           "This can overstate the pension if payments cross tax bands or exceed relief limits.")
if weekly_payments * 52 > LISA_ANNUAL_CAP:
    st.info("A LISA takes at most £4,000 a year (£76.92 a week), so the LISA "
            "line counts only the first £4,000 a year; the pension line counts "
            "all of it.")

# --- DISPLAY RESULTS ---  

tab1, tab2, tab3 = st.tabs(["💰 Tax Analysis", "📈 Savings Projection", "📊 Data Table"])  

with tab1:  
    display_tax_analysis(tax_data, income_pre_tax)  

with tab2:  
    lisa_years_contrib = 51 - (age + 1)  
    additional_years_growth = 10  
      
    display_savings_projection_charts(  
        comparison_df,   
        age=age + 1,   
        lisa_years_contrib=lisa_years_contrib,   
        additional_years_growth=additional_years_growth  
    )  

with tab3:  
    display_data_table(comparison_df)  

# Footer  
st.markdown("---")  
st.caption("Note: Tax calculations are estimates based on standard 2025/26 UK rates (England/NI) and do not include specific factors like student loans, council tax, or specific tax codes. All savings projections assume contributions are made from post-tax income, and don't include tax on pension withdrawals, which could favour the LISA.")