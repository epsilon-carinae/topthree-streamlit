def top_three(studentScores):

    first= float('-inf')
    second = float('-inf')
    third = float('-inf')


    for score in studentScores:

        if score > first:

            third = second
            second = first
            first = score

        elif score > second:

            third = second
            second = score

        elif score > third:
            third = score

        else:

            pass

    return first, second, third




# --- Streamlit interface ---

import streamlit as st

st.title(" Top 3 ")

st.write("Enter a list of numbers separated by commas:")

user_input = st.text_input("Example: 10, 3, 45, 27, 23, 1")

if user_input:
    try:
        # Convert input into a list of floats
        numbers = [int(x.strip()) for x in user_input.split(",")]
        result = top_three(numbers)
        st.success(f"🏆 The Top 3 are: ")
        st.success(f'🥇 Gold: {result[0]}')
        st.success(f'🥈 Silver: {result[1]}')
        st.success(f'🥉 Bronze: {result[2]}')
    except ValueError:
        st.error("❌ Please enter valid numbers separated by commas.")
