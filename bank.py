import streamlit as st

# Initialize balance
if "balance" not in st.session_state:
    st.session_state.balance = 5000

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# Login
st.title("🏧 ATM Management System")

if not st.session_state.logged_in:
    pin = st.text_input("Enter ATM PIN", type="password")

    if st.button("Login"):
        if pin == "1234":
            st.session_state.logged_in = True
            st.success("Login Successful!")
        else:
            st.error("Invalid PIN")

else:
    st.sidebar.title("Menu")
    option = st.sidebar.radio(
        "Choose an Option",
        ["Check Balance", "Deposit", "Withdraw", "Logout"]
    )

    if option == "Check Balance":
        st.subheader("Account Balance")
        st.success(f"Your Balance: ₹{st.session_state.balance}")

    elif option == "Deposit":
        st.subheader("Deposit Amount")

        dep = st.number_input(
            "Enter Deposit Amount",
            min_value=1,
            step=1
        )

        if st.button("Deposit"):
            st.session_state.balance += dep
            st.success(f"₹{dep} Deposited Successfully!")
            st.info(f"Current Balance: ₹{st.session_state.balance}")

    elif option == "Withdraw":
        st.subheader("Withdraw Amount")

        wd = st.number_input(
            "Enter Withdraw Amount",
            min_value=1,
            step=1
        )

        if st.button("Withdraw"):
            if wd <= st.session_state.balance:
                st.session_state.balance -= wd
                st.success("Amount Debited Successfully!")
                st.info(f"Current Balance: ₹{st.session_state.balance}")
            else:
                st.error("Insufficient Balance!")

    elif option == "Logout":
        st.session_state.logged_in = False
        st.success("Logged Out Successfully!")
        st.rerun()
