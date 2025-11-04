from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ModeloRecomendacao:
    def __init__(self, produtos):
        self.produtos = produtos
        self.ids_produtos = list(produtos.keys())
        self.caracteristicas_produtos = [f"{p['nome']} {p['descricao']} {p['categoria']}" for p in produtos.values()]
        
        self.vetorizador_tfidf = TfidfVectorizer(stop_words=None)
        self.matriz_tfidf = self.vetorizador_tfidf.fit_transform(self.caracteristicas_produtos)
        
        self.similaridade_cosseno = cosine_similarity(self.matriz_tfidf, self.matriz_tfidf)

    def recomendar(self, id_produto, num_recomendacoes=5):
        if id_produto not in self.ids_produtos:
            return []

        idx_produto = self.ids_produtos.index(id_produto)
        pontuacoes_similaridade = list(enumerate(self.similaridade_cosseno[idx_produto]))
        pontuacoes_similaridade = sorted(pontuacoes_similaridade, key=lambda x: x[1], reverse=True)
        print(f"Pontuações de similaridade para o produto {id_produto}: {pontuacoes_similaridade[:10]}")

        # Pega as pontuações dos produtos mais similares
        pontuacoes_similaridade = pontuacoes_similaridade[1:num_recomendacoes+1]

        # Pega os índices dos produtos
        indices_produtos = [i[0] for i in pontuacoes_similaridade]

        # Retorna os produtos mais similares
        produtos_recomendados = []
        for i in indices_produtos:
            id_produto_rec = self.ids_produtos[i]
            produtos_recomendados.append({
                "id": id_produto_rec,
                "nome": self.produtos[id_produto_rec]["nome"]
            })
        print(f"Produtos recomendados: {produtos_recomendados}")
        return produtos_recomendados
