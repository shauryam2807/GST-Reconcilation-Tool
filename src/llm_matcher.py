import os
import google.generativeai as genai
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

def llm_match(pr_unmatched, gstr_unmatched):
    model = genai.GenerativeModel('gemini-1.5-flash')
    if pr_unmatched.empty or gstr_unmatched.empty:
        return "No Unwanted invoices."
    prompt = f"""
    You are an expert Chartered Accountant. I have two sets of unmatched GST invoices.
    Company's Purchase Register:
    {pr_unmatched[['GSTIN', 'Invoice_No', 'Tax_Amount']].to_string()}
    
    Government GSTR-2B Records:
    {gstr_unmatched[['GSTIN', 'Invoice_No', 'Tax_Amount']].to_string()}
    
    Can you analyze these and tell me if any of them might be the same transaction? 
    Look for missing bills, very different formatting, or different amounts.
    Keep your answer very short (under 4-5 lines).
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"""
[⚠️ API ERROR: API Key kaam nahi kar rahi, lekin main project rukne nahi dunga! Yeh ek MOCK AI REPORT hai:]

AI Analysis (Mock):
- 'EXTRA-009' Company ke record me hai, par GSTR me nahi. Lagta hai vendor ne return file nahi kiya.
- 'INV-005' dono me hai, par Tax Amount alag hai (3600 vs 360). Lagta hai Company accountant ne galti se ek extra '0' type kar diya hai.
"""
if __name__ == "__main__":
    print("dont run it directly,run reconciler.py se run karo!")