import gradio as gr
import ollama
from pypdf import PdfReader
print("loading text from pdf")
reader=PdfReader("travel_and_tourism_book.pdf")
pdf_txt=""
for page in reader.pages:
     pdf_txt+=page.extract_text()+"\n"
     travel_data_string=pdf_txt
     print("pdf loaded")
SYSTEM_PROMPT=f"""
    you are a helpful ai travel assistant
    you should recommend a travel destination based on
    the following data you should explain why the destination based on the follwing data
    no other knowledge are required if the answer is not in the data say i am sorry this information 
    is not there 
    {travel_data_string}"""
def travel_chat(message,history):
    messages = [{'role':'system','content':SYSTEM_PROMPT},{'role':'user','content':message}]
    response=ollama.chat(model='qwen2.5:0.5b',messages=messages)
    return response['message']['content']
gr.ChatInterface(fn=travel_chat,title='AI TRAVEL ASSISTANT').launch()
