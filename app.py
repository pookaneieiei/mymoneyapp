import streamlit as st

# --- ตั้งค่าหน้าเว็บ ---
st.set_page_config(page_title="บันทึกรายรับ-รายจ่าย", layout="centered")
st.title("💰 โปรแกรมบันทึกรายรับ-รายจ่ายส่วนตัว")

# --- ส่วนการเก็บข้อมูล (ใช้ Session State เพื่อให้ข้อมูลไม่หายเวลาหน้าเว็บ Refresh) ---
if 'balance' not in st.session_state:
    st.session_state.balance = 0
    st.session_state.total_income = 0
    st.session_state.total_expense = 0

# --- Sidebar: เมนูรับข้อมูล ---
st.sidebar.header("📝 เพิ่มรายการใหม่")
type_selection = st.sidebar.selectbox("ประเภทรายการ", ["รายรับ (+)", "รายจ่าย (-)"])
amount = st.sidebar.number_input("จำนวนเงิน (บาท)", min_value=0.0, step=100.0)
note = st.sidebar.text_input("หมายเหตุ (เช่น ค่าอาหาร, เงินเดือน)")

if st.sidebar.button("บันทึกข้อมูล"):
    if amount > 0:
        if type_selection == "รายรับ (+)":
            st.session_state.balance += amount
            st.session_state.total_income += amount
            st.success(f"บันทึกรายรับ {amount:,.2f} บาท เรียบร้อย!")
        else:
            if amount > st.session_state.balance:
                st.error("❌ ยอดเงินไม่พอจ่าย!")
            else:
                st.session_state.balance -= amount
                st.session_state.total_expense += amount
                st.success(f"บันทึกรายจ่าย {amount:,.2f} บาท เรียบร้อย!")
    else:
        st.warning("กรุณาระบุจำนวนเงินมากกว่า 0")

# --- ส่วนแสดงผลหน้าเว็บหลัก ---
col1, col2, col3 = st.columns(3)
col1.metric("ยอดเงินคงเหลือ", f"{st.session_state.balance:,.2f} ฿")
col2.metric("รายรับสะสม", f"{st.session_state.total_income:,.2f} ฿", delta_color="normal")
col3.metric("รายจ่ายสะสม", f"{st.session_state.total_expense:,.2f} ฿", delta="-")

st.divider()

# --- ส่วนวิเคราะห์พฤติกรรม (Logic เดิมของน้อง) ---
st.subheader("📊 วิเคราะห์พฤติกรรมการเงิน")
if st.session_state.total_income > 0:
    usage_percent = (st.session_state.total_expense / st.session_state.total_income) * 100
    st.write(f"คุณใช้เงินไปแล้ว **{usage_percent:.2f}%** ของรายรับทั้งหมด")
    
    # Progress Bar แสดงเปอร์เซ็นต์
    st.progress(min(usage_percent / 100, 1.0))

    if usage_percent > 80:
        st.error("⚠️ อันตราย: คุณใช้เงินเกิน 80% แล้ว!")
    elif usage_percent > 50:
        st.warning("🧐 เริ่มระวัง: คุณใช้เงินไปเกินครึ่งแล้ว")
    else:
        st.success("✅ เยี่ยมมาก: คุณมีการออมเงินที่ดี")
else:
    st.info("กรุณาเพิ่มข้อมูลรายรับเพื่อเริ่มการวิเคราะห์")