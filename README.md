# Sistema de Recomendação de Produtos com Machine Learning

Este projeto é uma simulação de um e-commerce simples, desenvolvido como um estudo para aplicar e entender conceitos de Machine Learning, como a criação de um sistema de recomendação de produtos. Foi utilizado IA para entendimento de alguns conceitos mais complexos, criação de produtos e criação do estilo da página.

## Como Funciona

O sistema de recomendação utiliza uma lógica de **Filtragem Baseada em Conteúdo (Content-Based Filtering)**. A ideia por trás dele é: "Se você gostou de um produto, provavelmente gostará de produtos parecidos com ele."

O processo acontece em 3 fases principais:

1.  **O sistema aprende sobre cada produto:**
    *   O sistema analisa as características de cada produto (nome, descrição e categoria) e converte em um formato numérico (vetores) usando a técnica **TF-IDF** (`TfidfVectorizer`). Isso cria meio que um "CPF" único para cada item.

2.  **O sistema calcula o quão parecidos são os produtos:**
    *   Com o "CPF" de cada produto, o sistema usa a **Similaridade de Cosseno (Cosine Similarity)** para calcular o quão parecidos os produtos são. O resultado é uma matriz que dá uma nota de 0 a 1 para a similaridade entre cada par de produtos.

3.  **O sistema faz a recomendação em tempo real:**
    *   Quando um usuário clica em um produto ou o adiciona no carrinho, o sistema identifica esse produto e consulta a matriz de similaridade para encontrar os 5 produtos com as maiores notas.
    *   Esses 5 produtos mais similares são, então, exibidos como recomendação.

## Tecnologias Utilizadas

*   **Backend:** Python, Flask
*   **Machine Learning:** Scikit-learn
*   **Frontend:** HTML, CSS, JavaScript
*   **Banco de Dados:** SQLite

## Como Executar o Projeto

1.  **Instale as dependências:**
    ```bash
    pip install Flask scikit-learn
    ```

2.  **Execute o backend:**
    ```bash
    python app.py
    ```
    O servidor iniciará em `http://127.0.0.1:5000` acesse e veja a aplicação.

## Fontes e Documentação

Fontes que foram consultadas (faltam alguns artigos do stackOverflow sobre tracking):

*   **Scikit-learn:**
    *   [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
    *   [Cosine Similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html)
*   **Conceitos de Machine Learning:**
    *   [Filtragem Baseada em Conteúdo (Google Developers)](https://developers.google.com/machine-learning/recommendation/content-based/basics)
*   **Flask:**
    *   [Documentação do Flask](https://flask.palletsprojects.com/)
