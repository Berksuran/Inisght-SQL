from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.core.agent import get_sql_agent

app = FastAPI(title="InsightSQL API")

# İstek modeli
class QueryRequest(BaseModel):
    prompt: str

# Ajanı uygulama ayağa kalkarken bir kez başlatıyoruz (Performans için)
agent = get_sql_agent()

@app.get("/")
def health_check():
    return {"status": "InsightSQL API çalışıyor"}

@app.post("/ask")
async def ask_question(request: QueryRequest):
    try:
        # Ajanı çalıştır
        response = agent.invoke({"input": request.prompt})
        
        return {
            "answer": response["output"]
        }
    except Exception as e:
        print(f"Hata: {str(e)}")
        raise HTTPException(status_code=500, detail="Bir hata oluştu, lütfen logları kontrol edin.")