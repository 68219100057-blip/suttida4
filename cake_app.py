import streamlit as st

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="เค้กวันเกิดออนไลน์ - Birthday Cake Bakery",
    page_icon="🎂"
)

# กำหนดราคาเค้กตามขนาด
size_prices = {
    "1 ปอนด์": 350,
    "2 ปอนด์": 600,
    "3 ปอนด์": 850
}

# แสดงหัวข้อเว็บไซต์
st.title("🎂 Birthday Cake Bakery")
st.write("ระบบสั่งทำเค้กวันเกิดออนไลน์")

st.divider()

# แสดงราคาเริ่มต้น
st.subheader("ราคาเค้กตามขนาด")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("1 ปอนด์")
    st.write("350 บาท")
with col2:
    st.info("2 ปอนด์")
    st.write("600 บาท")
with col3:
    st.info("3 ปอนด์")
    st.write("850 บาท")

st.divider()

# แบบฟอร์มสั่งซื้อ
st.subheader("🎂 รายละเอียดเค้กที่สั่งทำ")

name = st.text_input("ชื่อผู้สั่งซื้อ")

cake_size = st.selectbox(
    "เลือกขนาดเค้ก",
    ["1 ปอนด์", "2 ปอนด์", "3 ปอนด์"]
)

cake_flavor = st.selectbox(
    "เลือกรสชาติเนื้อเค้ก",
    ["ช็อกโกแลต", "วนิลา", "สตรอว์เบอร์รี่", "ชาไทย", "นมสด"]
)

cake_text = st.text_input("ข้อความที่ต้องการเขียนบนหน้าเค้ก (เช่น Happy Birthday ...)")

# ออปชันเสริม
add_candles = st.checkbox("รับเทียนวันเกิดเพิ่ม (+10 บาท)")

quantity = st.number_input(
    "จำนวนก้อน",
    min_value=1,
    max_value=10,
    value=1
)

# คำนวณราคา
base_price = size_prices[cake_size]
if add_candles:
    base_price += 10

total = base_price * quantity

# แสดงรายละเอียดและราคาเรียลไทม์
st.divider()
st.write("ราคาต่อก้อน: ", base_price, "บาท")
st.write("จำนวน: ", quantity, "ก้อน")
st.subheader(f"ยอดรวมทั้งสิ้น: {total:,} บาท")
st.divider()

# ปุ่มยืนยันการสั่งซื้อ
if st.button("ยืนยันการสั่งเค้ก"):
    if not name.strip():
        st.error("กรุณากรอกชื่อผู้สั่งซื้อ")
    else:
        st.success("รับออเดอร์เรียบร้อยแล้ว! ร้านค้าจะติดต่อกลับเพื่อยืนยันคิวส่งเค้ก")

        st.subheader("📝 สรุปรายละเอียดออเดอร์")
        st.write("**ชื่อผู้สั่งซื้อ:**", name)
        st.write("**ขนาดเค้ก:**", cake_size)
        st.write("**รสชาติ:**", cake_flavor)
        st.write("**ข้อความบนเค้ก:**", cake_text if cake_text else "-(ไม่ได้ระบุ)-")
        st.write("**เทียนวันเกิด:**", "รับ" if add_candles else "ไม่รับ")
        st.write("**จำนวน:**", quantity, "ก้อน")
        st.success(f"**ยอดชำระเงินทั้งหมด: {total:,} บาท**")

st.caption("© Birthday Cake Bakery Online")
