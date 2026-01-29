import streamlit as st

# --- 1. ตั้งค่าหน้าเว็บ ---
st.set_page_config(page_title="Money App with Auth", layout="centered")

# --- 2. ฐานข้อมูลผู้ใช้จำลอง (Session State) ---
if 'users_db' not in st.session_state:
    st.session_state.users_db = {"admin": "1234"} # มีคนแรกไว้ทดสอบ
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.current_user = ""

# --- 3. หน้า Login / Sign up ---
if not st.session_state.logged_in:
    st.title("🛡️ ระบบจัดการการเงินส่วนบุคคล")
    tab1, tab2 = st.tabs(["เข้าสู่ระบบ (Login)", "สมัครสมาชิก (Sign up)"])
    
    with tab1:
        u_in = st.text_input("Username", key="l_user")
        p_in = st.text_input("Password", type="password", key="l_pass")
        if st.button("เข้าสู่ระบบ"):
            if u_in in st.session_state.users_db and st.session_state.users_db[u_in] == p_in:
                st.session_state.logged_in = True
                st.session_state.current_user = u_in
                st.rerun()
            else:
                st.error("Username หรือ Password ผิด")
                
    with tab2:
        new_u = st.text_input("ตั้งชื่อผู้ใช้", key="s_user")
        new_p = st.text_input("ตั้งรหัสผ่าน", type="password", key="s_pass")
        conf_p = st.text_input("ยืนยันรหัสผ่าน", type="password", key="s_conf")
        if st.button("สมัครสมาชิก"):
            if new_u in st.session_state.users_db:
                st.warning("ชื่อนี้มีคนใช้แล้ว")
            elif new_p != conf_p:
                st.error("รหัสผ่านไม่ตรงกัน")
            elif new_u and new_p:
                st.session_state.users_db[new_u] = new_p
                st.success("สมัครสำเร็จ! กลับไปที่หน้า Login ได้เลย")

# --- 4. ส่วนโปรแกรมเดิม (จะทำงานเมื่อ Login แล้วเท่านั้น) ---
else:
    # เมนู Logout ใน Sidebar
    st.sidebar.title(f"สวัสดีคุณ {st.session_state.current_user}")
    if st.sidebar.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()

    # --- โค้ดเดิมของน้องเริ่มตรงนี้ ---
    st.title("💰 โปรแกรมบันทึกรายรับ-รายจ่าย")

    if 'balance' not in st.session_state:
        st.session_state.balance = 0
        st.session_state.total_income = 0
        st.session_state.total_expense = 0

    # ส่วน Sidebar รับข้อมูล
    st.sidebar.header("📝 เพิ่มรายการใหม่")
    type_selection = st.sidebar.selectbox("ประเภทรายการ", ["รายรับ (+)", "รายจ่าย (-)"])
    amount = st.sidebar.number_input("จำนวนเงิน (บาท)", min_value=0.0, step=100.0)

    if st.sidebar.button("บันทึกข้อมูล"):
        if amount > 0:
            if type_selection == "รายรับ (+)":
                st.session_state.balance += amount
                st.session_state.total_income += amount
                st.success(f"บันทึกรายรับเรียบร้อย!")
            else:
                if amount > st.session_state.balance:
                    st.error("❌ ยอดเงินไม่พอจ่าย!")
                else:
                    st.session_state.balance -= amount
                    st.session_state.total_expense += amount
                    st.success(f"บันทึกรายจ่ายเรียบร้อย!")
    
    # แสดงผลตัวเลข
    col1, col2, col3 = st.columns(3)
    col1.metric("คงเหลือ", f"{st.session_state.balance:,.2f} ฿")
    col2.metric("รายรับสะสม", f"{st.session_state.total_income:,.2f} ฿")
    col3.metric("รายจ่ายสะสม", f"{st.session_state.total_expense:,.2f} ฿")

    st.divider()
    
    # วิเคราะห์
    if st.session_state.total_income > 0:
        usage = (st.session_state.total_expense / st.session_state.total_income) * 100
        st.write(f"ใช้เงินไปแล้ว: **{usage:.2f}%**")
        st.progress(min(usage/100, 1.0))
       
