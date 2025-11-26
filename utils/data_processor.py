"""Data processor module for User Profile Dashboard."""

import pandas as pd
import numpy as np
from .data_loader import DataLoader


class DataProcessor:
    """Handles data processing, filtering, normalization, and aggregation."""
    
    def __init__(self):
        self.loader = DataLoader()
        
        # Value normalization mapping (English -> Vietnamese)
        self.normalization_map = {
            # Age
            'Youth (Under 39 years old)': 'Thanh niên (Dưới 39 tuổi)',
            'Middle-aged (40 to 65 years old)': 'Trung niên (40 đến 65 tuổi)',
            'Senior (over 65 years old)': 'Cao tuổi (Trên 65 tuổi)',
            
            # Gender
            'Male': 'Nam',
            'Female': 'Nữ',
            
            # Training Level
            'Beginner': 'Bắt đầu',
            'Medium': 'Trung bình',
            'Advanced': 'Nâng cao',
            
            # Health Goals
            'Respiratory': 'Hô hấp',
            'Spine': 'Cột sống',
            'Insomnia': 'Mất ngủ',
            'Cardiovascular': 'Tim mạch',
            'Diabetes': 'Tiểu đường',
            'Weight loss': 'Giảm cân',
            'Menopause': 'Hội chứng mãn kinh',
            'Others': 'Khác',
            
            # Contraindications
            'None': 'Không có',
            'High blood pressure': 'Cao huyết áp',
            'Cardiovascular': 'Tim mạch',
            'Spine injury': 'Tổn thương cột sống',
            'Pregnancy': 'Mang thai',
            'Others': 'Khác',
            
            # Health Needs
            'Improving health': 'Nâng cao sức khoẻ',
            'Weight management': 'Kiểm soát cân nặng',
            'Bone and joint prevention': 'Ngăn ngừa bệnh xương khớp',
            'Reduce anxiety': 'Giảm lo âu',
            'Neck and shoulder pain': 'Giảm đau vai gáy',
            'Improve memory': 'Cải thiện trí nhớ',
            'Aging': 'Lão hoá',
            'Detox': 'Thải độc tố',
            'Emotion control': 'Kiềm chế cảm xúc',
            'Men strength': 'Tăng cường bản lĩnh đàn ông',
            'Menstrual': 'Tiền kinh nguyệt',
            'Preventing bone and joint diseases': 'Ngăn ngừa bệnh xương khớp',
            'Improving memory': 'Cải thiện trí nhớ',
            'Reducing anxiety': 'Giảm lo âu',
            'Menopausal syndrome': 'Hội chứng mãn kinh',
            'Emotional regulation': 'Kiềm chế cảm xúc',
            'Relieving neck and shoulder pain': 'Giảm đau vai gáy',
            'Relieve neck and shoulder pain': 'Giảm đau vai gáy',
            'Detoxification': 'Thải độc tố',
            'Detoxicfication': 'Thải độc tố',
            "Pre-menstrual": "Tiền kinh nguyệt"
        }
    
    def normalize_value(self, value):
        """Normalize English value to Vietnamese equivalent.
        
        Args:
            value: Value to normalize
            
        Returns:
            str: Normalized value (Vietnamese) or original if no mapping
        """
        if pd.isna(value):
            return value
        
        value_str = str(value).strip()
        
        # Direct mapping
        if value_str in self.normalization_map:
            return self.normalization_map[value_str]
        
        # Check partial matches for common patterns
        value_lower = value_str.lower()
        
        # Age patterns
        if 'youth' in value_lower or 'under 39' in value_lower:
            return 'Thanh niên (Dưới 39 tuổi)'
        elif 'middle' in value_lower or '40 to 65' in value_lower:
            return 'Trung niên (40 đến 65 tuổi)'
        elif 'senior' in value_lower or 'over 65' in value_lower:
            return 'Cao tuổi (Trên 65 tuổi)'
        
        # Gender patterns
        if value_lower == 'male':
            return 'Nam'
        elif value_lower == 'female':
            return 'Nữ'
        
        # Training level patterns
        if value_lower == 'beginner':
            return 'Bắt đầu'
        elif value_lower == 'medium':
            return 'Trung bình'
        elif value_lower == 'advanced':
            return 'Nâng cao'
        
        # Health goals patterns
        if value_lower == 'respiratory':
            return 'Hô hấp'
        elif value_lower == 'spine':
            return 'Cột sống'
        elif value_lower == 'insomnia':
            return 'Mất ngủ'
        elif value_lower == 'cardiovascular':
            return 'Tim mạch'
        elif value_lower == 'others':
            return 'Khác'
        
        # Contraindications patterns
        if value_lower == 'none':
            return 'Không có'
        elif 'high blood pressure' in value_lower:
            return 'Cao huyết áp'
        elif 'spine injury' in value_lower or 'tổn thương cột sống' in value_lower:
            return 'Tổn thương cột sống'
        elif value_lower == 'pregnancy' or value_lower == 'mang thai':
            return 'Mang thai'
        
        # Check if it's already Vietnamese (contains Vietnamese characters or known Vietnamese values)
        vietnamese_indicators = ['Thanh niên', 'Trung niên', 'Cao tuổi', 'Nam', 'Nữ', 
                                'Bắt đầu', 'Trung bình', 'Nâng cao', 'Hô hấp', 'Cột sống',
                                'Mất ngủ', 'Tim mạch', 'Không có', 'Cao huyết áp']
        
        if any(indicator in value_str for indicator in vietnamese_indicators):
            return value_str
        
        # Return original if no mapping found
        return value_str
    
    def filter_by_language(self, df, language_filter):
        """Filter DataFrame by language.
        
        Args:
            df: DataFrame with '_language' column
            language_filter: 'vi', 'en', or 'both'
            
        Returns:
            pandas.DataFrame: Filtered DataFrame
        """
        if language_filter == 'both':
            return df.copy()
        elif language_filter == 'vi':
            return df[df['_language'] == 'vi'].copy()
        elif language_filter == 'en':
            return df[df['_language'] == 'en'].copy()
        else:
            return df.copy()
    
    def normalize_data(self, df):
        """Normalize English values to Vietnamese when 'both' is selected.
        
        Args:
            df: DataFrame to normalize
            
        Returns:
            pandas.DataFrame: Normalized DataFrame
        """
        df_normalized = df.copy()
        
        # Normalize age
        df_normalized['Độ tuổi'] = df_normalized['Độ tuổi'].apply(self.normalize_value)
        
        # Normalize gender
        df_normalized['Giới tính'] = df_normalized['Giới tính'].apply(self.normalize_value)
        
        # Normalize training level
        df_normalized['Trình độ tập'] = df_normalized['Trình độ tập'].apply(self.normalize_value)
        
        # For multi-value fields, normalize each value
        for field in ['Mong muốn chữa bệnh', 'Nhu cầu sức khỏe', 'Chống chỉ định']:
            df_normalized[field] = df_normalized[field].apply(
                lambda x: '\n'.join([self.normalize_value(v) for v in self.loader.split_multi_value(x)])
                if pd.notna(x) and str(x) != 'Chưa có' else x
            )
        
        return df_normalized
    
    def expand_multi_value_fields(self, df):
        """Expand multi-value fields into separate rows for analysis.
        
        Args:
            df: DataFrame with multi-value fields
            
        Returns:
            pandas.DataFrame: DataFrame with expanded rows
        """
        expanded_rows = []
        
        for idx, row in df.iterrows():
            base_row = row.copy()
            
            # Check if any multi-value field has multiple values
            has_multiple = False
            multi_values = {}
            
            for field in self.loader.multi_value_fields:
                values = self.loader.split_multi_value(row[field])
                if len(values) > 1:
                    has_multiple = True
                    multi_values[field] = values
                else:
                    multi_values[field] = values if values else [row[field]]
            
            if has_multiple:
                # Create rows for each combination (or just expand each field separately)
                # For simplicity, we'll create one row per value in each field
                max_len = max(len(v) for v in multi_values.values())
                
                for i in range(max_len):
                    new_row = base_row.copy()
                    for field in self.loader.multi_value_fields:
                        if i < len(multi_values[field]):
                            new_row[field] = multi_values[field][i]
                        else:
                            new_row[field] = multi_values[field][0] if multi_values[field] else 'Chưa có'
                    expanded_rows.append(new_row)
            else:
                # No expansion needed
                expanded_rows.append(base_row)
        
        if expanded_rows:
            return pd.DataFrame(expanded_rows)
        return df
    
    def get_unique_values(self, df, column):
        """Get unique values from a column, handling multi-value fields.
        
        Args:
            df: DataFrame
            column: Column name
            
        Returns:
            list: Unique values
        """
        if column in self.loader.multi_value_fields:
            # For multi-value fields, split and get all unique values
            all_values = []
            for value in df[column].dropna():
                values = self.loader.split_multi_value(value)
                all_values.extend(values)
            return sorted(list(set([v for v in all_values if v and v != 'Chưa có'])))
        else:
            return sorted([v for v in df[column].dropna().unique() if pd.notna(v) and str(v) != 'Chưa có'])
    
    def group_by_dimensions(self, df, age_value=None, gender_value=None):
        """Group data by age and gender dimensions.
        
        Args:
            df: DataFrame
            age_value: Specific age value to filter (None for all)
            gender_value: Specific gender value to filter (None for all)
            
        Returns:
            pandas.DataFrame: Filtered/grouped DataFrame
        """
        filtered = df.copy()
        
        if age_value and age_value != 'Tất cả':
            filtered = filtered[filtered['Độ tuổi'] == age_value]
        
        if gender_value and gender_value != 'Tất cả':
            filtered = filtered[filtered['Giới tính'] == gender_value]
        
        return filtered
    
    def calculate_statistics(self, df):
        """Calculate summary statistics for the dataset.
        
        Args:
            df: DataFrame
            
        Returns:
            dict: Statistics dictionary
        """
        stats = {
            'total_records': len(df),
            'records_with_survey': len(df[df['Ngày khảo sát'].notna()]),
            'records_by_language': {
                'vi': len(df[df['_language'] == 'vi']) if '_language' in df.columns else 0,
                'en': len(df[df['_language'] == 'en']) if '_language' in df.columns else 0,
            },
            'average_height': df['Chiều cao_num'].mean() if 'Chiều cao_num' in df.columns else None,
            'average_weight': df['Cân nặng_num'].mean() if 'Cân nặng_num' in df.columns else None,
            'unique_ages': self.get_unique_values(df, 'Độ tuổi'),
            'unique_genders': self.get_unique_values(df, 'Giới tính'),
            'unique_training_levels': self.get_unique_values(df, 'Trình độ tập'),
        }
        
        return stats
    
    def process_for_analysis(self, df, language_filter='both'):
        """Complete processing pipeline: filter, normalize, expand.
        
        Args:
            df: Raw processed DataFrame from DataLoader
            language_filter: 'vi', 'en', or 'both'
            
        Returns:
            pandas.DataFrame: Fully processed DataFrame ready for analysis
        """
        # Filter by language
        df_filtered = self.filter_by_language(df, language_filter)
        
        # Normalize if both languages
        if language_filter == 'both':
            df_filtered = self.normalize_data(df_filtered)
        
        return df_filtered
    
    def get_value_counts(self, df, column, expand_multi=False):
        """Get value counts for a column.
        
        Args:
            df: DataFrame
            column: Column name
            expand_multi: Whether to expand multi-value fields
            
        Returns:
            pandas.Series: Value counts
        """
        if column in self.loader.multi_value_fields and expand_multi:
            # Expand multi-value fields
            all_values = []
            for value in df[column].dropna():
                values = self.loader.split_multi_value(value)
                all_values.extend(values)
            return pd.Series(all_values).value_counts()
        else:
            return df[column].value_counts()

