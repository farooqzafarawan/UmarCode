import streamlit as st

# Set page config (must be first)
st.set_page_config(page_title="Hello Streamlit", layout="centered")

# Title and description
st.title("🎉 Welcome to Streamlit!")
st.write("This is a beginner-friendly app to learn Streamlit basics.")

# Divider
st.divider()

# 1. Text Input
st.subheader("1. Text Input")
name = st.text_input("Enter your name:", placeholder="Type your name here")
if name:
    st.write(f"Hello, **{name}**! 👋")

# 2. Slider
st.subheader("2. Slider")
age = st.slider("Select your age:", min_value=1, max_value=100, value=25)
st.write(f"You are **{age}** years old")

# 3. Selectbox (Dropdown)
st.subheader("3. Dropdown")
favorite = st.selectbox("Pick your favorite fruit:", ["Apple", "Banana", "Orange", "Mango"])
st.write(f"You selected: **{favorite}** 🍎")

# 4. Radio buttons
st.subheader("4. Radio Buttons")
mood = st.radio("How are you feeling?", ["Happy 😊", "Sad 😢", "Excited 🎉"])
st.write(f"Your mood: **{mood}**")

# 5. Button
st.subheader("5. Button")
if st.button("Click Me!"):
    st.success("You clicked the button! 🎊")
    st.balloons()

# 6. Checkbox
st.subheader("6. Checkbox")
agree = st.checkbox("I agree to the terms")
if agree:
    st.write("✅ You agreed!")

# Divider
st.divider()

# Display summary
st.subheader("Your Summary")
if name:
    st.info(f"**Name:** {name}")
    st.info(f"**Age:** {age}")
    st.info(f"**Favorite Fruit:** {favorite}")
    st.info(f"**Mood:** {mood}")
else:
    st.warning("Please enter your name above to see the summary!")
