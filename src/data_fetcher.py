"""
Module to fetch data from Google Sheets
"""
from dotenv import load_dotenv
import os
from googleapiclient.discovery import build
from google.oauth2 import service_account
from typing import List, Dict, Any

# Load .env.local file
load_dotenv('.env.local')


class GoogleSheetsDataFetcher:
    """Fetch data from Google Sheets using service account credentials"""
    
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']
    
    def __init__(self, credentials_file: str = 'credentials.json'):
        """
        Initialize the data fetcher
        
        Args:
            credentials_file: Path to the Google service account credentials JSON file
        """
        self.credentials_file = credentials_file
        self.sheet_id = os.getenv('GOOGLE_SHEET_DATABASE_ID')
        self.expenses_range = os.getenv('EXPENSES_RANGE_NAME')
        self.earnings_range = os.getenv('EARNINGS_RANGE_NAME')
        self.service = None
        
    def authenticate(self):
        """Authenticate using service account credentials"""
        try:
            creds = service_account.Credentials.from_service_account_file(
                self.credentials_file, 
                scopes=self.SCOPES
            )
            self.service = build('sheets', 'v4', credentials=creds)
            print("✓ Authentication successful")
        except Exception as e:
            print(f"✗ Authentication failed: {e}")
            raise
    
    def fetch_data(self, range_name: str) -> List[List[Any]]:
        """
        Fetch data from a specific range in the Google Sheet
        
        Args:
            range_name: The range to fetch (e.g., 'dados_saida!A1:L')
            
        Returns:
            List of rows with values
        """
        if not self.service:
            self.authenticate()
        
        try:
            sheet = self.service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=self.sheet_id, 
                range=range_name
            ).execute()
            values = result.get('values', [])
            
            if not values:
                print(f'No data found in range: {range_name}')
                return []
            
            print(f'✓ Successfully fetched {len(values)} rows from {range_name}')
            return values
            
        except Exception as e:
            print(f"✗ Error fetching data from {range_name}: {e}")
            raise
    
    def fetch_expenses(self) -> List[List[Any]]:
        """Fetch expenses data"""
        print(f"\nFetching expenses from: {self.expenses_range}")
        return self.fetch_data(self.expenses_range)
    
    def fetch_earnings(self) -> List[List[Any]]:
        """Fetch earnings data"""
        print(f"\nFetching earnings from: {self.earnings_range}")
        return self.fetch_data(self.earnings_range)
    
    def fetch_all(self) -> Dict[str, List[List[Any]]]:
        """
        Fetch both expenses and earnings data
        
        Returns:
            Dictionary with 'expenses' and 'earnings' keys
        """
        return {
            'expenses': self.fetch_expenses(),
            'earnings': self.fetch_earnings()
        }
