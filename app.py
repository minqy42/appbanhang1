
import streamlit as st

st.set_page_config(
    page_title="Shop Online",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ CỬA HÀNG ONLINE")
st.write("Chào mừng bạn đến với cửa hàng!")

products = [
    {"id": 1, "name": "Áo thun", "price": 150000},
    {"id": 2, "name": "Quần jean", "price": 250000},
    {"id": 3, "name": "Giày sneaker", "price": 450000},
    {"id": 4, "name": "Túi xách", "price": 350000},
]

if "cart" not in st.session_state:
    st.session_state.cart = []

st.subheader("📦 SẢN PHẨM")

cols = st.columns(2)

for i, product in enumerate(products):
    with cols[i % 2]:
        st.markdown(f"### {product['name']}")
        st.write(f"Giá: {product['price']:,} VNĐ")

        if st.button(
            "Thêm vào giỏ hàng",
            key=product["id"]
        ):
            st.session_state.cart.append(product)
            st.success("Đã thêm vào giỏ hàng!")
            st.rerun()

st.divider()

st.subheader("🛒 GIỎ HÀNG")

for item in st.session_state.cart:
    st.write(
        f"{item['name']} - {item['price']:,} VNĐ"
    )

total = sum(
    item["price"] for item in st.session_state.cart
)

st.subheader(f"Tổng tiền: {total:,} VNĐ")

if st.button("Xóa giỏ hàng"):
    st.session_state.cart = []
    st.rerun()

if st.button("Đặt hàng"):
    if st.session_state.cart:
        st.success("Đặt hàng thành công!")
        st.session_state.cart = []
        st.rerun()
    else:
        st.warning("Giỏ hàng đang trống!")

