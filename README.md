# Smart Analytics Tool

A generic data analysis tool built using Streamlit and Plotly that allows users to upload any CSV dataset and explore summaries and dynamic charts.

##  Features
- **CSV Upload Feature**: Upload any custom `.csv` data file.
- **Dataset Preview**: View the first 5 rows of the dataset.
- **Missing Value Analysis**: Automatically checks and lists null/blank value counts.
- **Basic Statistical Summary**: Displays descriptive statistics (`df.describe`).
- **3 Dynamic Visualizations**: Interactive dropdowns to generate Bar charts, Histograms, and Line charts on the fly.

##  Instructions to Run

1. Install requirements:
```bash
   pip install -r requirements.txt
2. Run the application:
    python -m streamlit run tool.py