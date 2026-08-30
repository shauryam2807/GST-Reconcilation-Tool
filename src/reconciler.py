import pandas as pd
from loader import load_and_clean_data
from exact_matcher import exact_match
from fuzzy_matcher import fuzzy_match
from llm_matcher import llm_match


def run_reconciliation():
    pr_df, gstr_df = load_and_clean_data()
    exact_matches = exact_match(pr_df, gstr_df)
    matched_invoices = exact_matches['Invoice_No'].tolist()
    pr_unmatched = pr_df[~pr_df['Invoice_No'].isin(matched_invoices)]
    gstr_unmatched = gstr_df[~gstr_df['Invoice_No'].isin(matched_invoices)]
    fuzzy_matches = fuzzy_match(pr_unmatched, gstr_unmatched)
    print("\n" + "="*40)
    print(" 🧾 RECONCILIATION SUMMARY REPORT")
    print("="*40)
    print(f"Total Invoices in PR: {len(pr_df)}")
    print(f"✅ Exact Matches Found: {len(exact_matches)}")
    print(f"⚠️ Fuzzy Matches Found: {len(fuzzy_matches)}")
    total_matched = len(exact_matches) + len(fuzzy_matches)
    unmatched_count = len(pr_df) - total_matched

    fuzzy_pr_inv = fuzzy_matches['PR_Invoice'].tolist() if not fuzzy_matches.empty else []
    final_pr_unmatched = pr_unmatched[~pr_unmatched['Invoice_No'].isin(fuzzy_pr_inv)]
    
    fuzzy_gstr_inv = fuzzy_matches['GSTR_Invoice'].tolist() if not fuzzy_matches.empty else []
    final_gstr_unmatched = gstr_unmatched[~gstr_unmatched['Invoice_No'].isin(fuzzy_gstr_inv)]
    
    
    ai_feedback = llm_match(final_pr_unmatched, final_gstr_unmatched)
    
    print("\n" + "="*40)
    print(" 🧠 GEMINI AI FEEDBACK")
    print("="*40)
    print(ai_feedback)

    print(f"❌ Remaining Unmatched: {unmatched_count}")
    print("="*40)
if __name__ == "__main__":
    run_reconciliation()