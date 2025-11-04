document.addEventListener('DOMContentLoaded', () => {

    // Reseta a recomendação quando atualiza a pagina
    fetch('http://127.0.0.1:5000/api/reset', { method: 'POST' });

    // Função para enviar eventos de rastreamento para o backend
    function rastrearEvento(evento, produtoId, categoria) {
        const dadosParaEnviar = {
            tipo_evento: evento,
            id_produto: produtoId,
            categoria_produto: categoria,
            timestamp: new Date().toISOString()
        };

        console.log('RASTREAMENTO:', dadosParaEnviar);

        return fetch('http://127.0.0.1:5000/api/track', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dadosParaEnviar)
        })
        .then(response => response.json())
        .then(data => console.log('Resposta do Backend:', data))
        .catch(error => console.error('Erro ao enviar rastreamento:', error));
    }

    // Carrega os produtos da loja e os agrupa por categoria
    function carregarProdutos() {
        fetch('http://127.0.0.1:5000/api/products')
            .then(response => response.json())
            .then(data => {
                const containerProdutos = document.getElementById('produtos');
                if (!containerProdutos) return;

                const produtosAgrupados = {};
                for (const id in data) {
                    const produto = data[id];
                    produto.id = id;
                    if (!produtosAgrupados[produto.categoria]) {
                        produtosAgrupados[produto.categoria] = [];
                    }
                    produtosAgrupados[produto.categoria].push(produto);
                }

                containerProdutos.innerHTML = '';

                for (const categoria in produtosAgrupados) {
                    const tituloCategoria = document.createElement('h2');
                    tituloCategoria.className = 'categoria-titulo';
                    tituloCategoria.textContent = categoria.charAt(0).toUpperCase() + categoria.slice(1);
                    containerProdutos.appendChild(tituloCategoria);

                    const gridCategoria = document.createElement('div');
                    gridCategoria.className = 'produtos-grid';
                    
                    produtosAgrupados[categoria].forEach(produto => {
                        const produtoDiv = document.createElement('div');
                        produtoDiv.className = 'produto';
                        produtoDiv.innerHTML = `
                            <div class="view-produto" data-produto-id="${produto.id}" title="${produto.descricao}">${produto.nome}</div>
                            <p class="produto-descricao">${produto.descricao}</p>
                            <button class="adicionar-carrinho" data-produto-id="${produto.id}" data-categoria="${produto.categoria}">Adicionar ao Carrinho</button>
                        `;
                        gridCategoria.appendChild(produtoDiv);
                    });

                    containerProdutos.appendChild(gridCategoria);
                }
            })
            .catch(error => console.error('Erro ao carregar produtos:', error));
    }

    // Carrega as recomendações da API
    function carregarRecomendacoes() {
        const recomendacoesContainer = document.getElementById('recomendacoes-content');
        if (!recomendacoesContainer) return;

        fetch('http://127.0.0.1:5000/api/recommend')
            .then(response => response.json())
            .then(data => {
                const recomendacoesDiv = document.getElementById('recomendacoes');
                if (data.recomendacoes && data.recomendacoes.length > 0) {
                    recomendacoesDiv.style.display = 'block';
                    recomendacoesContainer.innerHTML = ''; // Limpa antes de adicionar novas
                    const lista = document.createElement('ul');
                    data.recomendacoes.forEach(produto => {
                        const item = document.createElement('li');
                        item.innerHTML = `<div class="view-produto" data-produto-id="${produto.id}" title="Clique para ver o produto">${produto.nome}</div>`;
                        lista.appendChild(item);
                    });
                    recomendacoesContainer.appendChild(lista);
                } else {
                    recomendacoesDiv.style.display = 'none';
                    recomendacoesContainer.innerHTML = '';
                }
            })
            .catch(error => {
                console.error('Erro ao buscar recomendações:', error);
                const recomendacoesDiv = document.getElementById('recomendacoes');
                recomendacoesDiv.style.display = 'none';
            });
    }

    //Lógica do Carrinho (localStorage)
    function getCarrinho() { return JSON.parse(localStorage.getItem('carrinho') || '[]'); }
    function salvarCarrinho(carrinho) { localStorage.setItem('carrinho', JSON.stringify(carrinho)); }
    function adicionarAoCarrinhoLocal(produtoId) {
        const carrinho = getCarrinho();
        carrinho.push(produtoId);
        salvarCarrinho(carrinho);
        alert(`Produto ${produtoId} adicionado ao carrinho!`);
    }

    //Gerenciamento de Eventos (Event Delegation)
    document.body.addEventListener('click', (evento) => {
        const elementoProdutoVisualizado = evento.target.closest('.view-produto');
        if (elementoProdutoVisualizado) {
            evento.preventDefault();
            evento.stopPropagation();
            const produtoId = elementoProdutoVisualizado.dataset.produtoId;
            rastrearEvento('view_product', produtoId, null).then(() => {
                carregarRecomendacoes();
            });
            return false;
        }

        const botaoAdicionarCarrinho = evento.target.closest('.adicionar-carrinho');
        if (botaoAdicionarCarrinho) {
            const produtoId = botaoAdicionarCarrinho.dataset.produtoId;
            const categoria = botaoAdicionarCarrinho.dataset.categoria;
            rastrearEvento('add_to_cart', produtoId, categoria).then(() => {
                adicionarAoCarrinhoLocal(produtoId);
                carregarRecomendacoes();
            });
        }
    });

    //Funções da Página do Carrinho
    function carregarItensCarrinho() {
        const conteudoCarrinho = document.getElementById('carrinho-content');
        if (!conteudoCarrinho) return;
        const carrinho = getCarrinho();
        const esvaziarBotao = document.getElementById('esvaziar-carrinho');
        const finalizarBotao = document.getElementById('finalizar-compra');
        if (carrinho.length === 0) {
            conteudoCarrinho.innerHTML = '<p>Seu carrinho está vazio.</p>';
            esvaziarBotao.style.display = 'none';
            finalizarBotao.style.display = 'none';
        } else {
            const contagem = carrinho.reduce((acc, id) => { acc[id] = (acc[id] || 0) + 1; return acc; }, {});
            let html = '<ul>';
            for (const id in contagem) {
                html += `<li>Produto ID ${id} (Quantidade: ${contagem[id]})</li>`;
            }
            html += '</ul>';
            conteudoCarrinho.innerHTML = html;
            esvaziarBotao.style.display = 'inline-block';
            finalizarBotao.style.display = 'inline-block';
        }
    }

    const esvaziarBotao = document.getElementById('esvaziar-carrinho');
    if (esvaziarBotao) {
        esvaziarBotao.addEventListener('click', () => {
            if (confirm('Tem certeza que deseja esvaziar o carrinho?')) {
                salvarCarrinho([]);
                carregarItensCarrinho();
                rastrearEvento('clear_cart', null, null);
            }
        });
    }

    const finalizarCompraBotao = document.getElementById('finalizar-compra');
    if (finalizarCompraBotao) {
        finalizarCompraBotao.addEventListener('click', () => {
            const carrinho = getCarrinho();
            if (carrinho.length > 0 && confirm('Deseja finalizar a compra?')) {
                rastrearEvento('purchase', JSON.stringify(carrinho), null);
                salvarCarrinho([]);
                carregarItensCarrinho();
                alert('Compra finalizada com sucesso!');
            }
        });
    }

    //Inicialização da Página
    if (document.getElementById('produtos')) {
        carregarProdutos();
        carregarRecomendacoes();
    }
    if (document.getElementById('carrinho-content')) {
        carregarItensCarrinho();
    }
});