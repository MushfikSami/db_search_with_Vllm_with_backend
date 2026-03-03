from langchain_openai import ChatOpenAI
import sqlite3 
from fastapi import FastAPI
from pydantic import BaseModel
import bentoml


openai_api_app=FastAPI()


class QueryRequest(BaseModel):
    query: str
    prompt: str 


class SQLRequest(BaseModel):
    sql: str 
    db: str    

LOCAL_API_BASE = "http://localhost:5000/v1"
LOCAL_MODEL = "cpatonn/Qwen3-30B-A3B-Instruct-2507-AWQ-4bit"
vector_store = None 

llm=ChatOpenAI(
    base_url=LOCAL_API_BASE, 
    api_key="no_key", 
    model=LOCAL_MODEL)


@openai_api_app.post('/vllm_query')
def get_vllm_response(data: QueryRequest):
    
    messages=[
            {"role": "system", "content": "You are a helpful assistant for database queries."},
            {"role": "user", "content": f"{data.prompt}\n\nUser Query: {data.query}"}
        ]
    response=llm.invoke(messages)
    return {'response': response.content.strip()}




@openai_api_app.post('/db_query')
def read_sql_query(data:SQLRequest):
    conn=sqlite3.connect(data.db)
    cursor=conn.cursor()
    cursor.execute(data.sql)
    row=cursor.fetchall()
    conn.commit()
    conn.close()
    return {'response':row}  

@bentoml.asgi_app(openai_api_app)
@bentoml.service(name="vllm_sql_service")
class SqlService:
    @bentoml.api 
    def health(self):
        return 'Service is healthy'