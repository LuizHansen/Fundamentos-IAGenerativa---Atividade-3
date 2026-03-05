from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class SimpleRetriever:

    def __init__(self, documentos):

        self.documentos = documentos
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.doc_vectors = self.model.encode(
            documentos,
            convert_to_numpy=True
        )

    def retrieve(self, query, top_k=3):

        query_vector = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        similarities = cosine_similarity(
            query_vector,
            self.doc_vectors
        )[0]

        top_indices = similarities.argsort()[-top_k:][::-1]

        return [self.documentos[i] for i in top_indices]
