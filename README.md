# Chat com IA no terminal

Chat em Python que conversa com um modelo de IA da NVIDIA pela API. As conversas ficam salvas em um banco **SQLite**, então dá para fechar o programa e continuar depois.

## Como funciona

1. Você começa uma conversa nova ou escolhe uma das 5 mais recentes.
2. O programa envia a sua pergunta junto com as últimas 20 mensagens.
3. A resposta aparece na tela, e as duas são salvas no banco.

O modelo não guarda a conversa sozinho: ele "lembra" porque as mensagens anteriores são enviadas a cada pergunta. O limite de 20 evita que o pedido cresça para sempre.

## Como rodar

Precisa do Python 3.10 ou mais novo e de uma chave da API da NVIDIA.

1. Instale as bibliotecas:

   ```
   python -m pip install -r requirements.txt
   ```

2. Copie `.env.example` para `.env` e coloque sua chave nele.

3. Rode:

   ```
   python chat.py
   ```

Digite `sair` para encerrar.

## Como o código está organizado

| Arquivo | O que tem |
|---|---|
| `chat.py` | a conversa e a ligação com a API |
| `conversas.py` | a classe `Conversas`, com todos os comandos SQL |
| `test_chat.py` | os testes, que simulam a IA e não usam a internet |

São duas tabelas: `conversas` guarda o título, e `mensagens` guarda cada texto com o número da conversa a que pertence.

## Erros tratados

- Chave ausente ou recusada
- Falta de conexão
- Erros devolvidos pelo serviço

A pergunta só é salva quando a resposta chega, então nenhuma conversa fica pela metade.

## Testes

```
python -m pip install pytest
python -m pytest
```

## Limitações

- Em conversas longas, a IA esquece o que ficou antes das últimas 20 mensagens
- Ainda não apaga conversas pelo programa
- As conversas ficam no seu computador sem criptografia, no arquivo `conversas.db`
- As perguntas são enviadas para a NVIDIA: não digite dados pessoais ou senhas

## Sobre

Projeto de estudo, feito com ajuda de IA enquanto aprendo Python. O modelo já vem treinado; este projeto apenas o utiliza.
