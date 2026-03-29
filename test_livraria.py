import pytest
from livraria import Livro, filtrar_livros

@pytest.fixture
def catalogo():
    return [
        Livro(
            titulo="Clean Code",
            autor="Robert C. Martin",
            categoria="Programação",
            preco=80.0,
            disponivel=True,
        ),
        Livro(
            titulo="Entendendo Algoritmos",
            autor="Aditya Bhargava",
            categoria="Programação",
            preco=55.0,
            disponivel=True,
        ),
        Livro(
            titulo="O Senhor dos Anéis",
            autor="J.R.R. Tolkien",
            categoria="Fantasia",
            preco=120.0,
            disponivel=False,
        ),
        Livro(
            titulo="Harry Potter e a Pedra Filosofal",
            autor="J.K. Rowling",
            categoria="Fantasia",
            preco=45.0,
            disponivel=True,
        ),
        Livro(
            titulo="Python para Análise de Dados",
            autor="Wes McKinney",
            categoria="Programação",
            preco=95.0,
            disponivel=False,
        ),
    ]


def test_deve_retornar_todos_os_livros_quando_nao_houver_criterios(catalogo):
    resultado = filtrar_livros(catalogo)
    assert resultado == catalogo


def test_deve_filtrar_por_titulo_parcial_sem_diferenciar_maiusculas(catalogo):
    resultado = filtrar_livros(catalogo, titulo="clean")
    assert len(resultado) == 1
    assert resultado[0].titulo == "Clean Code"


def test_deve_filtrar_por_autor(catalogo):
    resultado = filtrar_livros(catalogo, autor="tolkien")
    assert len(resultado) == 1
    assert resultado[0].titulo == "O Senhor dos Anéis"


def test_deve_filtrar_por_categoria(catalogo):
    resultado = filtrar_livros(catalogo, categoria="programação")
    assert len(resultado) == 3


def test_deve_filtrar_por_preco_minimo(catalogo):
    resultado = filtrar_livros(catalogo, preco_min=90)
    titulos = [livro.titulo for livro in resultado]

    assert titulos == [
        "O Senhor dos Anéis",
        "Python para Análise de Dados",
    ]


def test_deve_filtrar_por_faixa_de_preco(catalogo):
    resultado = filtrar_livros(catalogo, preco_min=40, preco_max=60)
    titulos = [livro.titulo for livro in resultado]

    assert titulos == [
        "Entendendo Algoritmos",
        "Harry Potter e a Pedra Filosofal",
    ]


def test_deve_filtrar_por_disponibilidade(catalogo):
    resultado = filtrar_livros(catalogo, disponivel=True)
    titulos = [livro.titulo for livro in resultado]

    assert titulos == [
        "Clean Code",
        "Entendendo Algoritmos",
        "Harry Potter e a Pedra Filosofal",
    ]


def test_deve_combinar_multiplos_criterios(catalogo):
    resultado = filtrar_livros(
        catalogo,
        categoria="programação",
        preco_max=60,
        disponivel=True,
    )

    assert len(resultado) == 1
    assert resultado[0].titulo == "Entendendo Algoritmos"


def test_deve_retornar_lista_vazia_quando_nao_houver_correspondencia(catalogo):
    resultado = filtrar_livros(catalogo, autor="autor inexistente")
    assert resultado == []


def test_deve_lancar_erro_quando_faixa_de_preco_for_invalida(catalogo):
    with pytest.raises(ValueError, match="preco_min não pode ser maior que preco_max"):
        filtrar_livros(catalogo, preco_min=100, preco_max=50)