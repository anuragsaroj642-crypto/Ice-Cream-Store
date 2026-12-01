
import streamlit as st

st.set_page_config(page_title="Ice Cream Store", page_icon="🍦")

st.title("🍦 Ice Cream Store")
st.write("Welcome to our Ice Cream Store!")

menu = {
    1: ["Vanilla", 100],
    2: ["Chocolate", 160],
    3: ["Strawberry", 200],
    4: ["Mango", 230],
    5: ["Butterscotch", 250]
}

st.subheader("Our Menu")

for key in menu:
    st.write(
        str(key) + ". " + menu[key][0] +
        " - Rs. " + str(menu[key][1])
    )

if "orders" not in st.session_state:
    st.session_state.orders = []

st.divider()

st.subheader("Place Your Order")

choice = st.selectbox(
    "Select Ice Cream",
    list(menu.keys()),
    format_func=lambda x: menu[x][0]
)

quantity = st.number_input(
    "Enter Quantity",
    min_value=1,
    step=1
)

if st.button("Add to Bill"):
    price = menu[choice][1]
    amount = price * quantity

    st.session_state.orders.append({
        "Ice Cream": menu[choice][0],
        "Price": price,
        "Quantity": quantity,
        "Total": amount
    })

    st.success("Order added successfully!")

st.divider()

st.subheader("Your Bill")

if st.session_state.orders:

    st.table(st.session_state.orders)

    total_bill = 0

    for order in st.session_state.orders:
        total_bill = total_bill + order["Total"]

    st.subheader("Total Bill: Rs. " + str(total_bill))

    if st.button("Clear Order"):
        st.session_state.orders = []
        st.rerun()

else:
    st.info("No orders added yet.")

st.write("Thank you for visiting our store! 🍦")
