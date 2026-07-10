import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(page_title="Arabic Flashcards", layout="wide")


# Load Custom CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css()


# Function to load data
@st.cache_data
def load_data():
    file_path = "Data/ArabicWords.xlsx"
    try:
        df = pd.read_excel(file_path)
        df.columns = df.columns.str.strip()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()


# Initialize Session State
if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "flipped" not in st.session_state:
    st.session_state.flipped = False


def next_card():
    st.session_state.current_index += 1
    st.session_state.flipped = False


def prev_card():
    if st.session_state.current_index > 0:
        st.session_state.current_index -= 1
        st.session_state.flipped = False


def toggle_flip():
    st.session_state.flipped = not st.session_state.flipped


def main():
    st.title("📇 Arabic Flashcards")
    st.markdown("---")

    df = load_data()

    if df.empty:
        st.warning("No data found. Please check your Excel file.")
        return

    # Ensure index is within bounds
    if st.session_state.current_index >= len(df):
        st.session_state.current_index = 0

    # Get current word data
    row = df.iloc[st.session_state.current_index]

    arabic_word = row.get("Arabic", "")
    urdu_word = row.get("Urdu", "")
    urdu_jumla = row.get("UrduJumla", "")
    arabic_jumla = row.get("ArabicJumla", "")
    english_jumla = row.get("EnglishJumla", "")

    # Progress
    st.progress((st.session_state.current_index + 1) / len(df))
    st.caption(f"Word {st.session_state.current_index + 1} of {len(df)}")

    # Layout: Two columns
    col1, col2 = st.columns(2)

    # Left Column: The Main Flashcard
    with col1:
        # Container 1: Arabic Word
        with st.container(border=True):
            st.caption("ARABIC WORD")
            st.markdown(
                f"<div class='arabic-word'>{arabic_word}</div>", unsafe_allow_html=True
            )

        # Container 2: Urdu Meaning (Only if flipped)
        if st.session_state.flipped:
            with st.container(border=True):
                st.caption("MEANING")
                st.markdown(
                    f"<div class='urdu-meaning'>{urdu_word}</div>",
                    unsafe_allow_html=True,
                )
        else:
            # Optional: Placeholder or just empty space
            pass

    # Right Column: Sentences
    with col2:
        if st.session_state.flipped:
            with st.container(border=True):
                st.caption("EXAMPLE SENTENCES")

                st.markdown(
                    f"<div class='arabic-sentence'>{arabic_jumla}</div>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"<div class='urdu-sentence'>{urdu_jumla}</div>",
                    unsafe_allow_html=True,
                )
                if english_jumla and str(english_jumla) != "nan":
                    st.markdown(
                        f"<div class='english-sentence'>{english_jumla}</div>",
                        unsafe_allow_html=True,
                    )
        else:
            with st.container(border=True):
                st.markdown(
                    "<div style='height: 200px; display: flex; align-items: center; justify-content: center; color: #ccc;'>Reveal to see examples</div>",
                    unsafe_allow_html=True,
                )

    # Navigation Controls
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3, c4, c5 = st.columns([1, 2, 2, 2, 1])

    with c2:
        if st.button(
            "⬅️ Previous",
            disabled=(st.session_state.current_index == 0),
            use_container_width=True,
        ):
            prev_card()
            st.rerun()

    with c3:
        btn_text = "Hide Meaning" if st.session_state.flipped else "Show Meaning"
        if st.button(btn_text, type="primary", use_container_width=True):
            toggle_flip()
            st.rerun()

    with c4:
        if st.button("Next ➡️", use_container_width=True):
            next_card()
            st.rerun()


if __name__ == "__main__":
    main()
