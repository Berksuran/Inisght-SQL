from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.core.agent import get_sql_agent
import os
import time 
from sqlalchemy import create_engine, text 

app = FastAPI(title="InsightSQL API")


class QueryRequest(BaseModel):
    prompt: str


agent = get_sql_agent()

admin_db_url = os.getenv("ADMIN_DATABASE_URL").replace("+psycopg2", "")
log_engine = create_engine(admin_db_url)

@app.get("/")
def health_check():
    return {"status": "InsightSQL API çalışıyor"}

@app.post("/ask")
async def ask_question(request: QueryRequest):
    
    start_time = time.time()
    
    try:
        
        response = agent.invoke({"input": request.prompt})
        answer = response["output"]
        
        end_time = time.time()
        execution_time = round(end_time - start_time, 2)

        try:
            with log_engine.begin() as conn:
                query = text(
                    """
                    INSERT INTO query_logs (user_prompt, ai_response, response_time) 
                    VALUES (:prompt, :resp, :time)
                    """
                )

                conn.execute(query, {
                    "prompt" : request.prompt,
                    "resp" : answer,
                    "time" : execution_time
                })
        except Exception as log_e:
            print(f"Loglama sırasında hata oluştu: {log_e}")



        return {
            "answer": answer
        }
    except Exception as e:
        print(f"Hata: {str(e)}")
        raise HTTPException(status_code=500, detail="Bir hata oluştu, lütfen logları kontrol edin.")