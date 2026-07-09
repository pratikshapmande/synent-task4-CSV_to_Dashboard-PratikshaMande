import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CSV Dashboard")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    numeric_columns = df.select_dtypes(
        include=['float64', 'int64']
    ).columns

    if len(numeric_columns) > 0:

        selected_column = st.selectbox(
            "Select Column",
            numeric_columns
        )

        st.subheader("Histogram")

        fig, ax = plt.subplots()

        ax.hist(df[selected_column], bins=10)

        ax.set_title(
            f"Distribution of {selected_column}"
        )
        st.pyplot(fig)

        st.subheader("Bar Chart")

        fig2, ax2 = plt.subplots()

        df[selected_column].value_counts().head(10).plot(
            kind='bar',
            ax=ax2
          )

        st.pyplot(fig2)
    numeric_df = df.select_dtypes(include=['int64', 'float64'])

    if numeric_df.shape[1] >= 2:

         st.subheader("Correlation Heatmap")

         fig, ax = plt.subplots(figsize=(8, 6))

         sns.heatmap(
             numeric_df.corr(),
             annot=True,
             cmap="coolwarm",
             ax=ax
        )

         st.pyplot(fig)

    else:
        st.warning("Not enough numeric columns for heatmap.")
        