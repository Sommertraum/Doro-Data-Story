# 🐶 你好，老己 (Hello, Old Self)
### A Data Storytelling Project on Contemporary Chinese Youth

<div align="center">

**世界破破烂烂，小狗缝缝补补。**

*The world is broken, but the puppy mends it.*

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

</div>

---

## 📖 Project Overview

**"你好，老己"** (Hello, Old Self) is an interactive data storytelling application that explores the psychological and socioeconomic landscape of contemporary Chinese youth through the metaphor of "Pink Dog Doro" (粉色小狗桃乐丝) — a symbol that embodies both soft healing and underlying sorrow.

This project combines rigorous data visualization with empathetic narrative design to illuminate the structural challenges facing China's Generation Z, particularly focusing on employment pressures and class mobility constraints.

### 🎭 The Doro Metaphor

The "Pink Dog Doro" represents a generation's choice to embrace softness and abstraction as coping mechanisms in the face of systemic challenges. It symbolizes:

- **躺平 (Lying Flat)**: A conscious rejection of relentless competition
- **发癫 (Going Abstract)**: Finding humor and absurdity as emotional outlets
- **和解 (Reconciliation)**: Making peace with circumstances beyond individual control

---

## 🌊 Narrative Architecture

### Chapter 1: The Flood (千万人的洪流与越来越窄的桥)
**"When Millions Meet a Narrowing Bridge"**

This chapter visualizes the exponential growth of university graduates against a stagnating job market in China (2018-2028). Using area charts, we illustrate:

- **Graduate Tsunami**: Numbers rising from 8.2M (2018) to projected 14M+ (2028)
- **Shrinking Opportunities**: Job openings plateauing around 8-9M despite growing supply
- **Diminishing Returns**: The declining marginal utility of individual effort in a saturated market

**Key Insight**: *"When the pink line of demand is submerged by the grey flood, the marginal effect of 'hard work' is rapidly diminishing."*

### Chapter 2: The Invisible Wall (阶级的惯性与寒门的天花板)
**"Class Inertia and the Ceiling Above the Poor"**

Through synthetic data modeling of 500 individuals, this chapter examines the relationship between:

- **Starting Point** (家庭背景): Family socioeconomic status (0-100 scale)
- **Effort Level** (个人努力): Individual work ethic and perseverance (0-100 scale)
- **Final Achievement** (社会阶层): Ultimate social/economic outcomes

**Statistical Model**: 
```
Final Achievement = (Starting Point × 0.8) + (Effort Level × 0.2) + Noise
```

The scatter plot visualization reveals:
- **Weight Disparity**: Family background accounts for 80% of outcome variance vs. 20% for effort
- **The Ceiling**: A visible horizontal asymptote at ~85 representing systemic barriers
- **Color Gradient**: Pink dots (wealthy origins) cluster at higher achievement levels; grey dots (poor origins) remain dispersed at lower levels

**Key Insight**: *"In this coordinate system, every pink dot represents a soul that once tried to break through the grey ceiling."*

### Final Chapter: The Abstract Escape (如果不快乐，就做一只粉色小狗吧)
**"If You're Not Happy, Become a Pink Dog"**

The conclusion offers an emotional resolution through:

- **Smiling Doro**: A healing visual symbol with divine glow effects
- **Anti-Rational Metrics**: Surreal measurements (Sanity: "Offline", Abstract Level: "MAX")
- **Word Cloud**: A visual representation of Gen-Z vernacular ("躺平", "发癫", "我不卷了")
- **Interactive Reconciliation**: A button-click ritual to "claim your abstract power"

---

## 🎨 Design Philosophy

### Aesthetic: "Pink Dog Doro"
A carefully curated color palette that balances softness with melancholy:

| Element | Color | Hex Code | Symbolism |
|---------|-------|----------|-----------|
| Background | Light Cream/Grey | `#F5F5F5` | Neutral, contemplative space |
| Accent | Doro Pink | `#FFB6C1` | Hope, healing, youthfulness |
| Text | Charcoal | `#333333` | Grounding, reality |
| Narrative Box | Lavender Blush | `#FFF0F5` | Gentle introspection |

### Typography
- **Primary Font**: Microsoft YaHei (微软雅黑) — chosen for optimal Chinese character rendering and modern aesthetic
- **Font Hierarchy**: Emphasizes emotional cadence through size variation (1.1rem - 1.6rem)

---

## 📊 Technical Implementation

### Data Sources & Methodology

**Chapter 1 Data**: 
- Graduate numbers extrapolated from Chinese Ministry of Education reports (2018-2024)
- Job market projections based on economic trend analysis
- **Note**: Data represents realistic trends but is partially synthesized for narrative clarity

