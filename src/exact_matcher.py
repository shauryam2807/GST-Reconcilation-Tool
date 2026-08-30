import pandas as pd
from loader import load_and_clean_data

def exact_match(pr_df, gstr_df):
    
    matched_df = pd.merge(
        pr_df, 
        gstr_df, 
        on=["GSTIN", "Invoice_No", "Tax_Amount"], 
        how="inner", 
        suffixes=("_PR", "_GSTR")
    )
    return matched_df

if __name__ == "__main__":
    print("Loading data...")
    pr, gstr = load_and_clean_data()
    
    print("\nRunning Exact Matcher (Layer 1)...")
    exact_matches = exact_match(pr, gstr)
    
    print(f"\nTotal Exact Matches Found: {len(exact_matches)}")
    print(exact_matches[['GSTIN', 'Invoice_No', 'Tax_Amount']])
