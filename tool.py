import streamlit as st
import pandas as pd
import plotly.express as px


st.title(" Smart Analytics Tool")
st.write("Upload any CSV spreadsheet below to analyze it instantly!")


uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
  
    df = pd.read_csv(uploaded_file)


    st.subheader("1. Dataset Preview (First 5 Rows)")
    st.write(df.head())


    st.subheader("2. Missing Value Analysis")
    st.write("Number of blank cells in each column:")
    st.write(df.isnull().sum())

    st.subheader("3. Basic Statistical Summary")
    st.write(df.describe(include='all').astype(str))


    st.subheader("4. Dynamic Visualizations")
    columns = df.columns.tolist()

 
    st.write("#### Chart 1: Bar Chart Generator")
    bar_x = st.selectbox("Select X-Axis for Bar Chart:", columns, key="bx")
    fig1 = px.bar(df.head(20), x=bar_x)
    st.plotly_chart(fig1)


    st.write("#### Chart 2: Histogram Generator")
    hist_x = st.selectbox("Select column for Histogram:", columns, key="hx")
    fig2 = px.histogram(df, x=hist_x)
    st.plotly_chart(fig2)

    st.write("#### Chart 3: Line Chart Generator")
    line_x = st.selectbox("Select X-Axis for Line Chart:", columns, key="lx")
    line_y = st.selectbox("Select Y-Axis for Line Chart:", columns, key="ly")
    fig3 = px.line(df.head(20), x=line_x, y=line_y)
    st.plotly_chart(fig3)