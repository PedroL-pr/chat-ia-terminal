# Chat com IA no terminal

Chat em Python que conversa com um modelo de IA da NVIDIA pela API e lembra o que foi dito durante a conversa.

## Como funciona

1. Você digita uma pergunta.
2. O programa envia a pergunta junto com toda a conversa anterior.
3. A resposta aparece na tela e entra no histórico.

O modelo não guarda a conversa sozinho: ele "lembra" porque o histórico inteiro é enviado a cada pergunta.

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

## Exemplo

```
Você: Meu nome é Teste. Responda só: ok

IA: ok

Você: Qual é o meu nome? Responda em uma palavra.

IA: Teste
```

## Erros tratados

- Chave ausente ou recusada
- Falta de conexão
- Erros devolvidos pelo serviço

## Limitações

- A conversa se perde ao fechar o programa
- O histórico cresce sem limite, então conversas muito longas podem falhar
- As perguntas são enviadas para a NVIDIA: não digite dados pessoais ou senhas

## Sobre

Projeto de estudo, feito com ajuda de IA enquanto aprendo Python. O modelo já vem treinado; este projeto apenas o utiliza.
