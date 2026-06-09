# app.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# 1. Veb-sayt sahifasi sozlamalari
st.set_page_config(
    page_title="Ijtimoiy Tahlil Tizimi",
    page_icon="📊",
    layout="wide"
)

# Tizim me'yoriy o'zgaruvchilari
MIN_CONSUMPTION = 620000  # Minimal iste'mol xarajatlari (so'm)
PASSING_SCORE = 50

# Veb-sayt sarlavhasi
st.title("🏛️ Ijtimoiy Yordam Olishga Nomzodlarni Aniqlash Bo'yicha Elektron Tahlil Tizimi")
st.markdown("---")

# Sahifani ikkita ustunga bo'lamiz (Chap tomon: Ma'lumot kiritish, O'ng tomon: Tahlil va Grafik)
col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 Nomzodning Shaxsiy va Iqtisodiy Ko'rsatkichlari")
    
    # Ma'lumot kiritish maydonlari (Frontend elementlari)
    fullname = st.text_input("Nomzod F.I.O:", value="Eshmatov Toshmat")
    pinfl = st.text_input("JShShIR (PINFL - 14 xonali):", value="30101991234567", max_chars=14)
    
    sub_col1, sub_col2 = st.columns(2)
    with sub_col1:
        family_members = st.number_input("Oila a'zolari soni:", min_value=1, value=5, step=1)
        unemployed_count = st.number_input("Oiladagi ishsizlar soni:", min_value=0, value=1, step=1)
    with sub_col2:
        total_income = st.number_input("Oila umumiy daromadi (so'm):", min_value=0.0, value=2500000.0, step=50000.0)
        disabled_count = st.number_input("Nogironligi bor a'zolar soni:", min_value=0, value=1, step=1)
        
    minor_children = st.number_input("Voyaga yetmagan (18 yoshgacha) farzandlar soni:", min_value=0, value=3, step=1)
    
    # Kritik filtrlar (Checkbox)
    has_extra_property = st.checkbox("⚠️ Nomizda qo'shimcha ko'chmas mulk yoki qimmatbaho avtomobil mavjud")
    
    # Tugma
    submit_btn = st.button("🚀 Tizimli Elektron Tahlil Qilish", type="primary")

with col2:
    st.subheader("📊 Elektron Tahlil Natijasi va Skoring")
    
    if submit_btn:
        if not fullname or len(pinfl) != 14:
            st.error("Xatolik: Iltimos, ism-familyani to'liq kiriting va JShShIR 14 xonali ekanligini tekshiring!")
        else:
            # BACKEND MANTIQIY QISMI (BUSINESS LOGIC)
            income_per_capita = total_income / family_members
            
            # Ortiqcha mulk tekshiruvi (Kritik filtr)
            if has_extra_property:
                st.error("❌ YAKUNIY QAROR: RAD ETILDI")
                st.warning("Sabab: Nomzodning nomida qo'shimcha ko'chmas mulk yoki transport vositasi mavjudligi aniqlandi. Avtomatik rad etish tizimi ishladi.")
                
                # Bo'sh grafik ko'rsatish
                fig, ax = plt.subplots(figsize=(5, 3))
                ax.text(0.5, 0.5, "Mulk Filtri Tufayli\nSkoring To'xtatildi", ha='center', va='center', color='red', fontsize=12)
                ax.set_axis_off()
                st.pyplot(fig)
            else:
                # Ballarni hisoblash
                inc_score = 40 if income_per_capita < MIN_CONSUMPTION else 0
                dis_score = disabled_count * 25
                unemp_score = unemployed_count * 15
                min_score = minor_children * 10
                
                total_score = inc_score + dis_score + unemp_score + min_score
                
                # Natijani chiqarish
                st.info(f"👤 Nomzod: {fullname} | JShShIR: {pinfl}")
                st.metric(label="Jon boshiga to'g'ri keladigan oylik daromad", value=f"{int(income_per_capita):,} so'm")
                
                if total_score >= PASSING_SCORE:
                    st.success(f"✅ YAKUNIY QAROR: IJTIMOIY YORDAM TAYINLANSIN (To'plangan ball: {total_score})")
                    st.write(f"Nomzod ijtimoiy himoyaga muhtoj deb topildi. Ball mezonidan muvaffaqiyatli o'tdi ({total_score} >= {PASSING_SCORE}).")
                else:
                    st.error(f"❌ YAKUNIY QAROR: RAD ETILDI (To'plangan ball: {total_score})")
                    st.write(f"Nomzodning ijtimoiy ko'rsatkichlari yetarli emas. Yordam ajratish uchun minimal {PASSING_SCORE} ball talab etiladi.")
                
                # VIZUAL GRAFIK (RASM) QISMI
                st.markdown("#### Mezonlar bo'yicha ballar diagrammasi")
                
                categories = ["Daromad", "Nogironlik", "Ishsizlik", "Farzandlar"]
                scores = [inc_score, dis_score, unemp_score, min_score]
                colors = ["#4299e1", "#ed8936", "#48bb78", "#9f7aea"]
                
                fig, ax = plt.subplots(figsize=(6, 3))
                bars = ax.bar(categories, scores, color=colors)
                ax.set_ylabel("Ballar")
                ax.set_ylim(0, max(scores) + 15 if max(scores) > 0 else 50)
                
                # Ustunlar ustiga raqamlarni yozish
                for bar in bars:
                    height = bar.get_height()
                    ax.annotate(f'{int(height)}',
                                xy=(bar.get_x() + bar.get_width() / 2, height),
                                xytext=(0, 3),  
                                textcoords="offset points",
                                ha='center', va='bottom', fontweight='bold')
                
                # Grafikni veb-saytga chiqarish
                st.pyplot(fig)
    else:
        st.write("Chap tomondagi formani to'ldiring va 'Tizimli Elektron Tahlil Qilish' tugmasini bosing.")