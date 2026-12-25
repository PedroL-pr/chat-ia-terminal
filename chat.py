"""Chat com IA no terminal, usando um modelo da NVIDIA."""

import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIError, AuthenticationError, OpenAI

MODELO = "nvidia/nemotron-3.5-super-vl-120b-a12b"


def criar_cliente() -> OpenAI | None:
    load_dotenv()
    chave = os.getenv("NVIDIA_API_KEY")
    if not chave:
        print("Falta a chave: crie um arquivo .env com NVIDIA_API_KEY=sua-chave")
        return None
    return OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=chave)


def perguntar(cliente: OpenAI, historico: list[dict]) -> str:
    resposta = cliente.chat.completions.create(model=MODELO, messages=historico)
    return resposta.choices[0].message.content


def main() -> None:
    cliente = criar_cliente()
    if cliente is None:
        return

    historico = []
    print("Chat iniciado. Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() == "sair":
            break
        if not pergunta:
            continue

        historico.append({"role": "user", "content": pergunta})
        try:
            texto = perguntar(cliente, historico)
        except AuthenticationError:
            print("\nA chave não foi aceita. Confira o arquivo .env.")
            break
        except APIConnectionError:
            print("\nSem conexão com o serviço. Tente de novo.\n")
            historico.pop()  # tira a pergunta que ficou sem resposta
            continue
        except APIError as erro:
            print(f"\nO serviço devolveu um erro: {erro}\n")
            historico.pop()
            continue

        historico.append({"role": "assistant", "content": texto})
        print(f"\nIA: {texto}\n")


if __name__ == "__main__":
    main()
