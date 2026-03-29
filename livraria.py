from dataclasses import dataclass

@dataclass(frozen=True)
class Livro:
    titulo: str
    autor: str
    categoria: str
    preco: float
    disponivel: bool


def filtrar_livros(
    livros: list[Livro],
    titulo: str | None = None,
    autor: str | None = None,
    categoria: str | None = None,
    preco_min: float | None = None,
    preco_max: float | None = None,
    disponivel: bool | None = None,
) -> list[Livro]:
    if preco_min is not None and preco_max is not None and preco_min > preco_max:
        raise ValueError("preco_min não pode ser maior que preco_max")

    resultado = livros

    if titulo is not None:
        titulo_normalizado = titulo.strip().lower()
        resultado = [
            livro for livro in resultado
            if titulo_normalizado in livro.titulo.lower()
        ]

    if autor is not None:
        autor_normalizado = autor.strip().lower()
        resultado = [
            livro for livro in resultado
            if autor_normalizado in livro.autor.lower()
        ]

    if categoria is not None:
        categoria_normalizada = categoria.strip().lower()
        resultado = [
            livro for livro in resultado
            if categoria_normalizada in livro.categoria.lower()
        ]

    if preco_min is not None:
        resultado = [
            livro for livro in resultado
            if livro.preco >= preco_min
        ]

    if preco_max is not None:
        resultado = [
            livro for livro in resultado
            if livro.preco <= preco_max
        ]

    if disponivel is not None:
        resultado = [
            livro for livro in resultado
            if livro.disponivel == disponivel
        ]

    return resultado