import streamlit as st

st.title("🔢 Prime Number Checker")

# User input
num = st.number_input("Enter a number:", min_value=1, step=1)

def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

if num:
    if is_prime(num):
        st.success(f"✅ {num} is a Prime Number")
    else:
        st.error(f"❌ {num} is NOT a Prime Number")
