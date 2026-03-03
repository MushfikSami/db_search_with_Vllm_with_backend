import streamlit as st 
from db_search_with_Vllm_with_backend.frontend.prompt import prompt
import requests 

BACKEND_URL = "http://localhost:3000"


st.set_page_config(page_title="VLLM SQL Query App", page_icon="🗃️")
st.header("VLLM SQL Query App")
query=st.text_input("Enter your question about the students database:")
submit=st.button("Submit")


if submit and query:
    sql_query=requests.post(f'{BACKEND_URL}/vllm_query',json={"query": query, "prompt": prompt[0]}).json()['response']
    response=requests.post(f'{BACKEND_URL}/db_query',json={'sql':sql_query,'db':'../data/students.db'}).json()['response']
    st.write("SQL Query Generated:")
    st.code(sql_query, language="sql")
    st.write("Query Result:")
    for row in response:
        st.write(row)