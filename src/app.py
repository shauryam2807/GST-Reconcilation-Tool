import streamlit as st
import pandas as pd
from exact_matcher import exact_match
from fuzzy_matcher import fuzzy_match
from llm_matcher import llm_match

# 1. Page ki setting
st.set_page_config(page_title="GST Reconciler", layout="wide")
st.title("🧾 QuantifAI GST Reconciliation Engine")
st.markdown("Yeh ek AI-powered GST Reconciliation tool hai. Apna data upload karein aur Jadoo dekhein!")

# 2. Dono files upload karne ke liye 2 Columns banaye
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏢 Company Record")
    pr_file = st.file_uploader("Upload Purchase Register (CSV)", type="csv", key="pr")

with col2:
    st.subheader("🏛️ Government Record")
    gstr_file = st.file_uploader("Upload GSTR-2B (CSV)", type="csv", key="gstr")

# 3. Agar user ne dono file daal di, toh button dikhao
if pr_file and gstr_file:
    st.success("Dono files upload ho gayi hain!")
    
    if st.button("🚀 Start AI Reconciliation", use_container_width=True):
        
        # Loader (Spinner) dikhayenge jab engine chalega
        with st.spinner("Engine Start ho raha hai... Data clean kiya ja raha hai..."):
            pr_df = pd.read_csv(pr_file)
            gstr_df = pd.read_csv(gstr_file)
            
            # Cleaning
            pr_df['Invoice_No'] = pr_df['Invoice_No'].astype(str).str.strip()
            gstr_df['Invoice_No'] = gstr_df['Invoice_No'].astype(str).str.strip()
        
        with st.spinner("Layer 1: Exact Match chal raha hai... (Chowkidaar)"):
            exact_matches = exact_match(pr_df, gstr_df)
            matched_invoices = exact_matches['Invoice_No'].tolist()
            
            pr_unmatched = pr_df[~pr_df['Invoice_No'].isin(matched_invoices)]
            gstr_unmatched = gstr_df[~gstr_df['Invoice_No'].isin(matched_invoices)]
            
        with st.spinner("Layer 2: Fuzzy Match chal raha hai... (Detective)"):
            fuzzy_matches = fuzzy_match(pr_unmatched, gstr_unmatched)
            fuzzy_pr_inv = fuzzy_matches['PR_Invoice'].tolist() if not fuzzy_matches.empty else []
            final_pr_unmatched = pr_unmatched[~pr_unmatched['Invoice_No'].isin(fuzzy_pr_inv)]
            
            fuzzy_gstr_inv = fuzzy_matches['GSTR_Invoice'].tolist() if not fuzzy_matches.empty else []
            final_gstr_unmatched = gstr_unmatched[~gstr_unmatched['Invoice_No'].isin(fuzzy_gstr_inv)]
            
        with st.spinner("Layer 3: Gemini AI check kar raha hai... (Judge)"):
            ai_feedback = llm_match(final_pr_unmatched, final_gstr_unmatched)
            
        # Jab sab complete ho jaye
        st.success("Reconciliation 100% Complete! 🎉")
        
        # Dashboard par results dikhana
        st.subheader("✅ 1. Exact Matches (100% Perfect)")
        st.dataframe(exact_matches, use_container_width=True)
        
        st.subheader("⚠️ 2. Fuzzy Matches (Typos Fixed)")
        st.dataframe(fuzzy_matches, use_container_width=True)
        
        st.subheader("🧠 3. AI Feedback on Missing Invoices")
        st.info(ai_feedback)
