"""Guarda as conversas em um banco SQLite."""

import sqlite3


class Conversas:
    def __init__(self, arquivo: str) -> None:
        self.conexao = sqlite3.connect(arquivo)
        self.conexao.execute(
            "CREATE TABLE IF NOT EXISTS conversas (id INTEGER PRIMARY KEY, titulo TEXT)"
        )
        # conversa_id diz de qual conversa é cada mensagem
        self.conexao.execute(
            "CREATE TABLE IF NOT EXISTS mensagens "
            "(id INTEGER PRIMARY KEY, conversa_id INTEGER, autor TEXT, texto TEXT)"
        )

    def criar(self, titulo: str) -> int:
        """Cria uma conversa e devolve o número dela."""
        cursor = self.conexao.execute("INSERT INTO conversas (titulo) VALUES (?)", (titulo[:40],))
        self.conexao.commit()
        return cursor.lastrowid

    def salvar(self, conversa_id: int, pergunta: str, resposta: str) -> None:
        self.conexao.executemany(
            "INSERT INTO mensagens (conversa_id, autor, texto) VALUES (?, ?, ?)",
            [(conversa_id, "user", pergunta), (conversa_id, "assistant", resposta)],
        )
        self.conexao.commit()

    def recentes(self, quantidade: int = 5) -> list[tuple]:
        busca = "SELECT id, titulo FROM conversas ORDER BY id DESC LIMIT ?"
        return self.conexao.execute(busca, (quantidade,)).fetchall()

    def carregar(self, conversa_id: int) -> list[dict]:
        """Devolve as mensagens no formato que a API espera."""
        busca = "SELECT autor, texto FROM mensagens WHERE conversa_id = ? ORDER BY id"
        linhas = self.conexao.execute(busca, (conversa_id,))
        return [{"role": autor, "content": texto} for autor, texto in linhas]

    def fechar(self) -> None:
        self.conexao.close()
