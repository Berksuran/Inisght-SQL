# 📊 InsightSQL: End-to-End AI Database Agent

InsightSQL, kullanıcıların doğal dil kullanarak (Türkçe) ilişkisel veritabanlarını sorgulamasına olanak tanıyan, yapay zeka destekli bir veri analizi asistanıdır. LangChain, FastAPI ve Streamlit kullanılarak uçtan uca (end-to-end) tasarlanmıştır.

## 🚀 Özellikler
* **Doğal Dilden SQL'e (Text-to-SQL):** Karmaşık veritabanı şemalarını anlar ve GPT-4o-mini kullanarak optimize edilmiş SQL sorguları üretir.
* **Güvenlik İlkeli (Read-Only Guardrails):** Veritabanı seviyesinde `ai_reader` rolü ile kısıtlandırılmıştır. Yapay zeka hiçbir koşulda verileri silemez, değiştiremez veya manipüle edemez (No UPDATE, DELETE, DROP).
* **Otonom Hata Düzeltme:** LangChain SQL Toolkit sayesinde, yazdığı SQL'de hata çıkarsa hatayı analiz edip sorguyu kendi kendine düzeltir.
* **Modern Mimari:** API katmanı için FastAPI, kullanıcı arayüzü için Streamlit ve kapsayıcılaştırma için Docker kullanılmıştır.

## 🛠️ Kullanılan Teknolojiler
* **AI & LLM:** LangChain, OpenAI (gpt-4o-mini)
* **Backend:** Python, FastAPI, Uvicorn
* **Frontend:** Streamlit
* **Database:** PostgreSQL (Dockerized)

## ⚙️ Kurulum ve Çalıştırma
1. Depoyu klonlayın ve klasöre girin.
2. `.env.example` dosyasını baz alarak kendi `.env` dosyanızı oluşturun.
3. Veritabanını ayağa kaldırın: `docker-compose up -d`
4. Sanal ortamı aktif edip kütüphaneleri kurun: `pip install -r requirements.txt`
5. Backend'i başlatın: `uvicorn app.main:app --reload`
6. Frontend'i başlatın: `streamlit run frontend/app.py`