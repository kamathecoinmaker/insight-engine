from sentence_transformers import SentenceTransformer
class EmbeddingService:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.dimension = self.model.get_sentence_embedding_dimension()
    def embed(self, text): return self.model.encode(text).tolist()
    def embed_batch(self, texts): return self.model.encode(texts).tolist()
