import streamlit as st
import requests

# Sayfa Ayarları
st.set_page_config(page_title="InsightSQL", page_icon="📊", layout="centered")

st.title("📊 InsightSQL - Akıllı Veri Asistanı")
st.markdown("""
    Veritabanınıza doğal dille sorular sorun, AI sizin yerinize SQL yazsın ve cevaplasın. 
    *(Not: Bu sistem salt-okunur (read-only) güvenlik katmanına sahiptir, verilerinizi silemez.)*
""")


with st.sidebar:
    st.header("Hızlı Sorular")
    st.info("💡 En çok satış yapan müşteri kim?")
    st.info("💡 Stokta 15'ten az kalan ürünleri listele.")
    st.info("💡 Hangi şehirden kaç müşterimiz var?")
    st.divider()
    st.caption("Developed by Berk Suran")


query = st.text_input("Verileriniz hakkında ne öğrenmek istersiniz?", placeholder="Örn: Toplam kaç müşterimiz var?")


if st.button("Soruyu Yanıtla", type="primary"):
    if query:
        with st.spinner("Veritabanı analiz ediliyor ve SQL yazılıyor..."):
            try:
                
                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"prompt": query}
                )
                
                if response.status_code == 200:
                    answer = response.json()["answer"]
                    st.success("İşlem Başarılı!")
                    st.write("### 🤖 Yanıt:")
                    st.info(answer)
                else:
                    st.error("Sunucudan bir hata döndü. Backend'in çalıştığına emin olun.")
            except Exception as e:
                st.error(f"Bağlantı hatası: {e}")
    else:
        st.warning("Lütfen bir soru girin!")