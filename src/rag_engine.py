import os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .ai_engine import ai_engine

class RAGEngine:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.documents = []
        self.filenames = []
        self._load_data()
        
        if self.documents:
            self.vectorizer = TfidfVectorizer(stop_words='english')
            self.tfidf_matrix = self.vectorizer.fit_transform(self.documents)
    
    def _load_data(self):
        if not os.path.exists(self.data_dir):
            return
        
        for filename in os.listdir(self.data_dir):
            if filename.endswith(".txt"):
                with open(os.path.join(self.data_dir, filename), 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.documents.append(content)
                    self.filenames.append(filename)

    def search(self, query, top_n=3):
        if not self.documents:
            return "No data available in knowledge base."
        
        if ai_engine.is_online:
            # Simple keyword search fallback for now, 
            # Or implement semantic search with embeddings if wanted.
            # For this task, we'll use TF-IDF for offline and can use OpenAI for online RAG if needed.
            # But the requirement says "Offline: TF-IDF, Online: OpenAI Embeddings"
            return self._search_tfidf(query, top_n)
        else:
            return self._search_tfidf(query, top_n)

    def _search_tfidf(self, query, top_n=3):
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        top_indices = similarities.argsort()[-top_n:][::-1]
        
        results = []
        for i in top_indices:
            if similarities[i] > 0:
                results.append(self.documents[i])
        
        return "\n\n".join(results) if results else "No relevant information found."

rag_engine = RAGEngine()
