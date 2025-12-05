import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(page_title="Arabic Flashcards", layout="wide")


# Function to load data
@st.cache_data
def load_data():
    file_path = "Data/ArabicWords.xlsx"

    # Read the Excel file and return the DataFrame
    df = pd.read_excel(file_path)
    return df


# Main app layout
def main():
    st.title("📇 Arabic Flashcards App")
    st.markdown("---")

    # Load data
    df = load_data()

    if df is not None:
        st.success(f"Successfully loaded {len(df)} words!")

        # Temporary: Show data to verify columns
        with st.expander("View Raw Data"):
            st.dataframe(df)

    else:
        st.warning("Please ensure 'Data/ArabicWords.xlsx' exists and is readable.")


if __name__ == "__main__":
    main()
