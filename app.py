from flask import Flask, request, jsonify, render_template # Importa render_template
import database
from flask_cors import CORS
import numpy as np
from modelo import ModeloRecomendacao # SRP: Importa a classe de um módulo separado

app = Flask(__name__)
CORS(app)

# Base de dados de produtos
produtos = {
    # Eletrônicos
    "1": {"nome": "Smartphone Z", "descricao": "Smartphone com câmera de 108MP", "categoria": "Eletrônicos"},
    "2": {"nome": "Laptop Ultra", "descricao": "Laptop fino e leve para trabalho", "categoria": "Eletrônicos"},
    "3": {"nome": "Smart TV 8K", "descricao": "TV com resolução 8K e HDR", "categoria": "Eletrônicos"},
    "4": {"nome": "Fone de Ouvido Pro", "descricao": "Fone com cancelamento de ruído ativo", "categoria": "Eletrônicos"},
    "5": {"nome": "Câmera Mirrorless", "descricao": "Câmera compacta com lentes intercambiáveis", "categoria": "Eletrônicos"},
    "6": {"nome": "Smartwatch 2", "descricao": "Relógio inteligente com monitoramento de saúde", "categoria": "Eletrônicos"},
    "7": {"nome": "Tablet 11\"", "descricao": "Tablet com tela de alta resolução", "categoria": "Eletrônicos"},
    "8": {"nome": "Caixa de Som Bluetooth", "descricao": "Caixa de som portátil à prova d'água", "categoria": "Eletrônicos"},
    "9": {"nome": "Roteador Wi-Fi 6", "descricao": "Roteador de alta velocidade", "categoria": "Eletrônicos"},
    "10": {"nome": "Projetor Full HD", "descricao": "Projetor para home cinema", "categoria": "Eletrônicos"},
    "11": {"nome": "Mouse sem Fio", "descricao": "Mouse ergonômico para destros", "categoria": "Eletrônicos"},
    "12": {"nome": "Teclado Mecânico", "descricao": "Teclado para gamers", "categoria": "Eletrônicos"},
    "13": {"nome": "Monitor Gamer 27\"", "descricao": "Monitor com alta taxa de atualização", "categoria": "Eletrônicos"},
    "14": {"nome": "Webcam 4K", "descricao": "Webcam para streaming e videochamadas", "categoria": "Eletrônicos"},
    "15": {"nome": "HD Externo 2TB", "descricao": "Disco rígido portátil para backups", "categoria": "Eletrônicos"},

    # Roupas
    "16": {"nome": "Camiseta de Linho", "descricao": "Camiseta leve para o verão", "categoria": "Roupas"},
    "17": {"nome": "Calça Chino", "descricao": "Calça de sarja masculina", "categoria": "Roupas"},
    "18": {"nome": "Tênis de Couro", "descricao": "Tênis casual para o dia a dia", "categoria": "Roupas"},
    "19": {"nome": "Vestido Midi", "descricao": "Vestido elegante para ocasiões especiais", "categoria": "Roupas"},
    "20": {"nome": "Jaqueta Bomber", "descricao": "Jaqueta moderna e versátil", "categoria": "Roupas"},
    "21": {"nome": "Moletom com Capuz", "descricao": "Moletom de algodão flanelado", "categoria": "Roupas"},
    "22": {"nome": "Saia Plissada", "descricao": "Saia feminina de comprimento médio", "categoria": "Roupas"},
    "23": {"nome": "Bermuda Cargo", "descricao": "Bermuda com bolsos laterais", "categoria": "Roupas"},
    "24": {"nome": "Blusa de Seda", "descricao": "Blusa social feminina", "categoria": "Roupas"},
    "25": {"nome": "Sapato Social", "descricao": "Sapato de couro masculino", "categoria": "Roupas"},
    "26": {"nome": "Polo Listrada", "descricao": "Camisa polo com listras", "categoria": "Roupas"},
    "27": {"nome": "Legging Esportiva", "descricao": "Calça legging para academia", "categoria": "Roupas"},
    "28": {"nome": "Cardigan de Lã", "descricao": "Casaco de lã para o inverno", "categoria": "Roupas"},
    "29": {"nome": "Chapéu de Palha", "descricao": "Chapéu para praia", "categoria": "Roupas"},
    "30": {"nome": "Cinto de Couro", "descricao": "Cinto masculino de couro legítimo", "categoria": "Roupas"},

    # Livros
    "31": {"nome": "Sapiens: Uma Breve História da Humanidade", "descricao": "Livro de Yuval Noah Harari", "categoria": "Livros"},
    "32": {"nome": "1984", "descricao": "Livro de George Orwell", "categoria": "Livros"},
    "33": {"nome": "O Poder do Hábito", "descricao": "Livro de Charles Duhigg", "categoria": "Livros"},
    "34": {"nome": "A Revolução dos Bichos", "descricao": "Livro de George Orwell", "categoria": "Livros"},
    "35": {"nome": "O Sol é para Todos", "descricao": "Livro de Harper Lee", "categoria": "Livros"},
    "36": {"nome": "Cem Anos de Solidão", "descricao": "Livro de Gabriel García Márquez", "categoria": "Livros"},
    "37": {"nome": "O Pequeno Príncipe", "descricao": "Livro de Antoine de Saint-Exupéry", "categoria": "Livros"},
    "38": {"nome": "A Arte da Guerra", "descricao": "Livro de Sun Tzu", "categoria": "Livros"},
    "39": {"nome": "O Alquimista", "descricao": "Livro de Paulo Coelho", "categoria": "Livros"},
    "40": {"nome": "Mindset: A Nova Psicologia do Sucesso", "descricao": "Livro de Carol S. Dweck", "categoria": "Livros"},
    "41": {"nome": "Os 7 Hábitos das Pessoas Altamente Eficazes", "descricao": "Livro de Stephen R. Covey", "categoria": "Livros"},
    "42": {"nome": "Pai Rico, Pai Pobre", "descricao": "Livro de Robert T. Kiyosaki", "categoria": "Livros"},
    "43": {"nome": "O Guia do Mochileiro das Galáxias", "descricao": "Livro de Douglas Adams", "categoria": "Livros"},
    "44": {"nome": "Fahrenheit 451", "descricao": "Livro de Ray Bradbury", "categoria": "Livros"},
    "45": {"nome": "O Nome do Vento", "descricao": "Livro de Patrick Rothfuss", "categoria": "Livros"},

    # Casa e Cozinha
    "46": {"nome": "Panela de Pressão Elétrica", "descricao": "Panela multifuncional 4 em 1", "categoria": "Casa e Cozinha"},
    "47": {"nome": "Fritadeira sem Óleo", "descricao": "Air fryer com capacidade de 5L", "categoria": "Casa e Cozinha"},
    "48": {"nome": "Liquidificador Turbo", "descricao": "Liquidificador com 12 velocidades", "categoria": "Casa e Cozinha"},
    "49": {"nome": "Cafeteira Expresso", "descricao": "Cafeteira com moedor de grãos", "categoria": "Casa e Cozinha"},
    "50": {"nome": "Aspirador de Pó Robô", "descricao": "Aspirador que varre e passa pano", "categoria": "Casa e Cozinha"},
    "51": {"nome": "Jogo de Panelas", "descricao": "Conjunto com 5 panelas antiaderentes", "categoria": "Casa e Cozinha"},
    "52": {"nome": "Jogo de Jantar", "descricao": "Aparelho de jantar com 42 peças", "categoria": "Casa e Cozinha"},
    "53": {"nome": "Micro-ondas Espelhado", "descricao": "Micro-ondas com porta espelhada", "categoria": "Casa e Cozinha"},
    "54": {"nome": "Forno Elétrico de Bancada", "descricao": "Forno com capacidade de 44L", "categoria": "Casa e Cozinha"},
    "55": {"nome": "Purificador de Água", "descricao": "Purificador com refrigeração", "categoria": "Casa e Cozinha"},
    "56": {"nome": "Máquina de Lavar Louça", "descricao": "Lava-louças para 8 serviços", "categoria": "Casa e Cozinha"},
    "57": {"nome": "Batedeira Planetária", "descricao": "Batedeira com 8 velocidades", "categoria": "Casa e Cozinha"},
    "58": {"nome": "Chaleira Elétrica", "descricao": "Chaleira com controle de temperatura", "categoria": "Casa e Cozinha"},
    "59": {"nome": "Jogo de Facas", "descricao": "Conjunto de facas do chef", "categoria": "Casa e Cozinha"},
    "60": {"nome": "Tábua de Corte de Bambu", "descricao": "Tábua de corte ecológica", "categoria": "Casa e Cozinha"},
}

