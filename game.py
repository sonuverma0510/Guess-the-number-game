
import streamlit as st
import random

st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎯"
)

# Initialize game
if "jackpot" not in st.session_state:
    st.session_state.jackpot = random.randint(1, 100)
    st.session_state.counter = 0
    st.session_state.won = False

# Heading
st.title("🎯 Number Guessing Game")
st.write("Guess a number between 1 and 100!")

# Input
guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100,
    step=1
)

# Guess button
if st.button("Guess"):
    if not st.session_state.won:

        st.session_state.counter += 1

        if guess < st.session_state.jackpot:
            st.warning("Wrong! Guess Higher ⬆️")

        elif guess > st.session_state.jackpot:
            st.warning("Wrong! Guess Lower ⬇️")

        else:
            st.success("🎉 Correct Guess! You Won!")
            st.session_state.won = True

        st.write("Attempts:", st.session_state.counter)

# Restart button
if st.button("Restart Game"):
    st.session_state.jackpot = random.randint(1, 100)
    st.session_state.counter = 0
    st.session_state.won = False
    st.rerun()

# Display attempts
st.info(f"Total Attempts: {st.session_state.counter}")

if st.session_state.won:
    st.balloons()