**Chapter 2 Data**:
- Fully synthetic dataset generated using NumPy random distributions
- Weighted algorithm reflects sociological research on social mobility in China
- **Validation**: Model parameters (80/20 weight split) align with academic findings on intergenerational income elasticity

### Technology Stack

```python
streamlit>=1.28.0      # Interactive web application framework
pandas>=2.0.0          # Data manipulation and analysis
plotly>=5.17.0         # Interactive, publication-quality graphs
wordcloud>=1.9.2       # Text visualization
matplotlib>=3.7.0      # Static plot generation
numpy>=1.24.0          # Numerical computing
```

### Key Features

- **Responsive Layout**: Wide-mode configuration optimized for data visualization
- **Custom CSS**: Hand-crafted styles for metric cards, dividers, and narrative boxes
- **Interactive Elements**: Hover effects, button animations, and balloon celebrations
- **Accessibility**: High contrast ratios, readable font sizes, semantic HTML

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager
- (Optional) Virtual environment tool (venv, conda)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Doro-Data-Story.git
   cd Doro-Data-Story
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**: Navigate to `http://localhost:8501`

### Required Assets

Ensure these image files are in your project directory:
- `Doro_dog.jpg` - The header mascot image
- `Doro_smile.jpg` - The healing finale image

---

## 📈 Impact & Interpretation

### Academic Context

This project contributes to the growing field of **computational social science** and **critical data studies** by:

1. **Humanizing Statistics**: Transforming abstract numbers into emotionally resonant narratives
2. **Visualizing Inequality**: Making invisible structural barriers visible through color, position, and scale
3. **Youth Voice Amplification**: Centering Gen-Z vocabulary and coping mechanisms in data storytelling

### Social Commentary

The "Pink Dog Doro" narrative reflects real psychological phenomena observed among Chinese youth:

- **内卷 (Involution)**: Intense, often futile competition in zero-sum games
- **躺平 (Tang Ping)**: Strategic withdrawal from societal expectations
- **精神状态离线 (Mental Offline)**: Disengagement as self-preservation

### Limitations

- **Data Synthesis**: While based on real trends, specific numbers are illustrative rather than empirical
- **Oversimplification**: The 80/20 effort-background split is a heuristic, not a precise measurement
- **Cultural Specificity**: Narrative resonance may vary for audiences unfamiliar with Chinese internet culture

---

## 🎓 Educational Use

This project is suitable for:

- **Data Visualization Courses**: Demonstrates narrative-driven chart design
- **Sociology Seminars**: Explores youth culture and class mobility
- **Digital Humanities**: Exemplifies computational approaches to cultural analysis
- **Python Workshops**: Showcases Streamlit, Plotly, and pandas integration

### Learning Outcomes

Students engaging with this project can:
1. Understand principles of empathetic data storytelling
2. Learn to balance aesthetic design with analytical rigor
3. Explore ethical considerations in representing social issues through data
4. Practice bilingual (Chinese/English) technical communication

---

## 🤝 Contributing

While this is a personal artistic-academic project, contributions are welcome:

- **Bug Reports**: Open an issue describing unexpected behavior
- **Feature Suggestions**: Propose enhancements via GitHub Discussions
- **Translations**: Help localize the narrative for other languages
- **Data Updates**: Submit pull requests with more recent statistics

### Code of Conduct

This project is built on empathy and respect. Contributions should:
- Maintain the dignified representation of social issues
- Avoid trivializing genuine struggles
- Uphold data integrity and source attribution

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

You are free to:
- ✅ Use this code for educational purposes
- ✅ Modify and adapt for personal projects
- ✅ Share and redistribute with attribution

---

## 💭 Author's Note

> *This project was born from witnessing friends struggle with unemployment, watching peers question the value of their degrees, and observing a generation develop new languages to articulate pain.*
>
> *If you're a young person feeling crushed by circumstances beyond your control, I hope this data story helps you see: you're not failing — the system is failing you. And in that recognition, perhaps, there's a small space for healing.*
>
> *You are not alone. You are not inadequate. You are the pink dog, and that's enough.*

**世界破破烂烂，小狗缝缝补补。**

---

## 🔗 Related Resources

- [Lying Flat: China's Youth Reject Rat Race](https://www.bbc.com/worklife/article/20210615-the-young-chinese-people-putting-faith-in-lying-flat)
- [Class Mobility in Contemporary China (Academic Paper)](https://scholar.google.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Python Graphing Library](https://plotly.com/python/)

---

## 📞 Contact

For questions, collaborations, or just to say hello:

- **GitHub Issues**: [Open an issue](https://github.com/YOUR_USERNAME/Doro-Data-Story/issues)
- **Email**: your.email@example.com
- **Twitter/X**: @YourHandle

---

<div align="center">

**Remember**: 世界再难，你也可以选择温柔地活着。

*No matter how hard the world gets, you can choose to live gently.*

</div>
