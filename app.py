"""User Profile Dashboard - Main Streamlit Application."""

import streamlit as st
import pandas as pd
from utils.data_loader import DataLoader
from utils.data_processor import DataProcessor
from utils.charts import ChartGenerator
from utils.translations import get_text

# Page configuration
st.set_page_config(
    page_title="Bảng Điều Khiển Hồ Sơ Người Dùng",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    try:
        with open('styles/custom.css') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except:
        pass

load_css()

# Initialize session state
if 'data' not in st.session_state:
    st.session_state.data = None
if 'processed_data' not in st.session_state:
    st.session_state.processed_data = None
if 'language_filter' not in st.session_state:
    st.session_state.language_filter = 'both'
if 'selected_age' not in st.session_state:
    st.session_state.selected_age = 'Tất cả'
if 'selected_gender' not in st.session_state:
    st.session_state.selected_gender = 'Tất cả'

# Initialize components
loader = DataLoader()
processor = DataProcessor()
chart_gen = ChartGenerator()

# Sidebar
with st.sidebar:
    st.title(get_text('sidebar_title', 'vi'))
    
    # Data status
    st.subheader(get_text('data_status', 'vi'))
    if st.session_state.data is not None:
        st.success(get_text('data_loaded', 'vi'))
        st.info(f"📊 {len(st.session_state.data)} bản ghi")
    else:
        st.warning(get_text('data_not_loaded', 'vi'))
    
    st.divider()
    
    # Language filter
    st.subheader(get_text('language_filter_label', 'vi'))
    language_options = {
        'Cả Hai': 'both',
        'Tiếng Việt': 'vi',
        'Tiếng Anh': 'en'
    }
    
    selected_lang_display = st.selectbox(
        "Chọn ngôn ngữ:",
        options=list(language_options.keys()),
        index=list(language_options.values()).index(st.session_state.language_filter),
        key="lang_filter"
    )
    
    st.session_state.language_filter = language_options[selected_lang_display]
    
    st.divider()
    
    # Clear data button
    if st.session_state.data is not None:
        if st.button(get_text('clear_data', 'vi'), type="secondary"):
            st.session_state.data = None
            st.session_state.processed_data = None
            st.rerun()
    
    st.divider()
    
    # About section
    st.markdown(f"### {get_text('about_title', 'vi')}")
    st.markdown(get_text('about_text', 'vi'))

# Main content
st.title(f"👥 {get_text('page_title', 'vi')}")
st.markdown(f"*{get_text('page_subtitle', 'vi')}*")

# Data loading section
st.header(get_text('data_source_header', 'vi'))

default_file_path = '/home/vdsmart/dung/yoga_dashboard/Báo cáo monitor_2025.xlsx'

col1, col2 = st.columns([4, 1])

with col1:
    file_path = st.text_input(
        get_text('file_path_label', 'vi'),
        value=default_file_path,
        placeholder=get_text('file_path_placeholder', 'vi'),
        key="file_path_input"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button(get_text('load_data_button', 'vi'), type="primary"):
        if file_path:
            try:
                with st.spinner(get_text('loading_data', 'vi')):
                    # Load and process data
                    df = loader.load_and_process(file_path)
                    st.session_state.data = df
                    st.success(get_text('data_loaded_success', 'vi'))
                    st.rerun()
            except Exception as e:
                st.error(f"{get_text('data_load_error', 'vi')}: {str(e)}")
        else:
            st.error(get_text('file_not_found', 'vi'))

# Process data if loaded
if st.session_state.data is not None:
    # Check if we need to reprocess (language filter changed or no processed data)
    if (st.session_state.processed_data is None or 
        st.session_state.get('last_language_filter') != st.session_state.language_filter):
        with st.spinner(get_text('processing_data', 'vi')):
            # Process data with language filter
            df_processed = processor.process_for_analysis(
                st.session_state.data,
                language_filter=st.session_state.language_filter
            )
            st.session_state.processed_data = df_processed
            st.session_state.last_language_filter = st.session_state.language_filter
    else:
        df_processed = st.session_state.processed_data
    
    # Calculate statistics (always calculate when data is available)
    stats = processor.calculate_statistics(df_processed)
    
    # Statistics section
    st.divider()
    st.header(get_text('statistics_header', 'vi'))
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            get_text('total_records', 'vi'),
            f"{stats['total_records']:,}"
        )
    
    with col2:
        st.metric(
            get_text('records_with_survey', 'vi'),
            f"{stats['records_with_survey']:,}"
        )
    
    with col3:
        avg_height = stats['average_height']
        if avg_height and not pd.isna(avg_height):
            st.metric(
                get_text('average_height', 'vi'),
                f"{avg_height:.1f} cm"
            )
        else:
            st.metric(
                get_text('average_height', 'vi'),
                "N/A"
            )
    
    with col4:
        avg_weight = stats['average_weight']
        if avg_weight and not pd.isna(avg_weight):
            st.metric(
                get_text('average_weight', 'vi'),
                f"{avg_weight:.1f} kg"
            )
        else:
            st.metric(
                get_text('average_weight', 'vi'),
                "N/A"
            )
    
    # Language breakdown
    if st.session_state.language_filter == 'both':
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                "Tiếng Việt",
                f"{stats['records_by_language']['vi']:,}"
            )
        with col2:
            st.metric(
                "Tiếng Anh",
                f"{stats['records_by_language']['en']:,}"
            )
    
    st.divider()
    
    # Dimension filters
    st.subheader("🔍 Lọc Theo Chiều Kích")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age_options = ['Tất cả'] + stats['unique_ages']
        selected_age = st.selectbox(
            get_text('filter_by_age', 'vi'),
            options=age_options,
            index=0,
            key="age_filter"
        )
        st.session_state.selected_age = selected_age
    
    with col2:
        gender_options = ['Tất cả'] + stats['unique_genders']
        selected_gender = st.selectbox(
            get_text('filter_by_gender', 'vi'),
            options=gender_options,
            index=0,
            key="gender_filter"
        )
        st.session_state.selected_gender = selected_gender
    
    # Filter data by dimensions
    df_filtered = processor.group_by_dimensions(
        df_processed,
        age_value=selected_age if selected_age != 'Tất cả' else None,
        gender_value=selected_gender if selected_gender != 'Tất cả' else None
    )
    
    st.info(f"📊 {get_text('records_shown', 'vi').format(count=len(df_filtered))}")
    
    st.divider()
    
    # Charts section
    st.header("📊 Biểu Đồ Phân Tích")
    
    # Overview charts (all data)
    st.subheader("📈 Tổng Quan")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age_chart = chart_gen.create_age_distribution(df_filtered, 'vi')
        st.plotly_chart(age_chart, use_container_width=True, key="age_chart_main")
    
    with col2:
        gender_chart = chart_gen.create_gender_distribution(df_filtered, 'vi')
        st.plotly_chart(gender_chart, use_container_width=True, key="gender_chart_main")
    
    # Training level
    training_chart = chart_gen.create_training_level_distribution(df_filtered, 'vi')
    st.plotly_chart(training_chart, use_container_width=True, key="training_chart_main")
    
    # Height and Weight
    st.subheader("📏 Chiều Cao & Cân Nặng")
    
    col1, col2 = st.columns(2)
    
    with col1:
        height_chart = chart_gen.create_height_distribution(df_filtered, 'vi')
        st.plotly_chart(height_chart, use_container_width=True, key="height_chart_main")
    
    with col2:
        weight_chart = chart_gen.create_weight_distribution(df_filtered, 'vi')
        st.plotly_chart(weight_chart, use_container_width=True, key="weight_chart_main")
    
    # Height-Weight scatter
    scatter_chart = chart_gen.create_height_weight_scatter(df_filtered, 'vi')
    st.plotly_chart(scatter_chart, use_container_width=True, key="scatter_chart_main")
    
    # Health goals and needs
    st.subheader("🏥 Mong Muốn & Nhu Cầu Sức Khỏe")
    
    health_goals_chart = chart_gen.create_health_goals_distribution(df_filtered, processor, 'vi')
    st.plotly_chart(health_goals_chart, use_container_width=True, key="health_goals_chart_main")
    
    health_needs_chart = chart_gen.create_health_needs_distribution(df_filtered, processor, 'vi')
    st.plotly_chart(health_needs_chart, use_container_width=True, key="health_needs_chart_main")
    
    # Contraindications
    st.subheader("⚠️ Chống Chỉ Định")
    
    contra_chart = chart_gen.create_contraindications_distribution(df_filtered, processor, 'vi')
    st.plotly_chart(contra_chart, use_container_width=True, key="contra_chart_main")
    
    # Time series
    st.subheader("📅 Biểu Đồ Thời Gian")
    
    time_chart = chart_gen.create_survey_time_series(df_filtered, 'vi')
    st.plotly_chart(time_chart, use_container_width=True, key="time_chart_main")
    
    # Charts grouped by dimensions
    st.divider()
    st.subheader("📊 Biểu Đồ Theo Chiều Kích")
    
    # Get unique values for grouping
    unique_ages = stats['unique_ages']
    unique_genders = stats['unique_genders']
    
    # Create tabs for each age group
    if len(unique_ages) > 0:
        age_tabs = st.tabs(['Tất cả'] + unique_ages[:5])  # Limit to 5 age groups
        
        for tab_idx, age_tab in enumerate(age_tabs):
            with age_tab:
                if tab_idx == 0:
                    # All ages
                    age_filtered = df_filtered
                    tab_title = "Tất cả độ tuổi"
                else:
                    age_value = unique_ages[tab_idx - 1]
                    age_filtered = df_filtered[df_filtered['Độ tuổi'] == age_value]
                    tab_title = f"Độ tuổi: {age_value}"
                
                if len(age_filtered) > 0:
                    st.markdown(f"### {tab_title} ({len(age_filtered)} bản ghi)")
                    
                    # Gender distribution for this age group
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        gender_chart_age = chart_gen.create_gender_distribution(age_filtered, 'vi')
                        st.plotly_chart(gender_chart_age, use_container_width=True, key=f"gender_chart_age_{tab_idx}")
                    
                    with col2:
                        training_chart_age = chart_gen.create_training_level_distribution(age_filtered, 'vi')
                        st.plotly_chart(training_chart_age, use_container_width=True, key=f"training_chart_age_{tab_idx}")
                    
                    # Health goals for this age group
                    if len(age_filtered) > 0:
                        health_goals_age = chart_gen.create_health_goals_distribution(age_filtered, processor, 'vi')
                        st.plotly_chart(health_goals_age, use_container_width=True, key=f"health_goals_age_{tab_idx}")
                else:
                    st.info("Không có dữ liệu cho nhóm này")
    
    st.divider()
    
    # Export section
    st.header(get_text('export_header', 'vi'))
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button(get_text('export_csv', 'vi')):
            csv_data = df_filtered.to_csv(index=False)
            st.download_button(
                label=get_text('download_data', 'vi'),
                data=csv_data,
                file_name=f"user_profile_data_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    
    with col2:
        if st.button(get_text('export_excel', 'vi')):
            # Note: Excel export requires additional processing
            st.info("Tính năng xuất Excel sẽ được thêm sau")

else:
    # Empty state
    st.info("👆 Vui lòng nhập đường dẫn file Excel và nhấn 'Tải Dữ Liệu' để bắt đầu phân tích.")

