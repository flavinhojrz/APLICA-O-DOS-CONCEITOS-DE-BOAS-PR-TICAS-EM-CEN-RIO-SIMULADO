"""Modelo de dados utilizado pelo sistema de notícias."""

CLASSIFICACOES_VALIDAS = {"confiavel", "duvidosa", "falsa"}

def criar_noticia(texto: str, fonte: str, classificacao: str) -> dict:
    """Cria e retorna um dicionário representando uma notícia.

    Args:
        texto: Texto principal da notícia.
        fonte: Fonte informada para a notícia.
        classificacao: Classificação atribuída à notícia.

    Returns:
        Um dicionário com texto, fonte e classificação.
    """
    return {
        "texto": texto,
        "fonte": fonte,
        "classificacao": classificacao,
    }