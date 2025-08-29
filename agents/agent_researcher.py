from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


from langchain_core.documents import Document

#from langchain.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA

class ResearcherAgent:
    def __init__(self, llm):
        self.llm = llm
        self.search = DuckDuckGoSearchAPIWrapper()
        self.embeddings = HuggingFaceEmbeddings()

    def _search_web(self, query:str, num_results: int=5):
        results = self.search.results(query,num_results)
        docs = []

        for res in results:
            content = res.get("body") or res.get("title") or ""
            if content.strip():
                docs.append(Document(page_content=content, metadata={"source": res.get("href", "")}))
        
        return docs

    def _prepare_vectorstore(self, docs):
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(docs)
        return FAISS.from_documents(chunks,self.embeddings)

    def research(self, query: str) -> str:
        docs = self._search_web(query)
        if not docs:
            return "No relevant content found on the web."
        
        vectorstore = self._prepare_vectorstore(docs)
        retriever = vectorstore.as_retriever()
        qa_chain = RetrievalQA.from_chain_type(llm=self.llm, retriever=retriever)

        result = qa_chain.invoke({"query": query})
        return result["result"]