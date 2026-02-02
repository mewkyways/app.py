# ติดตั้ง Library ที่จำเป็น (ต้องมีเครื่องหมาย ! นำหน้าใน Colab)
!pip install streamlit -q

# เขียนไฟล์ app.py ลงในเครื่องจำลองของ Google
with open('app.py', 'w') as f:
    f.write("""
import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Dashboard 🚀")
st.write("ถ้าคุณเห็นข้อความนี้ แสดงว่าคุณเขียน Dashboard ได้แล้ว!")

data = pd.DataFrame(np.random.randn(20, 3), columns=['A', 'B', 'C'])
st.line_chart(data)
    """)

# คำสั่งเปิดหน้าเว็บออกมาดู (เฉพาะใน Colab)
!npx localtunnel --port 8501
