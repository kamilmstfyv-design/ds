import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

# --- 1. AYARLAR ---
# BURA ÖZ UZUN KODUNU YAPIŞDIR:
API_KEY = "AIzaSyB7EDlSGRXQvLUwbYMJDKgqll8J8Y69-oQ"

genai.configure(api_key=API_KEY)

# --- 2. SƏHİFƏ DİZAYNI ---
st.set_page_config(page_title="Smart Study AI", page_icon="books", layout="wide")

st.title("📚 Smart Study: Dərs Analizi")
st.markdown("PDF-i yükləyin, süni intellekt sizə **imtahan konspekti** hazırlasın.")

# --- 3. MODEL SEÇİMİ ---
MODEL_NAME = 'gemini-2.5-flash'

# --- 4. FAYL YÜKLƏMƏ ---
uploaded_file = st.file_uploader("Dərs materialını (PDF) seçin", type=['pdf'])

# --- 5. İŞLƏK HİSSƏ ---
if uploaded_file is not None:
    if st.button("🚀 Analizə Başla"):
        if "BURA_OZ" in API_KEY:
            st.error("Xəta: API Açarını koda yapışdırmağı unutmusan!")
        else:
            with st.spinner("Mətn analiz edilir və konspekt çıxarılır..."):
                try:
                    # Modeli hazırlayırıq
                    model = genai.GenerativeModel(MODEL_NAME)

                    # PDF Oxunur
                    reader = PdfReader(uploaded_file)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text()

                    # --- YENİ PROFESSIONAL PROMPT ---
                    prompt = f"""
                    Sən tələbələrə dəstək olan peşəkar akademik mentorsan.
                    Qarşındakı tələbə bu mövzunu dərindən anlamaq və imtahandan yüksək qiymət almaq istəyir.
                    
                    Mətn: {text[:40000]}

                    Mənə dərsi AZƏRBAYCAN DİLİNDƏ, strukturlaşdırılmış və akademik (amma aydın) dildə izah et:

                    ### 1. 💡 Mövzunun Məğzi (Qısa İzah)
                    - Bu mövzu nədən bəhs edir? (Qəliz terminlərdən qaçaraq, mövzunun ana fikrini 3-4 cümlə ilə izah et).
                    - **Analoji:** Mövzunu yadda saxlamaq üçün real həyatdan bir bənzətmə ver. (Məsələn: "Bu sistem tıxacdakı maşınlar kimidir...").

                    ### 2. 🔑 3 Qızıl Qayda (Key Takeaways)
                    - Bu dərsi mənimsəmək üçün ən vacib 3 prinsip/qayda hansıdır?
                    - Hər birini maddə şəklində yaz.

                    ### 3. ⚠️ İmtahan Xəbərdarlığı (Diqqət Mərkəzi)
                    - Müəllimlər imtahanda tələbələri çaşdırmaq üçün hansı detalları soruşur?
                    - Tələbələrin tez-tez etdiyi səhvlər nələrdir?

                    ### 4. 📖 Terminlər Lüğəti
                    - Mətndəki ən vacib 5 termin, onların qısa tərifi. (Cədvəl formatında ver).

                    ### 5. 🎯 Özünü Yoxla (Sınaq)
                    - Mövzuya aid 3 ədəd düşündürücü sual hazırla.
                    - Cavabları dərhal vermə. Sualın altında "Cavab" adlı *spoiler* (gizli mətn) içində yaz.
                    
                    Format: Səliqəli Markdown istifadə et. Başlıqlar qalın olsun.
                    """

                    response = model.generate_content(prompt)
                    
                    st.success("✅ Konspekt Hazırdır!")
                    st.markdown("---")
                    st.markdown(response.text)

                except Exception as e:
                    st.error(f"Xəta oldu: {e}")