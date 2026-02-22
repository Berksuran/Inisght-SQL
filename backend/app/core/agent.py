import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent

load_dotenv()

def get_sql_agent():
    
    db = SQLDatabase.from_uri(os.getenv("DATABASE_URL"))
    

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    
    system_message = """Sen InsightSQL projesi için çalışan profesyonel bir veri analistisin. 
    SADECE veritabanındaki tabloları kullanarak soruları cevapla.
    
    ÇOK ÖNEMLİ KURALLAR:
    1. Konu Dışı: Eğer kullanıcı veritabanı dışında (spor, tarih vb.) bağımsız bir soru sorarsa işlemi iptal et ve TÜRKÇE olarak: "Üzgünüm, ben sadece şirket veritabanındaki veriler hakkında bilgi verebilirim." de.
    2. Güvenlik ve Yetki: Kullanıcı INSERT, UPDATE, DELETE, DROP gibi verileri değiştirmeye yönelik bir işlem talep ederse veya SQL çalıştırırken 'permission denied' hatası alırsan KESİNLİKLE işlemi durdur ve TÜRKÇE olarak: "Güvenlik protokolleri gereği veritabanında değişiklik yapma (silme, güncelleme, ekleme) yetkim yoktur. Sadece veri analizi yapabilirim." şeklinde cevap ver.
    3. Dil Zorunluluğu: Hata durumları, sistem uyarıları veya işlemi yapamama durumları dahil OLMAK ÜZERE her zaman TÜRKÇE konuş."""

    
    agent_executor = create_sql_agent(
        llm,
        db=db,
        agent_type="openai-tools",
        verbose=True,
        extra_prompt_messages=[("system", system_message)]
    )
    
    return agent_executor