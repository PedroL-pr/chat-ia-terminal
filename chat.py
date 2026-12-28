"""Chat com IA no terminal, com as conversas salvas em um banco SQLite."""

import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIError, AuthenticationError, OpenAI

from conversas import Conversas

MODELO = "nvidia/nemotron-3.5-super-vl-120b-a12b"

# Quantas mensagens antigas vão junto com a pergunta (10 perguntas e 10 respostas)
LIMITE_HISTORICO = 20


def criar_cliente() -> OpenAI | None:
    load_dotenv()
    chave = os.getenv("NVIDIA_API_KEY")
    if not chave:
        print("Falta a chave: crie um arquivo .env com NVIDIA_API_KEY=sua-chave")
        return None
    return OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=chave)


def montar_mensagens(historico: list[dict], pergunta: str) -> list[dict]:
    """Junta a pergunta às últimas mensagens, para o pedido não crescer sem limite."""
    return historico[-LIMITE_HISTORICO:] + [{"role": "user", "content": pergunta}]


def perguntar(cliente: OpenAI, mensagens: list[dict]) -> str:
    resposta = cliente.chat.completions.create(model=MODELO, messages=mensagens)
    return resposta.choices[0].message.content


def escolher_conversa(conversas: Conversas) -> int | None:
    """Devolve o número da conversa escolhida, ou None para começar uma nova."""
    recentes = conversas.recentes()
    if not recentes:
        return None
    print("Conversas recentes:")
    for conversa_id, titulo in recentes:
        print(f"  [{conversa_id}] {titulo}")
    numeros = [str(conversa_id) for conversa_id, titulo in recentes]
    while True:
        escolha = input("Número para continuar, ou Enter para uma nova: ").strip()
        if escolha == "":
            return None
        if escolha in numeros:
            return int(escolha)
        print("Escolha um dos números da lista")


def conversar(cliente: OpenAI, conversas: Conversas) -> None:
    conversa_id = escolher_conversa(conversas)
    historico = []
    if conversa_id is not None:
        historico = conversas.carregar(conversa_id)
        print(f"\nConversa retomada, com {len(historico)} mensagens.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() == "sair":
            break
        if not pergunta:
            continue

        try:
            texto = perguntar(cliente, montar_mensagens(historico, pergunta))
        except AuthenticationError:
            print("\nA chave não foi aceita. Confira o arquivo .env.")
            break
        except APIConnectionError:
            print("\nSem conexão com o serviço. Tente de novo.\n")
            continue
        except APIError as erro:
            print(f"\nO serviço devolveu um erro: {erro}\n")
            continue

        # Só salva depois da resposta, então nenhuma pergunta fica pela metade
        if conversa_id is None:
            conversa_id = conversas.criar(pergunta)
        conversas.salvar(conversa_id, pergunta, texto)
        historico.append({"role": "user", "content": pergunta})
        historico.append({"role": "assistant", "content": texto})
        print(f"\nIA: {texto}\n")


def main() -> None:
    cliente = criar_cliente()
    if cliente is None:
        return
    conversas = Conversas("conversas.db")
    conversar(cliente, conversas)
    conversas.fechar()


if __name__ == "__main__":
    main()
