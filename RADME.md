````md
# Sistema de Monitoramento de Fake News

Projeto desenvolvido para a disciplina **DIM0501 - Boas Práticas de Programação**, com o objetivo de refatorar um código inicial mal estruturado sem reescrevê-lo do zero.

## Descrição

O sistema permite cadastrar textos de notícias, classificá-las como `confiavel`, `duvidosa` ou `falsa`, e listar as notícias registradas.

A aplicação funciona via linha de comando e foi organizada em módulos simples para melhorar legibilidade, manutenção e separação de responsabilidades.

## Funcionalidades

- Adicionar notícia com classificação manual;
- Adicionar notícia com classificação automática;
- Informar fonte da notícia;
- Listar notícias cadastradas;
- Validar texto vazio;
- Validar classificação manual;
- Exibir mensagem quando não houver notícias cadastradas.

## Critérios da classificação automática

A análise automática considera os seguintes fatores de risco:

- ausência de fonte;
- presença de `!!!`;
- presença da palavra `URGENTE`;
- texto com menos de 10 caracteres.

Classificação gerada:

- 0 pontos de risco: `confiavel`;
- 1 ponto de risco: `duvidosa`;
- 2 ou mais pontos de risco: `falsa`.

## Estrutura do projeto

```txt
sistema_noticias/
├── main.py        # Ponto de entrada do sistema
├── modelos.py    # Modelo de dados e classificações válidas
├── servicos.py   # Lógica de negócio: adicionar, listar e analisar
├── interface.py  # Menu e interação com o usuário
└── README.md     # Documentação do projeto
````

## Como executar

No terminal, dentro da pasta do projeto, execute:

```bash
python main.py
```

ou, dependendo da instalação:

```bash
python3 main.py
```

## Melhorias aplicadas

* Renomeação de funções e variáveis;
* Remoção de comentários inúteis;
* Adição de docstrings;
* Separação do código em módulos;
* Validação de entradas;
* Inclusão do campo `fonte`;
* Tratamento do critério de ausência de fonte;
* Melhoria das mensagens exibidas ao usuário.
