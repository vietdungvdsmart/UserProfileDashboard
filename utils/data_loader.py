"""Data loader module for User Profile Dashboard."""

import pandas as pd
import numpy as np
from datetime import datetime
import re


class DataLoader:
    """Handles loading and initial processing of Excel data."""
    
    def __init__(self):
        self.focus_columns = [
            'Ngày khảo sát',
            'Độ tuổi',
            'Giới tính',
            'Chiều cao',
            'Cân nặng',
            'Trình độ tập',
            'Mong muốn chữa bệnh',
            'Nhu cầu sức khỏe',
            'Chống chỉ định'
        ]
        
        # Multi-value fields that need splitting
        self.multi_value_fields = [
            'Mong muốn chữa bệnh',
            'Nhu cầu sức khỏe',
            'Chống chỉ định'
        ]
    
    def load_excel(self, file_path):
        """Load Excel file and return raw DataFrame.
        
        Args:
            file_path: Path to Excel file
            
        Returns:
            pandas.DataFrame: Raw data from Excel
        """
        try:
            df = pd.read_excel(file_path, sheet_name='SheetJS')
            return df
        except Exception as e:
            raise Exception(f"Lỗi khi đọc file Excel: {str(e)}")
    
    def parse_personal_info(self, info_text):
        """Parse 'Thông tin cá nhân' column to extract structured data.
        
        Args:
            info_text: String containing personal information
            
        Returns:
            dict: Parsed personal information
        """
        if pd.isna(info_text) or not isinstance(info_text, str):
            return {
                'name': '--',
                'username': '--',
                'email': '--',
                'phone': '--',
                'dob': '--',
                'gender': '--',
                'zalo': '--',
                'facebook': '--'
            }
        
        result = {
            'name': '--',
            'username': '--',
            'email': '--',
            'phone': '--',
            'dob': '--',
            'gender': '--',
            'zalo': '--',
            'facebook': '--'
        }
        
        lines = info_text.split('\n')
        for line in lines:
            line = line.strip()
            if 'Họ tên:' in line:
                result['name'] = line.replace('Họ tên:', '').strip()
            elif 'Username:' in line:
                result['username'] = line.replace('Username:', '').strip()
            elif 'Email:' in line:
                result['email'] = line.replace('Email:', '').strip()
            elif 'Số điện thoại:' in line:
                result['phone'] = line.replace('Số điện thoại:', '').strip()
            elif 'Ngày sinh:' in line:
                result['dob'] = line.replace('Ngày sinh:', '').strip()
            elif 'Giới tính:' in line:
                result['gender'] = line.replace('Giới tính:', '').strip()
            elif 'Zalo:' in line:
                result['zalo'] = line.replace('Zalo:', '').strip()
            elif 'Facebook:' in line:
                result['facebook'] = line.replace('Facebook:', '').strip()
        
        return result
    
    def detect_language(self, gender_value):
        """Detect language based on gender value.
        
        Args:
            gender_value: Value from 'Giới tính' column
            
        Returns:
            str: 'vi' for Vietnamese, 'en' for English
        """
        if pd.isna(gender_value):
            return 'vi'  # Default to Vietnamese
        
        gender_str = str(gender_value).strip()
        
        # Vietnamese indicators
        if gender_str in ['Nam', 'Nữ']:
            return 'vi'
        
        # English indicators
        if gender_str in ['Male', 'Female']:
            return 'en'
        
        # Default to Vietnamese if unknown
        return 'vi'
    
    def split_multi_value(self, value):
        """Split multi-value field by newline.
        
        Args:
            value: Field value (may contain newlines)
            
        Returns:
            list: List of individual values
        """
        if pd.isna(value):
            return []
        
        value_str = str(value).strip()
        if not value_str or value_str == 'Chưa có':
            return []
        
        # Split by newline
        values = [v.strip() for v in value_str.split('\n') if v.strip()]
        return values
    
    def process_data(self, df):
        """Process raw DataFrame: filter, detect language, handle multi-values.
        
        Args:
            df: Raw DataFrame from Excel
            
        Returns:
            pandas.DataFrame: Processed DataFrame
        """
        # Filter out records with missing 'Ngày khảo sát'
        df_filtered = df[df['Ngày khảo sát'].notna()].copy()
        
        # Select only focus columns
        df_processed = df_filtered[self.focus_columns].copy()
        
        # Detect language for each record
        df_processed['_language'] = df_processed['Giới tính'].apply(self.detect_language)
        
        # Parse personal info if needed (for future use)
        if 'Thông tin cá nhân' in df.columns:
            df_processed['_personal_info'] = df_filtered['Thông tin cá nhân'].apply(self.parse_personal_info)
        
        # Convert height and weight to numeric where possible
        df_processed['Chiều cao_num'] = pd.to_numeric(
            df_processed['Chiều cao'].replace('Chưa có', np.nan),
            errors='coerce'
        )
        df_processed['Cân nặng_num'] = pd.to_numeric(
            df_processed['Cân nặng'].replace('Chưa có', np.nan),
            errors='coerce'
        )
        
        # Parse survey date
        df_processed['_survey_date_parsed'] = df_processed['Ngày khảo sát'].apply(self.parse_survey_date)
        
        return df_processed
    
    def parse_survey_date(self, date_str):
        """Parse survey date string to datetime.
        
        Args:
            date_str: Date string in format "HH:MM, DD/MM/YYYY"
            
        Returns:
            datetime or None: Parsed datetime
        """
        if pd.isna(date_str):
            return None
        
        try:
            # Format: "08:54, 17/10/2025"
            date_str = str(date_str).strip()
            if ',' in date_str:
                time_part, date_part = date_str.split(',', 1)
                date_part = date_part.strip()
                # Parse DD/MM/YYYY
                return datetime.strptime(date_part, '%d/%m/%Y')
            else:
                # Try direct parsing
                return datetime.strptime(date_str, '%d/%m/%Y')
        except:
            return None
    
    def load_and_process(self, file_path):
        """Load Excel file and process it.
        
        Args:
            file_path: Path to Excel file
            
        Returns:
            pandas.DataFrame: Processed DataFrame
        """
        df_raw = self.load_excel(file_path)
        df_processed = self.process_data(df_raw)
        return df_processed

