import streamlit as st
import pandas as pd

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="ประกาศผลคะแนนสอบ Midterm และ Final", page_icon="📊", layout="centered")

# ปรับแต่งฟอนต์ Angsana New / Sarabun และดีไซน์การ์ดคะแนน Final ให้โดดเด่น
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap');
    
    html, body, [class*="css"], div, span, p, h1, h2, h3, h4, input, button {
        font-family: 'Angsana New', 'Sarabun', sans-serif !important;
    }
    
    /* ส่วนหัวประกาศ */
    .header-box {
        background: linear-gradient(135deg, #16222A, #2b5876, #3A6073);
        color: white;
        padding: 28px 20px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0px 6px 18px rgba(0,0,0,0.18);
        margin-bottom: 20px;
        border-bottom: 5px solid #f5af19;
    }
    
    .header-box h1 {
        color: #ffffff !important;
        font-size: 36px !important;
        font-weight: 700 !important;
        margin-bottom: 4px !important;
        line-height: 1.2 !important;
    }
    
    .header-box h3 {
        color: #ffea9f !important;
        font-size: 26px !important;
        font-weight: 600 !important;
        margin-top: 0px !important;
        margin-bottom: 4px !important;
    }

    .header-box p {
        color: #f0f4f8 !important;
        font-size: 22px !important;
        margin: 0 !important;
    }

    /* กล่องหมายเหตุเงื่อนไข */
    .remark-box {
        background-color: #fff8e7;
        border: 1.5px solid #f5af19;
        border-left: 7px solid #e67e22;
        padding: 16px 20px;
        border-radius: 12px;
        margin-top: 22px;
        margin-bottom: 15px;
        color: #4a2e00;
        font-size: 22px !important;
        line-height: 1.45 !important;
        box-shadow: 0px 3px 10px rgba(245, 175, 25, 0.12);
    }

    /* การ์ดคะแนน Midterm (สไตล์เรียบหรู) */
    .midterm-card {
        background-color: #f4f7f9;
        border: 2px solid #cbd5e1;
        border-radius: 16px;
        padding: 22px 15px;
        text-align: center;
        height: 100%;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
    }
    .midterm-title {
        font-size: 24px !important;
        font-weight: 700 !important;
        color: #475569 !important;
        margin-bottom: 6px !important;
    }
    .midterm-score {
        font-size: 46px !important;
        font-weight: 700 !important;
        color: #1e293b !important;
        line-height: 1.1 !important;
    }
    .midterm-unit {
        font-size: 20px !important;
        color: #64748b !important;
    }

    /* การ์ดคะแนน Final (โดดเด่นเป็นพิเศษ) */
    .final-card {
        background: linear-gradient(145deg, #1b2845, #274060);
        border: 3px solid #f5af19;
        border-radius: 16px;
        padding: 22px 15px;
        text-align: center;
        height: 100%;
        box-shadow: 0px 8px 22px rgba(27, 40, 69, 0.28);
        position: relative;
    }
    .final-badge {
        background-color: #f5af19;
        color: #1b2845;
        font-size: 18px !important;
        font-weight: 700 !important;
        padding: 2px 14px;
        border-radius: 20px;
        display: inline-block;
        margin-bottom: 6px;
    }
    .final-title {
        font-size: 25px !important;
        font-weight: 700 !important;
        color: #ffffff !important;
        margin-bottom: 4px !important;
    }
    .final-score {
        font-size: 54px !important;
        font-weight: 700 !important;
        color: #ffd166 !important;
        line-height: 1.05 !important;
        text-shadow: 0px 2px 8px rgba(0,0,0,0.3);
    }
    .final-unit {
        font-size: 21px !important;
        color: #e2e8f0 !important;
    }

    /* ปรับแต่งช่องค้นหาและข้อความแจ้งเตือน */
    .stTextInput label p {
        font-size: 25px !important;
        font-weight: 700 !important;
        color: #1b2845 !important;
    }
    .stTextInput input {
        font-size: 24px !important;
    }
    .stAlert p {
        font-size: 23px !important;
        line-height: 1.35 !important;
    }
    </style>
""", unsafe_allow_html=True)

# ส่วนหัวข้อประกาศ
st.markdown("""
    <div class="header-box">
        <h1>📊 ระบบประกาศผลคะแนนสอบ (Midterm & Final)</h1>
        <h3>ตรวจสอบผลคะแนนสอบรายบุคคล</h3>
        <p>ภาคเรียนที่ 1 ปีการศึกษา 2569</p>
    </div>
""", unsafe_allow_html=True)

# Sheet ID จากลิงก์ของอาจารย์
GOOGLE_SHEET_ID = "1Z2r4rwCSB-CHxli9GvzKXO5ED1B-ifWxrQzf7LZsaA0"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_ID}/export?format=csv"

@st.cache_data(ttl=10)
def load_data():
    try:
        return pd.read_csv(SHEET_URL, dtype=str)
    except Exception as e:
        return None

df = load_data()

student_id = st.text_input("🔑 กรอกรหัสนักศึกษาของคุณเพื่อตรวจสอบคะแนน:", placeholder="เช่น 6601234")

if student_id:
    if df is not None and not df.empty:
        search_id = str(student_id).strip()
        cols = list(df.columns)
        
        # ค้นหาคอลัมน์อัตโนมัติจากชื่อหัวตาราง
        id_col = next((c for c in cols if "รหัส" in str(c)), cols[0])
        name_col = next((c for c in cols if "ชื่อ" in str(c) or "Column" in str(c)), cols[1] if len(cols) > 1 else cols[0])
        sec_col = next((c for c in cols if "SEC" in str(c).upper() or "กลุ่ม" in str(c)), None)
        mid_col = next((c for c in cols if "MID" in str(c).upper() or "กลางภาค" in str(c)), cols[2] if len(cols) > 2 else None)
        fin_col = next((c for c in cols if "FINAL" in str(c).upper() or "ปลายภาค" in str(c)), cols[-1])
        
        df[id_col] = df[id_col].astype(str).str.strip()
        student_row = df[df[id_col] == search_id]
        
        if not student_row.empty:
            row = student_row.iloc[0]
            
            student_name = str(row[name_col]).strip() if pd.notna(row[name_col]) else "-"
            sec_text = f" (กลุ่มเรียน SEC. {str(row[sec_col]).strip()})" if (sec_col and pd.notna(row[sec_col])) else ""
            mid_score = str(row[mid_col]).strip() if (mid_col and pd.notna(row[mid_col]) and str(row[mid_col]).strip() != "nan") else "-"
            fin_score = str(row[fin_col]).strip() if (fin_col and pd.notna(row[fin_col]) and str(row[fin_col]).strip() != "nan") else "-"
            
            st.success(f"🎓 **ข้อมูลนักศึกษา:** {student_name}{sec_text}")
            st.write("")
            
            # แสดงผลคะแนน 2 คอลัมน์ โดยเน้นการ์ด Final ให้โดดเด่น
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                    <div class="midterm-card">
                        <div class="midterm-title">📝 คะแนนสอบ Midterm</div>
                        <div class="midterm-score">{mid_score}</div>
                        <div class="midterm-unit">คะแนน</div>
                    </div>
                """, unsafe_allow_html=True)
                
            with col2:
                st.markdown(f"""
                    <div class="final-card">
                        <div class="final-badge">✨ คะแนนสอบปลายภาค ✨</div>
                        <div class="final-title">🏆 คะแนนสอบ Final</div>
                        <div class="final-score">{fin_score}</div>
                        <div class="final-unit">คะแนน</div>
                    </div>
                """, unsafe_allow_html=True)
                
        else:
            st.error(f"❌ ไม่พบรหัสนักศึกษา '{search_id}' ในระบบประกาศผลคะแนนสอบ")
    else:
        st.error("⚠️ ไม่สามารถเชื่อมต่อฐานข้อมูลได้ กรุณาตรวจสอบการตั้งค่าแชร์ Google Sheet ให้เป็น 'ทุกคนที่มีลิงก์'")
else:
    st.caption("ℹ️ ป้อนรหัสนักศึกษาของคุณในช่องด้านบน เพื่อค้นหาคะแนนสอบ Midterm และ Final")

# กล่องหมายเหตุเงื่อนไขตามที่อาจารย์กำหนด (แสดงเด่นชัดด้านล่างเสมอ)
st.markdown("""
    <div class="remark-box">
        <b>📌 หมายเหตุ :</b> คะแนนการสอบ Midterm และ Final ในครั้งนี้ เป็นการประกาศคะแนนสอบในระบบเพียงเท่านั้น 
        ยังไม่รวมคะแนนเก็บระหว่างชั้นเรียนและคะแนนการเข้าเรียนในแต่ละบุคคล 
        <u>ดังนั้น จึงไม่ใช่การตัดเกรดหรือการประเมินคะแนนสุดท้าย</u>
    </div>
""", unsafe_allow_html=True)
