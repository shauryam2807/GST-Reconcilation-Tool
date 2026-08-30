# 🧾 QuantifAI — GST Reconciliation Engine

An AI-powered GST reconciliation tool that matches invoices between a company's **Purchase Register** and the government's **GSTR-2B** data using a 3-layer matching engine.

## How It Works

The engine runs **3 layers** of matching, from strictest to smartest:

| Layer | Name | What It Does |
|-------|------|-------------|
| 1 | **Exact Match** | Finds invoices that match perfectly on GSTIN, Invoice No, and Tax Amount |
| 2 | **Fuzzy Match** | Catches typos and formatting differences using string similarity (RapidFuzz) |
| 3 | **AI Match** | Uses Google Gemini AI to analyze remaining unmatched invoices and suggest possible matches |

## Tech Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas
- **Fuzzy Matching**: RapidFuzz
- **AI Layer**: Google Gemini 1.5 Flash

## Project Structure

```
startup/
├── data/
│   ├── purchase_register.csv   # Sample company purchase data
│   └── gstr_2b.csv             # Sample GSTR-2B government data
├── src/
│   ├── app.py                  # Streamlit web app (main entry point)
│   ├── loader.py               # Data loading and cleaning
│   ├── exact_matcher.py        # Layer 1: Exact matching
│   ├── fuzzy_matcher.py        # Layer 2: Fuzzy matching
│   ├── llm_matcher.py          # Layer 3: Gemini AI matching
│   └── reconciler.py           # CLI-based reconciliation runner
├── .env                        # API keys (not tracked by git)
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/<your-username>/startup.git
   cd startup
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add your API key**  
   Create a `.env` file in the root folder:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Run the Streamlit app**
   ```bash
   cd src
   streamlit run app.py
   ```

   Or run the CLI version:
   ```bash
   cd src
   python reconciler.py
   ```

## Sample Data

The `data/` folder includes sample CSV files to test the engine. Upload them through the Streamlit UI or run `reconciler.py` directly.
