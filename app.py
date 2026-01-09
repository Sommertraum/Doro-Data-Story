import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from io import BytesIO
import requests
import os

# Page configuration
st.set_page_config(
    page_title="你好，老己 (Hello, Old Self)",
    layout="wide"
)

# Custom CSS injection
st.markdown("""
    <style>
    /* Primary font */
    * {
        font-family: "Microsoft YaHei", 微软雅黑, sans-serif;
    }
    
    /* Doro text class with pink accents and soft shadow */
    .doro-text {
        color: #FFB6C1;
        line-height: 1.8;
        text-shadow: 2px 2px 4px rgba(255, 182, 193, 0.3);
    }
    
    /* Background styling */
    .stApp {
        background-color: #F5F5F5;
    }
    
    /* Center all images */
    .stImage {
        display: flex;
        justify-content: center;
    }
    
    /* Custom text colors */
    h1, h2, h3, p {
        color: #333333;
    }
    
    /* Pink divider */
    .pink-divider {
        border: none;
        height: 2px;
        background: linear-gradient(to right, transparent, #FFB6C1, transparent);
        margin: 2rem 0;
    }
    
    /* Caption styling */
    .caption-text {
        text-align: center;
        font-style: italic;
        color: #666666;
        font-size: 0.9rem;
        margin-top: -10px;
        margin-bottom: 2rem;
    }
    
    /* Professional Metric Card Styling */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 600;
        color: #333333;
    }
    
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(255, 240, 245, 0.5) 0%, rgba(255, 192, 203, 0.1) 100%);
        border: 1px solid #FFC0CB;
        border-radius: 12px;
        padding: 1.5rem 1rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
        min-height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    
    [data-testid="stMetric"]:hover {
        box-shadow: 0 4px 12px rgba(255, 182, 193, 0.3);
        transform: translateY(-2px);
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 0.95rem;
        color: #666666;
        font-weight: 500;
    }
    
    /* Divine Doro Image with glow */
    .divine-doro {
        border-radius: 20px;
        box-shadow: 0 0 30px rgba(255, 182, 193, 0.6),
                    0 0 60px rgba(255, 182, 193, 0.4),
                    0 0 90px rgba(255, 182, 193, 0.2);
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from {
            box-shadow: 0 0 20px rgba(255, 182, 193, 0.4),
                        0 0 40px rgba(255, 182, 193, 0.3),
                        0 0 60px rgba(255, 182, 193, 0.2);
        }
        to {
            box-shadow: 0 0 30px rgba(255, 182, 193, 0.6),
                        0 0 60px rgba(255, 182, 193, 0.5),
                        0 0 90px rgba(255, 182, 193, 0.3);
        }
    }
    
    /* Final narrative box - Enhanced */
    .final-narrative {
        background: #FFF0F5;
        border-radius: 20px;
        padding: 3rem 2rem;
        text-align: center;
        font-size: 1.4rem;
        line-height: 2.2;
        margin: 3rem 0;
        border: 2px solid rgba(255, 192, 203, 0.4);
        color: #4F4F4F;
        box-shadow: 0 4px 16px rgba(255, 182, 193, 0.15);
    }
    
    .final-narrative strong {
        font-size: 1.6rem;
        color: #4F4F4F;
    }
    
    /* Final section container padding */
    .final-section {
        padding-top: 60px;
    }
    
    /* High-impact quote styling */
    .impact-quote {
        font-weight: 700;
        color: #4F4F4F;
        font-size: 1.1rem;
        text-align: center;
        margin: 1.5rem 0;
        padding: 1rem;
        background: linear-gradient(90deg, transparent, rgba(255, 182, 193, 0.1), transparent);
        border-left: 4px solid #FFB6C1;
        border-right: 4px solid #FFB6C1;
    }
    </style>
""", unsafe_allow_html=True)

# Header Image - centered at the top
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("Doro_dog.jpg", width=400)
    st.markdown('<p class="caption-text"><em>初次见面，这就是我们。</em></p>', unsafe_allow_html=True)

