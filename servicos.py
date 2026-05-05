"""Funções de serviço para cadastro, listagem e análise de notícias."""

from modelos import CLASSIFICACOES_VALIDAS, criar_noticia

MARCADORES_SENSACIONALISTAS = ["!!!", "URGENTE"]
TAMANHO_MINIMO_TEXTO = 10

noticias = []


def normalizar_classificacao(classificacao: str) -> str:
    """Normaliza a classificação informada pelo usuário.

    A forma acentuada "confiável" é convertida para "confiavel",
    que é a forma usada internamente pelo sistema.
    """
    classificacao_normalizada = classificacao.strip().lower()

    if classificacao_normalizada == "confiável":
        return "confiavel"

    return classificacao_normalizada


def validar_texto(texto: str) -> bool:
    """Verifica se o texto informado não está vazio."""
    return bool(texto and texto.strip())


def validar_classificacao(classificacao: str) -> bool:
    """Verifica se a classificação pertence ao conjunto de valores aceitos."""
    classificacao_normalizada = normalizar_classificacao(classificacao)
    return classificacao_normalizada in CLASSIFICACOES_VALIDAS


def analisar_noticia(texto: str, fonte: str) -> str:
    """Analisa automaticamente o risco de uma notícia.

    Critérios considerados:
    - ausência de fonte;
    - presença de marcadores sensacionalistas;
    - texto muito curto.

    Args:
        texto: Texto da notícia.
        fonte: Fonte informada para a notícia.

    Returns:
        A classificação automática: "confiavel", "duvidosa" ou "falsa".
    """
    pontuacao_risco = 0
    texto_normalizado = texto.upper()

    if not fonte.strip():
        pontuacao_risco += 1

    if "!!!" in texto:
        pontuacao_risco += 1

    if "URGENTE" in texto_normalizado:
        pontuacao_risco += 1

    if len(texto.strip()) < TAMANHO_MINIMO_TEXTO:
        pontuacao_risco += 1

    if pontuacao_risco == 0:
        return "confiavel"

    if pontuacao_risco == 1:
        return "duvidosa"

    return "falsa"


def adicionar_noticia(texto: str, fonte: str, classificacao: str = "duvidosa") -> tuple[bool, str]:
    """Valida os dados e adiciona uma notícia à lista.

    Args:
        texto: Texto da notícia.
        fonte: Fonte da notícia.
        classificacao: Classificação manual ou automática.

    Returns:
        Uma tupla contendo o status da operação e uma mensagem.
    """
    if not validar_texto(texto):
        return False, "Erro: texto não pode ser vazio."

    classificacao_normalizada = normalizar_classificacao(classificacao)

    if not validar_classificacao(classificacao_normalizada):
        return False, "Erro: classificação inválida. Use: confiavel, duvidosa ou falsa."

    noticia = criar_noticia(
        texto.strip(),
        fonte.strip(),
        classificacao_normalizada,
    )

    noticias.append(noticia)
    return True, "Notícia cadastrada com sucesso."


def listar_noticias() -> list[dict]:
    """Retorna a lista de notícias cadastradas."""
    return noticias.copy()