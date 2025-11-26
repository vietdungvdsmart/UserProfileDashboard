"""Chart generation module for User Profile Dashboard."""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from .translations import get_text


class ChartGenerator:
    """Generates interactive charts for the user profile dashboard."""
    
    def __init__(self):
        self.color_scheme = {
            'primary': '#6ED3D0',      # Brighter teal
            'secondary': '#A8D5BA',    # Light green
            'accent': '#B8E6E3',       # Very light teal
            'success': '#7FD9A8',      # Bright green
            'warning': '#FFC107',      # Bright yellow
            'error': '#FF6B6B',        # Soft red
            'text': '#000000'          # Black text
        }
        
        # Color palette for categorical data - brighter and lighter
        self.colors = [
            '#6ED3D0',  # Bright teal
            '#A8D5BA',  # Light green
            '#B8E6E3',  # Very light teal
            '#7FD9A8',  # Bright green
            '#FFC107',  # Bright yellow
            '#FFB74D',  # Light orange
            '#81C784',  # Medium green
            '#64B5F6',  # Light blue
            '#BA68C8',  # Light purple
            '#4DB6AC'   # Teal green
        ]
    
    def create_age_distribution(self, df, language='vi'):
        """Create age distribution bar chart.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        age_counts = df['Độ tuổi'].value_counts()
        age_counts = age_counts[age_counts.index != 'Chưa có']
        
        if len(age_counts) == 0:
            return self._create_empty_chart(get_text('age_distribution', language))
        
        fig = go.Figure(data=[
            go.Bar(
                x=age_counts.index,
                y=age_counts.values,
                marker_color=self.color_scheme['primary'],
                marker_line_color='white',
                marker_line_width=1.5,
                text=age_counts.values,
                textposition='outside',
                textfont=dict(color='#000000', size=12),
                hovertemplate='<b>%{x}</b><br>Số lượng: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('age_distribution', language),
            xaxis_title=get_text('age_dimension', language),
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(
                gridcolor='#E9ECEF',
                gridwidth=1,
                tickfont=dict(color='#000000'),
                title=dict(font=dict(color='#000000'))
            ),
            yaxis=dict(
                gridcolor='#E9ECEF',
                gridwidth=1,
                tickfont=dict(color='#000000'),
                title=dict(font=dict(color='#000000'))
            )
        )
        
        return fig
    
    def create_gender_distribution(self, df, language='vi'):
        """Create gender distribution pie chart.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        gender_counts = df['Giới tính'].value_counts()
        gender_counts = gender_counts[gender_counts.index != 'Chưa có']
        
        if len(gender_counts) == 0:
            return self._create_empty_chart(get_text('gender_distribution', language))
        
        fig = go.Figure(data=[
            go.Pie(
                labels=gender_counts.index,
                values=gender_counts.values,
                hole=0.4,
                marker_colors=self.colors[:len(gender_counts)],
                textinfo='label+percent+value',
                hovertemplate='<b>%{label}</b><br>Số lượng: %{value}<br>Tỷ lệ: %{percent}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('gender_distribution', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            showlegend=True,
            legend=dict(
                font=dict(color='#000000'),
                bgcolor='#FFFFFF'
            ),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_training_level_distribution(self, df, language='vi'):
        """Create training level distribution chart.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        level_counts = df['Trình độ tập'].value_counts()
        level_counts = level_counts[level_counts.index != 'Chưa có']
        
        if len(level_counts) == 0:
            return self._create_empty_chart(get_text('training_level_distribution', language))
        
        fig = go.Figure(data=[
            go.Bar(
                x=level_counts.index,
                y=level_counts.values,
                marker_color=self.color_scheme['accent'],
                marker_line_color='white',
                marker_line_width=1.5,
                text=level_counts.values,
                textposition='outside',
                textfont=dict(color='#000000', size=12),
                hovertemplate='<b>%{x}</b><br>Số lượng: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('training_level_distribution', language),
            xaxis_title='Trình độ tập',
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_height_distribution(self, df, language='vi'):
        """Create height distribution histogram.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        height_data = df['Chiều cao_num'].dropna()
        
        if len(height_data) == 0:
            return self._create_empty_chart(get_text('height_distribution', language))
        
        fig = go.Figure(data=[
            go.Histogram(
                x=height_data,
                nbinsx=20,
                marker_color=self.color_scheme['primary'],
                marker_line_color='white',
                marker_line_width=1,
                hovertemplate='<b>Chiều cao: %{x} cm</b><br>Số lượng: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('height_distribution', language),
            xaxis_title=get_text('height_cm', language),
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_weight_distribution(self, df, language='vi'):
        """Create weight distribution histogram.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        weight_data = df['Cân nặng_num'].dropna()
        
        if len(weight_data) == 0:
            return self._create_empty_chart(get_text('weight_distribution', language))
        
        fig = go.Figure(data=[
            go.Histogram(
                x=weight_data,
                nbinsx=20,
                marker_color=self.color_scheme['secondary'],
                marker_line_color='white',
                marker_line_width=1,
                hovertemplate='<b>Cân nặng: %{x} kg</b><br>Số lượng: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('weight_distribution', language),
            xaxis_title=get_text('weight_kg', language),
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_height_weight_scatter(self, df, language='vi'):
        """Create height-weight scatter plot.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        scatter_data = df[['Chiều cao_num', 'Cân nặng_num', 'Giới tính']].dropna()
        
        if len(scatter_data) == 0:
            return self._create_empty_chart(get_text('height_weight_scatter', language))
        
        fig = px.scatter(
            scatter_data,
            x='Chiều cao_num',
            y='Cân nặng_num',
            color='Giới tính',
            color_discrete_map={
                'Nam': self.color_scheme['primary'],
                'Nữ': self.color_scheme['secondary'],
                'Male': self.color_scheme['primary'],
                'Female': self.color_scheme['secondary']
            },
            labels={
                'Chiều cao_num': get_text('height_cm', language),
                'Cân nặng_num': get_text('weight_kg', language),
                'Giới tính': get_text('gender_dimension', language)
            },
            title=get_text('height_weight_scatter', language),
            hover_data=['Giới tính']
        )
        
        fig.update_layout(
            height=500,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_health_goals_distribution(self, df, processor, language='vi'):
        """Create health goals distribution chart (handles multi-value).
        
        Args:
            df: DataFrame
            processor: DataProcessor instance
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        value_counts = processor.get_value_counts(df, 'Mong muốn chữa bệnh', expand_multi=True)
        value_counts = value_counts[value_counts.index != 'Chưa có']
        
        if len(value_counts) == 0:
            return self._create_empty_chart(get_text('health_goals_distribution', language))
        
        fig = go.Figure(data=[
            go.Bar(
                x=value_counts.values,
                y=value_counts.index,
                orientation='h',
                marker_color=self.color_scheme['accent'],
                marker_line_color='white',
                marker_line_width=1,
                text=value_counts.values,
                textposition='outside',
                textfont=dict(color='#000000', size=11),
                hovertemplate='<b>%{y}</b><br>Số lượng: %{x}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('health_goals_distribution', language),
            xaxis_title=get_text('count', language),
            yaxis_title='Mong muốn chữa bệnh',
            height=max(400, len(value_counts) * 30),
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_health_needs_distribution(self, df, processor, language='vi'):
        """Create health needs distribution chart (handles multi-value).
        
        Args:
            df: DataFrame
            processor: DataProcessor instance
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        value_counts = processor.get_value_counts(df, 'Nhu cầu sức khỏe', expand_multi=True)
        value_counts = value_counts[value_counts.index != 'Chưa có']
        
        if len(value_counts) == 0:
            return self._create_empty_chart(get_text('health_needs_distribution', language))
        
        fig = go.Figure(data=[
            go.Bar(
                x=value_counts.values,
                y=value_counts.index,
                orientation='h',
                marker_color=self.color_scheme['success'],
                text=value_counts.values,
                textposition='outside',
                hovertemplate='<b>%{y}</b><br>Số lượng: %{x}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('health_needs_distribution', language),
            xaxis_title=get_text('count', language),
            yaxis_title='Nhu cầu sức khỏe',
            height=max(400, len(value_counts) * 30),
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_contraindications_distribution(self, df, processor, language='vi'):
        """Create contraindications distribution chart (handles multi-value).
        
        Args:
            df: DataFrame
            processor: DataProcessor instance
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        value_counts = processor.get_value_counts(df, 'Chống chỉ định', expand_multi=True)
        value_counts = value_counts[value_counts.index != 'Chưa có']
        
        if len(value_counts) == 0:
            return self._create_empty_chart(get_text('contraindications_distribution', language))
        
        fig = go.Figure(data=[
            go.Bar(
                x=value_counts.index,
                y=value_counts.values,
                marker_color=self.color_scheme['warning'],
                marker_line_color='white',
                marker_line_width=1.5,
                text=value_counts.values,
                textposition='outside',
                textfont=dict(color='#000000', size=12),
                hovertemplate='<b>%{x}</b><br>Số lượng: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('contraindications_distribution', language),
            xaxis_title='Chống chỉ định',
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000'))),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def create_survey_time_series(self, df, language='vi'):
        """Create time series chart for survey dates.
        
        Args:
            df: DataFrame
            language: Language code
            
        Returns:
            plotly.graph_objects.Figure: Chart figure
        """
        if '_survey_date_parsed' not in df.columns:
            return self._create_empty_chart(get_text('time_series_survey', language))
        
        # Group by date
        df_dates = df[df['_survey_date_parsed'].notna()].copy()
        
        if len(df_dates) == 0:
            return self._create_empty_chart(get_text('time_series_survey', language))
        
        df_dates['_date_only'] = df_dates['_survey_date_parsed'].dt.date
        daily_counts = df_dates['_date_only'].value_counts().sort_index()
        
        fig = go.Figure(data=[
            go.Scatter(
                x=daily_counts.index,
                y=daily_counts.values,
                mode='lines+markers',
                marker_color=self.color_scheme['primary'],
                marker_size=8,
                marker_line_color='white',
                marker_line_width=2,
                line=dict(width=3, color=self.color_scheme['primary']),
                fill='tonexty',
                fillcolor=f"rgba(110, 211, 208, 0.2)",
                hovertemplate='<b>Ngày: %{x}</b><br>Số lượng khảo sát: %{y}<extra></extra>'
            )
        ])
        
        fig.update_layout(
            title=get_text('time_series_survey', language),
            xaxis_title=get_text('survey_date', language),
            yaxis_title=get_text('count', language),
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(size=12, color='#000000'),
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(
                type='date',
                tickfont=dict(color='#000000'),
                title=dict(font=dict(color='#000000'))
            ),
            yaxis=dict(tickfont=dict(color='#000000'), title=dict(font=dict(color='#000000')))
        )
        
        return fig
    
    def _create_empty_chart(self, title):
        """Create an empty chart with a message.
        
        Args:
            title: Chart title
            
        Returns:
            plotly.graph_objects.Figure: Empty chart figure
        """
        fig = go.Figure()
        fig.add_annotation(
            text="Không có dữ liệu",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=16, color='#000000')
        )
        fig.update_layout(
            title=title,
            height=400,
            plot_bgcolor='#FFFFFF',
            paper_bgcolor='#FFFFFF',
            font=dict(color='#000000'),
            xaxis=dict(showgrid=False, showticklabels=False),
            yaxis=dict(showgrid=False, showticklabels=False)
        )
        return fig