# Main Title
st.markdown("# 我们终将成为那只粉色小狗")

# Introduction text
st.markdown("""
中国当代年轻人在经济下行的背景下，选择了躺平、无厘头、发癫、搞抽象。这就是这代人的印记，是他们身上的色彩。

当每年数千万毕业生面临毕业就失业的不甘心和没办法时；当他们发现阶级的差距越来越大，寒门不能再出贵子、农民的儿子依旧是农民时，我无力改变这个世界，他们更加无力。

**所以选择了变成这只粉毛小狗，正如我们每个人都是这只粉毛小狗。**
""")

# Pink divider line
st.markdown('<hr class="pink-divider">', unsafe_allow_html=True)

# ============================================
# CHAPTER 1: The Flood (卷不动：千万人的洪流)
# ============================================
st.markdown("## 第一章：千万人的洪流与越来越窄的桥")

# Generate mock data for graduates vs job openings
years = list(range(2018, 2029))
graduates = [8.2, 8.5, 8.9, 9.1, 9.5, 10.0, 11.2, 12.5, 13.5, 14.0, 14.2]  # Millions
job_openings = [10.0, 10.2, 10.5, 9.8, 9.2, 8.8, 8.5, 8.3, 8.5, 8.7, 9.0]  # Millions

df_flood = pd.DataFrame({
    '年份': years,
    '毕业生人数(百万)': graduates,
    '岗位需求(百万)': job_openings
})

# Create area chart with Plotly
fig_flood = go.Figure()

# Add graduates area (grey flood)
fig_flood.add_trace(go.Scatter(
    x=df_flood['年份'],
    y=df_flood['毕业生人数(百万)'],
    name='毕业生人数',
    fill='tozeroy',
    fillcolor='rgba(112, 128, 144, 0.4)',  # SlateGrey with transparency
    line=dict(color='rgba(112, 128, 144, 0.8)', width=2),
    mode='lines'
))

# Add job openings line (pink line)
fig_flood.add_trace(go.Scatter(
    x=df_flood['年份'],
    y=df_flood['岗位需求(百万)'],
    name='岗位需求',
    line=dict(color='#FFB6C1', width=3),
    mode='lines'
))

# Update layout
fig_flood.update_layout(
    font=dict(family="Microsoft YaHei, 微软雅黑", size=12, color="#333333"),
    plot_bgcolor='#F5F5F5',
    paper_bgcolor='#F5F5F5',
    xaxis=dict(
        showgrid=False,
        title='年份',
        title_font=dict(size=14)
    ),
    yaxis=dict(
        showgrid=False,
        title='人数(百万)',
        title_font=dict(size=14)
    ),
    hovermode='x unified',
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    ),
    height=500
)

st.plotly_chart(fig_flood, use_container_width=True)

st.caption("当红色的需求线被灰色的洪流淹没，'努力'的边际效应正在快速递减。")

st.markdown('<hr class="pink-divider">', unsafe_allow_html=True)

# ============================================
# CHAPTER 2: The Invisible Wall (跨不过：看不见的空气墙)
# ============================================
st.markdown("## 第二章：阶级的惯性与寒门的天花板")

# Generate synthetic data for 500 individuals
np.random.seed(42)
n_individuals = 500

starting_point = np.random.uniform(0, 100, n_individuals)
effort_level = np.random.normal(50, 20, n_individuals)
effort_level = np.clip(effort_level, 0, 100)  # Clip to 0-100 range

# Calculate final achievement: Starting Point has 80% weight, Effort has 20% weight
noise = np.random.normal(0, 5, n_individuals)
final_achievement = (starting_point * 0.8) + (effort_level * 0.2) + noise
final_achievement = np.clip(final_achievement, 0, 100)

df_wall = pd.DataFrame({
    '个人努力程度': effort_level,
    '社会阶层/成就': final_achievement,
    '家庭背景/初始资源': starting_point
})

