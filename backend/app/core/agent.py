import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent
from app.core.prompts import SQL_AGENT_SYSTEM_MESSAGE


load_dotenv()

def get_sql_agent():
    
    db = SQLDatabase.from_uri(os.getenv("DATABASE_URL"))
    

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
 
    
    agent_executor = create_sql_agent(
        llm,
        db=db,
        agent_type="openai-tools",
        verbose=True,
        extra_prompt_messages=[("system", SQL_AGENT_SYSTEM_MESSAGE)]
    )
    
    return agent_executor