%%writefile app.py

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool")

st.title("📊 Smart Analytics Tool")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Dataset Preview
    st.header("📄 Dataset Preview")
    st.dataframe(df.head())

    # Missing Values
    st.header("🔍 Missing Value Analysis")
    st.write(df.isnull().sum())

    # Statistical Summary
    st.header("📈 Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:

        # Histogram
        st.header("📊 Histogram")

        column = st.selectbox(
            "Select Column",
            numeric_cols
        )

        fig1 = px.histogram(
            df,
            x=column
        )

        st.plotly_chart(fig1)

        # Scatter Plot
        st.header("📉 Scatter Plot")

        x_col = st.selectbox(
            "Select X Column",
            numeric_cols
        )

        y_col = st.selectbox(
            "Select Y Column",
            numeric_cols,
            index=min(1, len(numeric_cols)-1)
        )

        fig2 = px.scatter(
            df,
            x=x_col,
            y=y_col
        )

        st.plotly_chart(fig2)

        # Bar Chart
        st.header("📋 Bar Chart")

        bar_col = st.selectbox(
            "Bar Chart Column",
            numeric_cols
        )

        fig3 = px.bar(
            df,
            x=df.index,
            y=bar_col
        )

        st.plotly_chart(fig3)

        # Correlation Heatmap
        st.header("🔥 Correlation Heatmap")

        corr = df[numeric_cols].corr()

        fig4 = px.imshow(
            corr,
            text_auto=True
        )

        st.plotly_chart(fig4)

        # Outlier Detection
        st.header("🚨 Outlier Detection")

        outlier_col = st.selectbox(
            "Select Column for Outliers",
            numeric_cols
        )

        q1 = df[outlier_col].quantile(0.25)
        q3 = df[outlier_col].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        outliers = df[
            (df[outlier_col] < lower) |
            (df[outlier_col] > upper)
        ]

        st.write("Outliers Found:", len(outliers))
        st.dataframe(outliers)

        # Download Dataset
        st.header("⬇ Download Dataset")

        csv = df.to_csv(index=False)

        st.download_button(
            "Download CSV",
            csv,
            "cleaned_dataset.csv",
            "text/csv"
        )