# Carrega o modelo
modelo_recomendacao = ModeloRecomendacao(produtos)
ultimo_produto_visualizado = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/carrinho')
def carrinho():
    return render_template('carrinho.html')

@app.route('/api/track', methods=['POST'])
def rastrear_evento():
    global ultimo_produto_visualizado
    dados = request.get_json()
    if dados.get('tipo_evento') == 'view_product' or dados.get('tipo_evento') == 'add_to_cart':
        ultimo_produto_visualizado = dados.get('id_produto')
    print("Evento de rastreamento:", dados)
    return jsonify({'message': 'Evento recebido com sucesso!'})

@app.route('/api/products', methods=['GET'])
def obter_produtos():
    return jsonify(produtos)

@app.route('/api/recommend', methods=['GET'])
def obter_recomendacoes():
    global ultimo_produto_visualizado
    
    # OCP: O número de recomendações é possível alterar via parâmetro de URL
    try:
        num_recomendacoes = int(request.args.get('n', 5))
    except (TypeError, ValueError):
        num_recomendacoes = 5

    if ultimo_produto_visualizado is None:
        # Se nenhum produto foi visualizado ainda, retorna uma recomendação padrão
        recomendacoes = []
        # Garante que não vai tentar pegar mais produtos do que existem
        for i in range(1, min(num_recomendacoes + 1, len(produtos) + 1)):
            id_produto = str(i)
            recomendacoes.append({
                "id": id_produto,
                "nome": produtos[id_produto]["nome"]
            })
        return jsonify({"recomendacoes": recomendacoes})
    
    recomendacoes = modelo_recomendacao.recomendar(ultimo_produto_visualizado, num_recomendacoes=num_recomendacoes)
    return jsonify({"recomendacoes": recomendacoes})

@app.route('/api/reset', methods=['POST'])
def reiniciar_recomendacoes():
    global ultimo_produto_visualizado
    ultimo_produto_visualizado = None
    return jsonify({'message': 'Recomendações reiniciadas com sucesso!'})

@app.route('/track/<code>', methods=['GET'])
def obter_status_rastreamento(code):
    tracking = database.get_tracking_status(code)
    if tracking:
        return jsonify({'status': tracking['status']})
    else:
        return jsonify({'message': 'Código de rastreamento não encontrado.'}), 404

if __name__ == '__main__':
    database.create_table()
    app.run(debug=True)
