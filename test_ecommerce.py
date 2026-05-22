import sqlite3
from pathlib import Path
import pytest


# Caminho da pasta do projeto
BASE_DIR = Path(__file__).resolve().parent

# Arquivo do banco de auditoria
DB_LOGS = BASE_DIR / "auditoria.sqlite"


# =========================================
# FIXTURE PRODUTOS
# Banco isolado para cada teste
# =========================================

@pytest.fixture
def db_produtos():

    # Banco temporario em memoria
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    # Criacao da tabela produtos
    cursor.execute("""
        CREATE TABLE produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL
        )
    """)

    conn.commit()

    # Entrega a conexao para o teste
    yield conn

    # Fecha a conexao apos finalizar
    conn.close()


# =========================================
# FIXTURE LOGS
# Banco compartilhado durante a sessao
# =========================================

@pytest.fixture(scope="session")
def db_logs():

    # Remove banco antigo caso exista
    if DB_LOGS.exists():
        DB_LOGS.unlink()

    # Cria conexao com banco sqlite
    conn = sqlite3.connect(str(DB_LOGS))
    cursor = conn.cursor()

    # Criacao da tabela auditoria
    cursor.execute("""
        CREATE TABLE auditoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            evento TEXT NOT NULL
        )
    """)

    conn.commit()

    # Disponibiliza conexao aos testes
    yield conn

    # Fecha conexao ao final da sessao
    conn.close()


# =========================================
# TESTE 1
# Insercao de produto
# =========================================

def test_inserir_produto(db_produtos):

    cursor = db_produtos.cursor()

    # Inserindo produto no banco
    cursor.execute(
        "INSERT INTO produtos (nome, preco) VALUES (?, ?)",
        ("Monitor UltraWide", 1899.90)
    )

    db_produtos.commit()

    # Buscando produto salvo
    cursor.execute(
        "SELECT nome, preco FROM produtos WHERE nome = ?",
        ("Monitor UltraWide",)
    )

    resultado = cursor.fetchone()

    # Validacoes
    assert resultado is not None
    assert resultado[0] == "Monitor UltraWide"
    assert resultado[1] == 1899.90


# =========================================
# TESTE 2
# Verificar banco vazio
# =========================================

def test_banco_produtos_vazio(db_produtos):

    cursor = db_produtos.cursor()

    # Contando registros
    cursor.execute("SELECT COUNT(*) FROM produtos")

    total = cursor.fetchone()[0]

    # Banco deve iniciar vazio
    assert total == 0


# =========================================
# TESTE 3
# Registrar log
# =========================================

def test_registrar_log(db_logs):

    cursor = db_logs.cursor()

    # Inserindo evento
    cursor.execute(
        "INSERT INTO auditoria (evento) VALUES (?)",
        ("Sistema registrou novo acesso do gerente",)
    )

    db_logs.commit()

    # Consultando evento salvo
    cursor.execute(
        "SELECT evento FROM auditoria WHERE evento = ?",
        ("Sistema registrou novo acesso do gerente",)
    )

    resultado = cursor.fetchone()

    # Validacoes
    assert resultado is not None
    assert resultado[0] == "Sistema registrou novo acesso do gerente"


# =========================================
# TESTE 4
# Persistencia dos logs
# =========================================

def test_logs_compartilhados(db_logs):

    cursor = db_logs.cursor()

    # Inserindo novo log
    cursor.execute(
        "INSERT INTO auditoria (evento) VALUES (?)",
        ("Cadastro de novo produto realizado",)
    )

    db_logs.commit()

    # Contando logs existentes
    cursor.execute("SELECT COUNT(*) FROM auditoria")

    total = cursor.fetchone()[0]

    # Como o banco e compartilhado,
    # os logs anteriores permanecem
    assert total == 2