from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import HumanMessagePromptTemplate
from langchain_core.prompts import SystemMessagePromptTemplate
from langchain.community.loader import PyPdfLoader
import os

class loader():
    def load_pdf(self, file_path: str):
        documents = PyPdfLoader(file_path).load()
        return documents
    
class retriever():
    def __init__(self):
        self.vecotor_store = None
    def add_to_vector_store(self, documents):
        # Code to add documents to vector store
        pass
    def retrieve(self, query):
        # Code to retrieve relevant documents based on query
        pass
    def clear_vector_store(self):
        # Code to clear the vector store
        pass

class chatbot():
    def __init__(self):
        self.chat_history = []
        self.prompt_template = ChatPromptTemplate.from_messages([
            SystemMessagePromptTemplate.from_template("You are a helpful assistant."),
            HumanMessagePromptTemplate.from_template("{input}")
        ])
    def generate_response(self, user_input):
        # Code to generate response based on user input and chat history
        pass
    def add_to_chat_history(self, user_input, response):
        self.chat_history.append({"user": user_input, "assistant": response})
    def clear_chat_history(self):
        self.chat_history = []



