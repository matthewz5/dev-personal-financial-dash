"""
Main script to fetch and display financial data from Google Sheets
"""
from src.data_fetcher import GoogleSheetsDataFetcher
from src.data_processor import DataProcessor


def main():
    """Main function to fetch and process both expenses and earnings data"""
    
    print("=" * 60)
    print("Personal Financial Dashboard - Data Initialization")
    print("=" * 60)
    
    # Initialize data fetcher
    fetcher = GoogleSheetsDataFetcher(credentials_file='credentials.json')
    
    try:
        # Authenticate
        fetcher.authenticate()
        
        # Fetch all data
        print("\n" + "-" * 60)
        print("FETCHING DATA FROM GOOGLE SHEETS")
        print("-" * 60)
        
        data = fetcher.fetch_all()
        
        # Process expenses
        print("\n" + "-" * 60)
        print("PROCESSING EXPENSES DATA")
        print("-" * 60)
        
        expenses_df = DataProcessor.process_expenses(data['expenses'], year_filter=2025)
        
        if not expenses_df.empty:
            print(f"\nExpenses DataFrame shape: {expenses_df.shape}")
            print(f"Columns: {list(expenses_df.columns)}")
            print(f"\nFirst 5 rows:")
            print(expenses_df.head())
            print(f"\nTotal expenses: R$ {expenses_df['Valor_total'].sum():,.2f}")
        
        # Process earnings
        print("\n" + "-" * 60)
        print("PROCESSING EARNINGS DATA")
        print("-" * 60)
        
        earnings_df = DataProcessor.process_earnings(data['earnings'], year_filter=2025)
        
        if not earnings_df.empty:
            print(f"\nEarnings DataFrame shape: {earnings_df.shape}")
            print(f"Columns: {list(earnings_df.columns)}")
            print(f"\nFirst 5 rows:")
            print(earnings_df.head())
        
        # Summary
        print("\n" + "=" * 60)
        print("DATA INITIALIZATION COMPLETE")
        print("=" * 60)
        print(f"✓ Expenses records: {len(expenses_df)}")
        print(f"✓ Earnings records: {len(earnings_df)}")
        
        return expenses_df, earnings_df
        
    except Exception as e:
        print(f"\n✗ Error during initialization: {e}")
        print("\nMake sure you have:")
        print("1. Valid credentials.json file in the project root")
        print("2. Proper configuration in .env.local file")
        return None, None


if __name__ == "__main__":
    expenses_df, earnings_df = main()
