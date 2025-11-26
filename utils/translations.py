"""Translation module for User Profile Dashboard - Vietnamese only."""

TRANSLATIONS = {
    'vi': {
        # Main headers
        'page_title': 'Bảng Điều Khiển Hồ Sơ Người Dùng',
        'page_subtitle': 'Phân tích dữ liệu hồ sơ người dùng và hiểu rõ đặc điểm người dùng',
        
        # Data source section
        'data_source_header': '📁 Nguồn Dữ Liệu',
        'file_path_label': 'Đường dẫn file Excel:',
        'file_path_placeholder': '/home/vdsmart/dung/yoga_dashboard/Báo cáo monitor_2025.xlsx',
        'load_data_button': '🔄 Tải Dữ Liệu',
        'data_loaded_success': '✅ Dữ liệu đã được tải thành công!',
        'data_load_error': '❌ Lỗi khi tải dữ liệu',
        'file_not_found': '❌ Không tìm thấy file',
        
        # Language filter
        'language_filter_label': 'Lọc theo Ngôn Ngữ',
        'language_vietnamese': 'Tiếng Việt',
        'language_english': 'Tiếng Anh',
        'language_both': 'Cả Hai',
        
        # Statistics section
        'statistics_header': '📊 Thống Kê Tổng Quan',
        'total_records': 'Tổng Số Bản Ghi',
        'records_with_survey': 'Bản Ghi Có Khảo Sát',
        'records_without_survey': 'Bản Ghi Không Có Khảo Sát',
        'average_height': 'Chiều Cao Trung Bình',
        'average_weight': 'Cân Nặng Trung Bình',
        'records_by_language': 'Bản Ghi Theo Ngôn Ngữ',
        
        # Dimension labels
        'age_dimension': 'Độ Tuổi',
        'gender_dimension': 'Giới Tính',
        'all_dimensions': 'Tất Cả',
        
        # Chart titles
        'age_distribution': 'Phân Bố Độ Tuổi',
        'gender_distribution': 'Phân Bố Giới Tính',
        'training_level_distribution': 'Phân Bố Trình Độ Tập',
        'height_distribution': 'Phân Bố Chiều Cao',
        'weight_distribution': 'Phân Bố Cân Nặng',
        'height_weight_scatter': 'Biểu Đồ Phân Tán Chiều Cao - Cân Nặng',
        'health_goals_distribution': 'Phân Bố Mong Muốn Chữa Bệnh',
        'health_needs_distribution': 'Phân Bố Nhu Cầu Sức Khỏe',
        'contraindications_distribution': 'Phân Bố Chống Chỉ Định',
        'time_series_survey': 'Biểu Đồ Thời Gian Khảo Sát',
        
        # Chart labels
        'count': 'Số Lượng',
        'percentage': 'Phần Trăm',
        'height_cm': 'Chiều Cao (cm)',
        'weight_kg': 'Cân Nặng (kg)',
        'survey_date': 'Ngày Khảo Sát',
        'no_data': 'Chưa có',
        
        # Age categories
        'age_youth': 'Thanh niên (Dưới 39 tuổi)',
        'age_middle': 'Trung niên (40 đến 65 tuổi)',
        'age_senior': 'Cao tuổi (Trên 65 tuổi)',
        'age_unknown': 'Chưa có',
        
        # Gender
        'gender_male': 'Nam',
        'gender_female': 'Nữ',
        'gender_unknown': 'Chưa có',
        
        # Training levels
        'level_beginner': 'Bắt đầu',
        'level_medium': 'Trung bình',
        'level_advanced': 'Nâng cao',
        'level_unknown': 'Chưa có',
        
        # Health goals
        'goal_respiratory': 'Hô hấp',
        'goal_spine': 'Cột sống',
        'goal_insomnia': 'Mất ngủ',
        'goal_cardiovascular': 'Tim mạch',
        'goal_diabetes': 'Tiểu đường',
        'goal_weight_loss': 'Giảm cân',
        'goal_menopause': 'Hội chứng mãn kinh',
        'goal_other': 'Khác',
        
        # Health needs
        'need_improve_health': 'Nâng cao sức khoẻ',
        'need_weight_control': 'Kiểm soát cân nặng',
        'need_bone_joint': 'Ngăn ngừa bệnh xương khớp',
        'need_anxiety': 'Giảm lo âu',
        'need_neck_pain': 'Giảm đau vai gáy',
        'need_memory': 'Cải thiện trí nhớ',
        'need_aging': 'Lão hoá',
        'need_detox': 'Thải độc tố',
        'need_emotion': 'Kiềm chế cảm xúc',
        'need_men_strength': 'Tăng cường bản lĩnh đàn ông',
        'need_menstrual': 'Tiền kinh nguyệt',
        
        # Contraindications
        'contra_none': 'Không có',
        'contra_high_blood_pressure': 'Cao huyết áp',
        'contra_cardiovascular': 'Tim mạch',
        'contra_spine_injury': 'Tổn thương cột sống',
        'contra_pregnancy': 'Mang thai',
        'contra_other': 'Khác',
        
        # Insights
        'insights_header': '💡 Phân Tích & Nhận Định',
        'insights_age_distribution': 'Phân bố độ tuổi cho thấy',
        'insights_gender_distribution': 'Phân bố giới tính cho thấy',
        'insights_training_level': 'Trình độ tập luyện',
        'insights_health_goals': 'Mong muốn chữa bệnh phổ biến nhất',
        'insights_health_needs': 'Nhu cầu sức khỏe phổ biến nhất',
        'insights_contraindications': 'Chống chỉ định phổ biến',
        
        # Filter labels
        'filter_by_age': 'Lọc Theo Độ Tuổi',
        'filter_by_gender': 'Lọc Theo Giới Tính',
        'select_all': 'Tất Cả',
        
        # Messages
        'no_data_available': 'Không có dữ liệu',
        'loading_data': 'Đang tải dữ liệu...',
        'processing_data': 'Đang xử lý dữ liệu...',
        'data_filtered': 'Dữ liệu đã được lọc',
        'records_shown': 'Hiển thị {count} bản ghi',
        
        # Export
        'export_header': '📥 Xuất Dữ Liệu',
        'export_csv': 'Xuất CSV',
        'export_excel': 'Xuất Excel',
        'download_data': 'Tải Xuống',
        
        # Sidebar
        'sidebar_title': '🎛️ Điều Khiển',
        'data_status': 'Trạng Thái Dữ Liệu',
        'data_loaded': '✅ Dữ liệu đã tải',
        'data_not_loaded': '⚠️ Chưa có dữ liệu',
        'clear_data': '🗑️ Xóa Dữ Liệu',
        'about_title': '📖 Giới Thiệu',
        'about_text': 'Bảng điều khiển này cung cấp phân tích toàn diện về hồ sơ người dùng yoga app.',
    }
}

def get_text(key, language='vi', default=None):
    """Get translated text for given key.
    
    Args:
        key: Translation key
        language: Language code (default: 'vi')
        default: Default value if key not found
        
    Returns:
        Translated text or default value
    """
    if language not in TRANSLATIONS:
        language = 'vi'
    
    return TRANSLATIONS.get(language, {}).get(key, default or key)

