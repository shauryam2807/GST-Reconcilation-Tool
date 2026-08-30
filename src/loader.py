import pandas as pd
def load_and_clean_data():
 pr_df = pd.read_csv("data/purchase_register.csv")
 gstr_df = pd.read_csv("data/gstr_2b.csv")


 pr_df['Invoice_No'] = pr_df['Invoice_No'].str.strip()
 gstr_df['Invoice_No'] = gstr_df['Invoice_No'].str.strip()


 pr_df['Date'] = pd.to_datetime(pr_df['Date'])
 gstr_df['Date'] = pd.to_datetime(gstr_df['Date'])

 pr_df['Tax_Amount'] = pd.to_numeric(pr_df['Tax_Amount'], errors='coerce')
 gstr_df['Tax_Amount'] = pd.to_numeric(gstr_df['Tax_Amount'], errors='coerce')
 
 return pr_df, gstr_df

if __name__ == "__main__":
    pr, gstr = load_and_clean_data()
    print("Loader is working perfectly!")
    print(pr.head())
    print(gstr.head())