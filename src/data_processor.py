"""
Module to process and transform financial data
"""
import pandas as pd
from typing import List, Any


class DataProcessor:
    """Process raw data from Google Sheets into clean DataFrames"""
    
    @staticmethod
    def list_to_dataframe(values: List[List[Any]]) -> pd.DataFrame:
        """
        Transform list of values to DataFrame with proper headers
        
        Args:
            values: List of rows, first row contains headers
            
        Returns:
            DataFrame with cleaned data
        """
        if not values or len(values) < 2:
            return pd.DataFrame()
        
        # First row as columns, rest as data
        df = pd.DataFrame(values[1:], columns=values[0])
        
        # Drop rows with all columns empty
        df.dropna(how='all', inplace=True)
        
        return df
    
    @staticmethod
    def process_expenses(values: List[List[Any]], year_filter: int = 2025) -> pd.DataFrame:
        """
        Process expenses data with proper type conversions
        
        Args:
            values: Raw data from Google Sheets
            year_filter: Year to filter the data (default: 2025)
            
        Returns:
            Processed DataFrame with proper types
        """
        df = DataProcessor.list_to_dataframe(values)
        
        if df.empty:
            return df
        
        # Convert date and time columns
        df['Data'] = pd.to_datetime(df['Data'], format='%d/%m/%Y')
        df['Hora'] = pd.to_datetime(df['Hora'], format='%H:%M:%S').dt.time
        
        # Convert monetary values (Brazilian format: R$ 1.234,56)
        df['Valor_unitario'] = df['Valor_unitario'].str.replace('R$ ', '').str.replace('.', '').str.replace(',', '.').astype(float)
        df['Quantidade'] = df['Quantidade'].str.replace('.', '').str.replace(',', '.').astype(float)
        df['Valor_total'] = df['Valor_total'].str.replace('R$ ', '').str.replace('.', '').str.replace(',', '.').astype(float)
        
        # Filter by year
        df = df[df['Data'].dt.year == year_filter]
        
        print(f"✓ Processed {len(df)} expense records for year {year_filter}")
        return df
    
    @staticmethod
    def process_earnings(values: List[List[Any]], year_filter: int = 2025) -> pd.DataFrame:
        """
        Process earnings data with proper type conversions
        
        Args:
            values: Raw data from Google Sheets
            year_filter: Year to filter the data (default: 2025)
            
        Returns:
            Processed DataFrame with proper types
        """
        df = DataProcessor.list_to_dataframe(values)
        
        if df.empty:
            return df
        
        # Convert date column
        df['Data'] = pd.to_datetime(df['Data'], format='%d/%m/%Y')
        df['Data_in'] = pd.to_datetime(df['Data_in'], format='%d/%m/%Y')
        df['Data_out'] = pd.to_datetime(df['Data_out'], format='%d/%m/%Y')
        
        # Convert monetary values if present (assuming similar format)
        for col in df.columns:
            if 'Valor' in col or 'valor' in col:
                df[col] = df[col].str.replace('R$ ', '').str.replace('.', '').str.replace(',', '.').astype(float)
        
        # Filter by year
        df = df[df['Data'].dt.year == year_filter]
        
        print(f"✓ Processed {len(df)} earning records for year {year_filter}")
        return df
