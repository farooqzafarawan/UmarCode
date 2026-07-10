import random
import streamlit as st

# Safe rerun helper (works across Streamlit versions)
def safe_rerun():
    rerun_fn = getattr(st, "experimental_rerun", None)
    if callable(rerun_fn):
        rerun_fn()
    else:
        st.stop()

# Small kid-friendly word bank (word -> correct meaning + distractors)
WORD_BANK = [
    {"word": "apple", "correct": "a sweet fruit", "distractors": ["a kind of vehicle", "a musical instrument"]},
    {"word": "jump", "correct": "to spring into the air", "distractors": ["to sleep", "to cook food"]},
    {"word": "happy", "correct": "feeling good and glad", "distractors": ["feeling sleepy", "feeling hungry"]},
    {"word": "house", "correct": "a place where people live", "distractors": ["a type of tree", "a kind of shoe"]},
    {"word": "river", "correct": "a flowing body of water", "distractors": ["a tall building", "a small animal"]},
    {"word": "fast", "correct": "moving quickly", "distractors": ["very quiet", "very heavy"]},
]

def init():
    st.set_page_config(page_title="Streamlit Fun Game", layout="wide")
    st.session_state.setdefault("stage", 0)  # 0 = welcome, 1 = playing, 2 = summary
    st.session_state.setdefault("score", 0)
    st.session_state.setdefault("tries", 0)
    # prepare a shuffled list of words and set current item (pop on start)
    st.session_state.setdefault("word_list", [])
    st.session_state.setdefault("word_item", None)
    st.session_state.setdefault("selected_choice", None)
    st.session_state.setdefault("options", [])
    st.session_state.setdefault("completed", False)

def header():
    with st.container():
        st.title("🎈 Streamlit Fun Game")
        st.subheader("A tiny adventure to learn Streamlit controls — for kids!")

def sidebar():
    with st.sidebar.container():
        st.header("How to play")
        st.write("- Pick the best meaning for each word.")
        st.write("- You'll see all words one after another.")
        st.write("- Earn points for correct answers.")
        st.write("---")
        st.markdown("**Progress**")
        # progress based on number of words completed vs total
        total = len(WORD_BANK)
        done = st.session_state.get("tries", 0)
        progress = min(done / total if total else 1.0, 1.0)
        st.progress(progress)
        st.write(f"**Score:** {st.session_state['score']}")

def welcome_screen():
    with st.container():
        st.markdown("### Welcome!")
        st.write("Press Start to begin the Streamlit Fun Game.")
        st.write("You'll be shown words one by one and will pick the best meaning.")
        if st.button("Start Game"):
            # initialize shuffled list and first word
            st.session_state.stage = 1
            st.session_state.score = 0
            st.session_state.tries = 0
            st.session_state.word_list = random.sample(WORD_BANK, len(WORD_BANK))
            st.session_state.word_item = st.session_state["word_list"].pop(0) if st.session_state["word_list"] else None
            st.session_state.options = []
            st.session_state.selected_choice = None
            st.session_state.completed = False
            safe_rerun()

def word_challenge():
    with st.container():
        st.markdown("### Challenge: What does this word mean? 📚")
        item = st.session_state.get("word_item")
        if not item:
            # no word to show => go to summary
            st.session_state.stage = 2
            safe_rerun()
            return

        word = item["word"]
        correct = item["correct"]
        distractors = item["distractors"]

        # prominent display using Streamlit builtins
        with st.container():
            st.header(word)
            remaining = 1 + len(st.session_state.get("word_list", []))
            st.caption(f"{remaining} word(s) remaining")

        # prepare options once per displayed word
        if not st.session_state.get("options"):
            opts = distractors[:]  # copy distractors
            opts.append(correct)
            random.shuffle(opts)
            st.session_state.options = opts
            st.session_state.selected_choice = opts[0] if opts else None

        st.session_state.selected_choice = st.radio(
            "Pick the best meaning:",
            st.session_state.options,
            index=st.session_state.options.index(st.session_state.selected_choice)
                  if st.session_state.selected_choice in st.session_state.options else 0
        )

        if st.button("Submit", key="word_submit"):
            # evaluate answer
            if st.session_state.selected_choice == correct:
                st.success("Correct! 🎉")
                st.session_state.score += 1
            else:
                st.error("Not quite — that's okay!")
                st.info(f"The correct meaning is: **{correct}**")

            st.session_state.tries = st.session_state.get("tries", 0) + 1

            # load next word if available, otherwise finish
            if st.session_state.get("word_list"):
                st.session_state.word_item = st.session_state["word_list"].pop(0)
                st.session_state.options = []
                st.session_state.selected_choice = None
                safe_rerun()
            else:
                st.session_state.word_item = None
                st.session_state.stage = 2
                st.session_state.options = []
                safe_rerun()

def summary():
    with st.container():
        st.markdown("## Game Complete 🎉")
        score = st.session_state.score
        total = len(WORD_BANK)
        st.write(f"You scored **{score}** out of **{total}** points.")
        if score == total:
            st.balloons()
            st.success("Perfect! You knew them all 👍")
        elif score >= total // 2:
            st.info("Nice work! Keep practicing 🌟")
        else:
            st.write("Good try — practice makes perfect! 😊")

        if st.button("Play Again"):
            st.session_state.stage = 1
            st.session_state.score = 0
            st.session_state.tries = 0
            st.session_state.word_list = random.sample(WORD_BANK, len(WORD_BANK))
            st.session_state.word_item = st.session_state["word_list"].pop(0) if st.session_state["word_list"] else None
            st.session_state.options = []
            st.session_state.selected_choice = None
            st.session_state.completed = False
            safe_rerun()

def main():
    init()
    header()
    sidebar()
    stage = st.session_state.get("stage", 0)
    if stage == 0:
        welcome_screen()
    elif stage == 1:
        word_challenge()
    else:
        summary()

if __name__ == "__main__":
    main()