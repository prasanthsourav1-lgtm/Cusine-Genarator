import os
#from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel

load_dotenv()

#print("GROQ_KEY:",os.getenv("GROQ_API_KEY"))

class Menu(BaseModel):
    name:str
    price: str
    ingredients: List[str]

class ResturantOut(BaseModel):
    cuisine: str
    res_name: str
    menu: List[Menu]

llm = ChatGoogleGenerativeAI(
   #model="meta-llama/llama-4-maverick-17b-128e-instruct" ,
    model="gemini-3-flash-preview",
    temperature=0.6,
    api_key=os.getenv("OPENAI_API_KEY"),
    )

struc_llm=llm.with_structured_output(ResturantOut)

def gen_res(cuisine,prompt_temp):
    prompt=prompt_temp.format(cuisine=cuisine)
    response=struc_llm.invoke(prompt)
    return response
