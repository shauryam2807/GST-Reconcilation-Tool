import pandas as pd
from rapidfuzz import fuzz
from loader import load_and_clean_data

def fuzzy_match(pr_unmatched, gstr_unmatched, similarity_threshold=80):
    fuzzy_results = []
    for index_pr, row_pr in pr_unmatched.iterrows():  #purche telly K invoice uthati ha
        best_match = None
        highest_score = 0
        
        for index_gstr, row_gstr in gstr_unmatched.iterrows():
            if row_pr['GSTIN'] == row_gstr['GSTIN']:
                score = fuzz.partial_token_set_ratio(str(row_pr['Invoice_No']), str(row_gstr['Invoice_No']))
                if score >= similarity_threshold and score > highest_score:
                    highest_score = score
                    best_match = row_gstr
                    
        if best_match is not None:
            fuzzy_results.append({
                'GSTIN': row_pr['GSTIN'],
                'PR_Invoice': row_pr['Invoice_No'],
                'GSTR_Invoice': best_match['Invoice_No'],
                'Similarity_Score': highest_score,
                'PR_Amount': row_pr['Tax_Amount'],
                'GSTR_Amount': best_match['Tax_Amount']
            })
    return pd.DataFrame(fuzzy_results)


if __name__ == "__main__":
    pr, gstr = load_and_clean_data()
    
    # Abhi ke liye hum poori pr aur gstr tables bhej rahe hain test karne ke liye
    print("Running Fuzzy Matcher (Layer 2)...")
    fuzzy_matches = fuzzy_match(pr, gstr)
    
    print("\nFuzzy Matches Found:")
    print(fuzzy_matches)