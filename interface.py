"""Interface de linha de comando do sistema de notícias."""

from servicos import adicionar_noticia, analisar_noticia, listar_noticias


def exibir_menu() -> None:
    """Exibe as opções disponíveis no sistema."""
    print("\nSistema de Monitoramento de Fake News")
    print("1 - Adicionar notícia manualmente")
    print("2 - Adicionar notícia automaticamente")
    print("3 - Listar notícias")
    print("4 - Sair")


def coletar_texto_e_fonte() -> tuple[str, str]:
    """Coleta o texto e a fonte da notícia informados pelo usuário."""
    texto = input("Digite o texto da notícia: ")
    fonte = input("Digite a fonte da notícia: ")
    return texto, fonte


def coletar_noticia_manual() -> None:
    """Coleta uma notícia com classificação informada manualmente."""
    texto, fonte = coletar_texto_e_fonte()
    classificacao = input("Digite a classificação: ")

    if not classificacao.strip():
        classificacao = "duvidosa"

    sucesso, mensagem = adicionar_noticia(texto, fonte, classificacao)
    print(mensagem)

    if sucesso:
        print("Modo utilizado: classificação manual.")


def coletar_noticia_automatica() -> None:
    """Coleta uma notícia e aplica a classificação automática."""
    texto, fonte = coletar_texto_e_fonte()

    if not texto.strip():
        print("Erro: texto não pode ser vazio.")
        return

    classificacao = analisar_noticia(texto, fonte)
    sucesso, mensagem = adicionar_noticia(texto, fonte, classificacao)

    print(mensagem)

    if sucesso:
        print(f"Classificação automática: {classificacao}")


def exibir_noticias() -> None:
    """Exibe as notícias cadastradas no sistema."""
    noticias_cadastradas = listar_noticias()

    if not noticias_cadastradas:
        print("Nenhuma notícia cadastrada.")
        return

    for indice, noticia in enumerate(noticias_cadastradas, start=1):
        fonte = noticia["fonte"] if noticia["fonte"] else "(não informada)"

        print(f"\nNotícia {indice}")
        print(f"Texto: {noticia['texto']}")
        print(f"Fonte: {fonte}")
        print(f"Classificação: {noticia['classificacao']}")
        print("-------------------")


def executar_menu() -> None:
    """Executa o menu principal do sistema."""
    while True:
        exibir_menu()
        opcao = input("Opção: ").strip()

        if opcao == "1":
            coletar_noticia_manual()
        elif opcao == "2":
            coletar_noticia_automatica()
        elif opcao == "3":
            exibir_noticias()
        elif opcao == "4":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida. Escolha uma opção de 1 a 4.")