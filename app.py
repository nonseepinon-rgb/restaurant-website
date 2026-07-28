import streamlit as st

# 1. ตั้งค่าหน้าเว็บ (ชื่อแท็บ และ ไอคอน)
st.set_page_config(
    page_title="ร้านอาหารอร่อยเลิศ | Aroy Lert Restaurant",
    page_icon="🍽️",
    layout="centered"
)

# 2. Hero Section (ส่วนหัวและภาพแบนเนอร์)
st.title("🍽️ ร้านอาหารอร่อยเลิศ")
st.caption("สัมผัสรสชาติอาหารไทยแท้และฟิวชั่น บรรยากาศสุดอบอุ่น")

# ภาพแบนเนอร์หน้าร้าน
st.image("https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1200&q=80",
         use_container_width=True)

st.markdown("---")

# 3. เมนูไฮไลท์ (Highlight Menu)
st.header("✨ เมนูแนะนำประจำร้าน")

col1, col2 = st.columns(2)

with col1:
    st.image("https://images.unsplash.com/photo-1559847844-5315695dadae?auto=format&fit=crop&w=600&q=80")
    st.subheader("ต้มยำกุ้งแม่น้ำ")
    st.write("ซุปต้มยำเข้มข้น กุ้งแม่น้ำตัวโตสดใหม่")
    st.markdown("**ราคา 250 บาท**")

with col2:
    st.image("https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=600&q=80")
    st.subheader("สเต๊กเนื้อวากิว")
    st.write("เนื้อวากิวนุ่มลิ้น ย่างด้วยซอสสูตรพิเศษ")
    st.markdown("**ราคา 450 บาท**")

st.markdown("---")

# 4. ฟอร์มจองโต๊ะออนไลน์
st.header("📅 จองโต๊ะล่วงหน้า")

with st.form("restaurant_booking"):
    name = st.text_input("ชื่อ-นามสกุล ผู้จอง")
    phone = st.text_input("เบอร์โทรศัพท์")

    col_date, col_time, col_guests = st.columns(3)
    with col_date:
        booking_date = st.date_input("วันที่")
    with col_time:
        booking_time = st.time_input("เวลา")
    with col_guests:
        guests = st.number_input("จำนวน (ท่าน)", min_value=1, max_value=20, value=2)

    special_request = st.text_area("หมายเหตุเพิ่มเติม (เช่น โต๊ะริมหน้าต่าง)")

    submit = st.form_submit_button("ส่งข้อมูลการจอง")

if submit:
    if not name or not phone:
        st.error("⚠️ กรุณากรอกชื่อและเบอร์โทรศัพท์ให้ครบถ้วนครับ")
    else:
        st.success(
            f"🎉 ขอบคุณครับคุณ **{name}** ทางร้านได้รับข้อมูลการจองสำหรับ **{guests} ท่าน** ในวันที่ **{booking_date}** เวลา **{booking_time}** เรียบร้อยแล้ว!")
        st.info("📞 เจ้าหน้าที่จะโทรยืนยันการจองผ่านเบอร์โทรศัพท์อีกครั้งครับ")

st.markdown("---")

# 5. ข้อมูลติดต่อและที่ตั้งร้าน
st.header("📍 ข้อมูลติดต่อ & ที่ตั้งร้าน")
st.write("🏠 **ที่อยู่:** 123 ถนนสุขุมวิท แขวงคลองเตย เขตคลองเตย กรุงเทพมหานคร")
st.write("⏰ **เวลาเปิด-ปิด:** 10:00 น. - 22:00 น. (เปิดให้บริการทุกวัน)")
st.write("📞 **โทรศัพท์:** 081-234-5678")