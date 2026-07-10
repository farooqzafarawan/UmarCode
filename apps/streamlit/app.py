import streamlit as st
st.text("🚀 Let's learn some Streamlit basics!")
st.write('welcome')


# Set page configr("Text Input")
name = st.text_input("Enter your name:", placeholder="Type here...")
if name:
    st.success(f"Hello, {name}! 👋")

# 2. Slider
st.set_page_config(page_title="Beginner Streamlit App", layout="centered")

# Title
st.title("🎉 Welcome to Streamlit!")
st.write("A simple app to learn basic Streamlit widgets.")

st.divider()

# 1. Text Input
st.subheader("Slider")
level = st.slider("Choose a level:", min_value=1, max_value=5, value=3)
st.write(f"Selected level: **{level}**")

# 3. Selectbox
st.subheader("Dropdown")
choice = st.selectbox("Pick your favorite:", ["Python", "JavaScript", "Rust", "Go"])

# Title of the app
st.title("BMI Calculator")

# Input: Weight in kilograms
weight = st.number_input("Enter your weight (kg):", min_value=0.0, format="%.2f")

# Input: Height format selection
height_unit = st.radio("Select your height unit:", ['Centimeters', 'Meters', 'Feet'])

# Input: Height value based on selected unit
height = st.number_input(f"Enter your height ({height_unit.lower()}):", min_value=0.0, format="%.2f")
#input: years based on selected unit
age_unit = st.radio("Select your age unit:", ['Years', 'Months', 'Days'])
age = st.number_input(f"Enter your age ({age_unit.lower()}):", min_value=0.0, format="%.2f")



# Calculate BMI when button is pressed
if st.button("Calculate BMI"):
    try:
        # Convert height to meters based on selected unit
        if height_unit == 'Centimeters':
            height_m = height / 100
        elif height_unit == 'Feet':
            height_m = height / 3.28
        else:
            height_m = height

        # Prevent division by zero
        if height_m <= 0:
            st.error("Height must be greater than zero.")
        else:
            bmi = weight / (height_m ** 2)
            st.success(f"Your BMI is {bmi:.2f}")

            # BMI interpretation
            if bmi < 16:
                st.error("You are Extremely Underweight")
            elif 16 <= bmi < 18.5:
                st.warning("You are Underweight")
            elif 18.5 <= bmi < 25:
                st.success("You are Healthy")
            elif 25 <= bmi < 30:
                st.warning("You are Overweight")
            else:
                st.error("You are Extremely Overweight")
    except:
        st.error("Please enter valid numeric values.")("Pick your favorite:", ["Python", "JavaScript", "Rust", "Go"])
st.write(f"You selected: **{choice}**")

# 4. Button
st.subheader("Buttons")
col1, col2 = st.columns(2)
with col1:
    if st.button("Click Me"):
        st.info("You clicked the button! ✨")

with col2:
    if st.button("About"):
        st.text("This is a simple Streamlit app demonstrating basic widgets.")

st.divider()

st.text("🚀 Streamlit makes it easy to build interactive apps!")




