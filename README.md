# Personal Financial Dashboard

A personal financial management dashboard project that fetches and analyzes financial data from Google Sheets.

## Features

- 📊 Fetch expenses and earnings data from Google Sheets
- 📈 Process and clean financial data
- 📉 Visualize spending patterns by category
- 💰 Track fixed, variable, installment, and investment expenses

## Prerequisites

- Python 3.12+
- Google Cloud Service Account with Sheets API access
- Google Sheets with financial data

## Setup

### 1. Clone and Navigate

```bash
cd dev-personal-financial-dash
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
```

### 3. Install Dependencies

```bash
pip install google-api-python-client google-auth python-dotenv pandas matplotlib seaborn
```

### 4. Configure Environment Variables

Edit `.env.local` with your Google Sheets configuration:

```bash
GOOGLE_API_KEY="your-api-key"
GOOGLE_SHEET_DATABASE_ID="your-sheet-id"
EXPENSES_RANGE_NAME="dados_saida!A1:L"
EARNINGS_RANGE_NAME="dados_entrada!A1:F"
```

### 5. Add Google Service Account Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a service account with Sheets API access
3. Download the credentials JSON file
4. Save it as `credentials.json` in the project root
5. Share your Google Sheet with the service account email

## Usage

Run the main script to fetch and display both databases:

```bash
python main.py
```

This will:
- Authenticate with Google Sheets API
- Fetch expenses and earnings data
- Process and clean the data
- Display summary statistics

## Project Structure

```
dev-personal-financial-dash/
├── src/
│   ├── __init__.py
│   ├── data_fetcher.py      # Google Sheets API integration
│   └── data_processor.py    # Data cleaning and transformation
├── main.py                   # Main script
├── credentials.json          # Google service account (not in git)
├── .env.local               # Environment variables (not in git)
├── .gitignore
└── README.md
```

## Data Format

### Expenses Sheet
Expected columns: Data, Hora, Valor_unitario, Quantidade, Valor_total, Tipo_de_gasto, etc.

### Earnings Sheet
Expected columns: Data, Valor, etc.

## Development

This project uses `.env.local` for local environment configuration. Never commit credentials or API keys to version control.
