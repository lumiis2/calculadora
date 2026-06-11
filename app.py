import streamlit as st

from calculator import add, subtract, multiply, divide, power, sqrt

st.set_page_config(
    page_title="Calculator Pro",
    page_icon="🧮",
    layout="centered",
    )

if "history" not in st.session_state:
    st.session_state.history = []

st.title("🧮 Calculator Pro")
st.caption("A modern calculator built with Python and Streamlit")

st.divider()

operation = st.selectbox(
    "Select an operation",
    [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division",
    "Power",
    "Square Root",
    ],
    )

result = None

try:
    if operation == "Square Root":
        number = st.number_input(
        "Enter a number",
        value=0.0,
        format="%.2f",
        )

        if st.button("Calculate", use_container_width=True):
            result = sqrt(number)

            operation_text = f"√({number}) = {result}"
            st.session_state.history.append(operation_text)

    else:
        col1, col2 = st.columns(2)

        with col1:
            a = st.number_input(
                "First number",
                value=0.0,
                format="%.2f",
                key="first_number",
            )

        with col2:
            b = st.number_input(
                "Second number",
                value=0.0,
                format="%.2f",
                key="second_number",
            )

        if st.button("Calculate", use_container_width=True):
            operations = {
                "Addition": (add, "+"),
                "Subtraction": (subtract, "-"),
                "Multiplication": (multiply, "×"),
                "Division": (divide, "÷"),
                "Power": (power, "^"),
            }

            func, symbol = operations[operation]

            result = func(a, b)

            operation_text = f"{a} {symbol} {b} = {result}"
            st.session_state.history.append(operation_text)

    if result is not None:
        st.success(f"Result: {result}")

except ValueError as error:
    st.error(str(error))

    st.divider()

    st.subheader("📜 Operation History")

if st.session_state.history:
    for item in reversed(st.session_state.history):
        st.write(f"• {item}")

else:
    st.info("No calculations performed yet.")

if st.button("Clear History"):
    st.session_state.history = []
    st.rerun()