# Create scatter plot
fig_wall = px.scatter(
    df_wall,
    x='个人努力程度',
    y='社会阶层/成就',
    color='家庭背景/初始资源',
    color_continuous_scale=['#708090', '#C0C0C0', '#FFB6C1'],  # Greys to Pink
    opacity=0.6,
    labels={
        '个人努力程度': '个人努力程度',
        '社会阶层/成就': '社会阶层/成就',
        '家庭背景/初始资源': '家庭背景'
    }
)

# Add horizontal line for "The Ceiling"
fig_wall.add_hline(
    y=85,
    line_dash="dash",
    line_color="#FFB6C1",
    line_width=2,
    annotation_text="空气墙 (The Ceiling)",
    annotation_position="right",
    annotation_font=dict(family="Microsoft YaHei, 微软雅黑", size=12, color="#FFB6C1")
)

# Update layout
fig_wall.update_layout(
    font=dict(family="Microsoft YaHei, 微软雅黑", size=12, color="#333333"),
    plot_bgcolor='#F5F5F5',
    paper_bgcolor='#F5F5F5',
    xaxis=dict(
        showgrid=False,
        title='个人努力程度',
        title_font=dict(size=14),
        range=[-5, 105]
    ),
    yaxis=dict(
        showgrid=False,
        title='社会阶层/成就',
        title_font=dict(size=14),
        range=[-5, 105]
    ),
    height=600,
    coloraxis_colorbar=dict(
        title="家庭背景",
        title_font=dict(size=12)
    )
)

st.plotly_chart(fig_wall, use_container_width=True)

st.caption("寒门再难出贵子：数据模拟显示，出身的权重往往远超努力的变量。")

# High-impact narrative addition - Translated to Chinese
st.markdown("""
<div class="impact-quote">
<strong>在这个坐标系中，每一个粉色的点，都代表一个曾试图冲破灰色天花板的灵魂。</strong>
</div>
""", unsafe_allow_html=True)

# Pink divider line
st.markdown('<hr class="pink-divider">', unsafe_allow_html=True)

# ============================================
# FINAL CHAPTER: The Abstract Escape (最终章：你好，老己)
# ============================================

