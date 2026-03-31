from langchain_community.document_loaders import PyPdfLoader
from langchain_core.embeddings import OpenAIEmbeddings
from langchain_core.vectorstores import FAISS
from langchain_core.text_splitter import RecursiveCharacterTextSplitter


class DocumentProcessor():
    def __init__(self):
        self.chunk_size = 1000
        self.overlap = 200
        self.embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")
        self.vector_store = None
        self.loader = Loader()
    def load_documents(self, file_path):
        if file_path.endswith(".pdf"):
             return self.loader.load_pdf(file_path)
        else:
            raise ValueError("Unsupported file type")
    def process_documents(self, file_path):
        # load documents
        documents = self.load_documents(file_path)
        #split documents into chunks
        splitter = RecursiveCharacterTextSplitter(chunk_size=self.chunk_size, chunk_overlap=self.overlap)
        chunks = splitter.split_documents(documents)
        self.add_to_vector_store(chunks)

    def add_to_vector_store(self, documents):
        self.vector_store = FAISS.from_documents(documents, self.embedding_model)
    def retrieve(self, query):
        if self.vector_store:
            return self.vector_store.similarity_search(query, k=5)
        return []
    def clear_vector_store(self):
        self.vector_store = None


class Loader():
    def load_pdf(self, file_path: str):
        documents = PyPdfLoader(file_path).load()
        return documents
    

        