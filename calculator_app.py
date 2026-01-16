
import streamlit as st
from calculator_logic import add, subtract, multiply, divide

st.set_page_config(
    page_title="Cal Calculator",
    page_icon="",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS for dark theme and fancy styling
st.markdown(
    """
    <style>
    .stApp {
        background-color: #1a1a2e;
        color: #e0e0e0;
    }
    .stTextInput>div>div>input {
        background-color: #2e2e4a;
        color: #e0e0e0;
        border: 1px solid #4a4a6e;
        border-radius: 0.5rem;
        padding: 0.75rem;
    }
    .stSelectbox>div>div>div {
        background-color: #2e2e4a;
        color: #e0e0e0;
        border: 1px solid #4a4a6e;
        border-radius: 0.5rem;
        padding: 0.5rem;
    }
    .stButton>button {
        background-color: #e94560;
        color: white;
        border-radius: 0.5rem;
        padding: 0.75rem 1.5rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #b82c42;
    }
    .stTitle {
        color: #e94560;
        text-align: center;
        font-size: 3em;
        margin-bottom: 1em;
    }
    .stHeader {
        color: #e0e0e0;
        font-size: 1.5em;
        margin-top: 1em;
        margin-bottom: 0.5em;
    }
    .stAlert {
        border-radius: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1 class='stTitle'>Calculator</h1>", unsafe_allow_html=True)

st.markdown("<p class='stHeader'>Enter your numbers and choose an operation:</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    num1_str = st.text_input("First Number", value="0", key="num1_input")

with col2:
    num2_str = st.text_input("Second Number", value="0", key="num2_input")

operation = st.selectbox(
    "Select Operation",
    ("Add", "Subtract", "Multiply", "Divide"),
    key="operation_select",
)

result = None
error_message = ""

try:
    num1 = float(num1_str)
    num2 = float(num2_str)

    if operation == "Add":
        result = add(num1, num2)
    elif operation == "Subtract":
        result = subtract(num1, num2)
    elif operation == "Multiply":
        result = multiply(num1, num2)
    elif operation == "Divide":
        result = divide(num1, num2)

except ValueError as e:
    error_message = str(e)
except Exception as e:
    error_message = f"An unexpected error occurred: {e}"

st.markdown("---")

if error_message:
    st.error(f"Error: {error_message}", icon="🚨")
elif result is not None:
    st.markdown(f"<h2 style='color: #8aff8a; text-align: center;'>Result: {result}</h2>", unsafe_allow_html=True)

