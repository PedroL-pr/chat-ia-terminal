"""Testes do chat. Nenhum deles usa a internet: a resposta da IA é simulada."""

import httpx2
from openai import APIConnectionError

import chat
from conversas import Conversas


def simular_teclado(monkeypatch, respostas: list[str]) -> None:
    fila = iter(respostas)
    monkeypatch.setattr("builtins.input", lambda pergunta: next(fila))


def test_carregar_so_a_conversa_escolhida():
    conversas = Conversas(":memory:")
    primeira = conversas.criar("Python")
    segunda = conversas.criar("SQL")
    conversas.salvar(primeira, "O que é Python?", "Uma linguagem")
    conversas.salvar(segunda, "O que é SQL?", "Outra linguagem")
    assert conversas.carregar(primeira) == [
        {"role": "user", "content": "O que é Python?"},
        {"role": "assistant", "content": "Uma linguagem"},
    ]
    assert conversas.recentes() == [(segunda, "SQL"), (primeira, "Python")]


def test_historico_enviado_tem_limite():
    historico = [{"role": "user", "content": str(numero)} for numero in range(50)]
    mensagens = chat.montar_mensagens(historico, "nova")
    assert len(mensagens) == chat.LIMITE_HISTORICO + 1
    assert mensagens[0]["content"] == "30"
    assert mensagens[-1]["content"] == "nova"


def test_retomar_conversa_envia_o_que_ja_foi_dito(monkeypatch):
    conversas = Conversas(":memory:")
    enviadas = []

    def resposta_falsa(cliente, mensagens):
        enviadas.append(mensagens)
        return "ok"

    monkeypatch.setattr(chat, "perguntar", resposta_falsa)
    simular_teclado(monkeypatch, ["Meu nome é Teste", "sair"])
    chat.conversar(None, conversas)
    simular_teclado(monkeypatch, ["1", "Qual é o meu nome?", "sair"])
    chat.conversar(None, conversas)

    assert [m["content"] for m in enviadas[1]] == ["Meu nome é Teste", "ok", "Qual é o meu nome?"]
    assert len(conversas.carregar(1)) == 4


def test_sem_conexao_nao_salva_nada(monkeypatch):
    conversas = Conversas(":memory:")

    def sem_conexao(cliente, mensagens):
        raise APIConnectionError(request=httpx2.Request("POST", "http://teste"))

    monkeypatch.setattr(chat, "perguntar", sem_conexao)
    simular_teclado(monkeypatch, ["Oi", "sair"])
    chat.conversar(None, conversas)
    assert conversas.recentes() == []
