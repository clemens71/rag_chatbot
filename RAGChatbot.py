from Chatbot import Chatbot
from DocumentProcessor import DocumentProcessor

class RAGChatbot():
    def __init__(self):
        self.chatbot = Chatbot()
        self.document_processor = DocumentProcessor()
        
    def process_user_input(self, user_input):
        # Process user input, retrieve relevant documents, and generate response
        relevant_docs = self.document_processor.retrieve_relevant_documents(user_input)
        context = ""  
        for doc in relevant_docs:
            source = doc.metadata.get('source', 'unknown')
            content = doc.page_content
            context += f"Source: {source}\n{content}\n\n"
        response = self.chatbot.generate_response(user_input, context)
        return response.content
    
    def upload_document(self, file_path):
        self.document_processor.process_document(file_path)