# Wrap final section in container with padding
with st.container():
    st.markdown('<div class="final-section">', unsafe_allow_html=True)
    
    st.markdown("## 最终章：如果不快乐，就做一只粉色小狗吧")
    
    # The Smiling Doro with divine glow
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <style>
            .divine-doro-container img {
                border-radius: 20px;
                box-shadow: 0 0 30px rgba(255, 182, 193, 0.6),
                            0 0 60px rgba(255, 182, 193, 0.4),
                            0 0 90px rgba(255, 182, 193, 0.2);
            }
            </style>
            <div class="divine-doro-container">
        """, unsafe_allow_html=True)
        
        st.image("Doro_smile.jpg", width=450)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Abstract Metrics with professional card styling - All three in columns
    metric_col1, metric_col2, metric_col3 = st.columns(3)

    with metric_col1:
        st.metric(
            label="精神状态 (Sanity)",
            value="已离线",
            delta="-999%"
        )
    
    with metric_col2:
        st.metric(
            label="抽象指数 (Abstract Level)",
            value="MAX",
            delta="↑ 持续发癫"
        )
    
    with metric_col3:
        st.metric(
            label="今日身份",
            value="老己 / Doro",
            delta=None
        )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Enhanced WordCloud Function with automatic font download and improved resolution
    def generate_wordcloud():
        try:
            # Font download configuration
            FONT_URL = "https://github.com/googlefonts/noto-cjk/raw/main/Sans/OTF/SimplifiedChinese/NotoSansCJKsc-Regular.otf"
            FONT_PATH = "local_font.ttf"
            
            # Download font if it doesn't exist
            if not os.path.exists(FONT_PATH):
                try:
                    st.info("🔄 Downloading Chinese font for word cloud... (first time only)")
                    response = requests.get(FONT_URL, timeout=30)
                    response.raise_for_status()
                    
                    with open(FONT_PATH, 'wb') as f:
                        f.write(response.content)
                    st.success("✅ Font downloaded successfully!")
                except Exception as e:
                    st.warning(f"⚠️ Font download failed: {str(e)}. Using system default font.")
                    FONT_PATH = None
            
            keywords = [
                "躺平", "发癫", "抽象", "你好老己", "吗喽", "牛马", "Doro", 
                "放过自己", "我不卷了", "随便吧", "毁灭吧", "缝缝补补", 
                "无力感", "生活万岁", "摆烂", "老己", "粉色小狗", "和解"
            ]
            
            # Create frequency dictionary
            word_freq = {}
            for word in keywords:
                word_freq[word] = np.random.randint(3, 10)
            
            # Custom Doro color function with low-saturation, high-brightness palette
            def doro_color_func(word, font_size, position, orientation, random_state=None, **kwargs):
                colors = ["#FFB6C1", "#F8C8DC", "#FADADD", "#D8BFD8", "#FFC0CB"]
                return np.random.choice(colors)
            
            # Generate word cloud with transparent background and higher resolution
            wc = WordCloud(
                width=2000,
                height=1000,
                scale=2,
                background_color=None,
                mode="RGBA",
                font_path=FONT_PATH,
                color_func=doro_color_func,
                relative_scaling=0.5,
                min_font_size=15
            ).generate_from_frequencies(word_freq)
            
            # Convert to image
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.imshow(wc, interpolation='bilinear')
            ax.axis('off')
            fig.patch.set_facecolor('#F5F5F5')
            plt.tight_layout(pad=0)
            
            # Save to BytesIO
            buf = BytesIO()
            plt.savefig(buf, format='png', bbox_inches='tight', facecolor='#F5F5F5', dpi=150)
            buf.seek(0)
            plt.close()
            
            return buf
            
        except Exception as e:
            # Fallback: create a simple error placeholder
            st.error(f"❌ Word cloud generation failed: {str(e)}")
            st.info("💡 The word cloud represents contemporary youth vocabulary like '躺平', '发癫', '老己', '放过自己'")
            
            # Return a simple placeholder image
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.text(0.5, 0.5, '词云生成中...\nWord Cloud Loading...', 
                   ha='center', va='center', fontsize=20, color='#FFB6C1')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            fig.patch.set_facecolor('#F5F5F5')
            
            buf = BytesIO()
            plt.savefig(buf, format='png', bbox_inches='tight', facecolor='#F5F5F5', dpi=150)
            buf.seek(0)
            plt.close()
            
            return buf

    # Display Word Cloud
    st.markdown("### 当代年轻人的精神图谱")
    wordcloud_image = generate_wordcloud()
    st.image(wordcloud_image, use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Final Narrative - Enhanced and centered
    st.markdown("""
        <div class="final-narrative">
            <strong>世界破破烂烂，小狗缝缝补补。</strong><br><br>
            既然寒门难出贵子，既然阶级无法逾越，<br>
            那就在这只粉色小狗的笑容里，与那个不甘心的自己和解。<br><br>
            你好，老己。再见，老己。
        </div>
    """, unsafe_allow_html=True)
    
    # Interactive Button with Chinese success message
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🌸 按下按钮，领取今日份的抽象力量", use_container_width=True):
            st.balloons()
            st.success("✨ 你现在是一只经过认证的粉色小狗了。记得对自己温柔一点，世界虽然破破烂烂，但你已经足够优秀。")
            st.markdown("""
                <div style='text-align: center; padding: 1.5rem; color: #4F4F4F; font-size: 1.1rem; background: #FFF0F5; border-radius: 10px; margin-top: 1rem;'>
                    <em>记住：世界再难，你也可以选择温柔地活着。</em>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
