
def test_banco_produtos_vazio(db_produtos):
    cursor = db_produtos.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM produtos")
    total = cursor.fetchone()[0]

    assert total == 0


def test_registrar_log(db_logs):
    cursor = db_logs.cursor()
    
    cursor.execute("INSERT INTO auditoria (evento) VALUES (?)", ("Usuário Admin fez login",))
    db_logs.commit()

    cursor.execute("SELECT evento FROM auditoria WHERE evento = ?", ("Usuário Admin fez login",))
    resultado = cursor.fetchone()

    assert resultado is not None
    assert resultado[0] == "Usuário Admin fez login"


def test_logs_compartilhados(db_logs):
    cursor = db_logs.cursor()
    
    cursor.execute("INSERT INTO auditoria (evento) VALUES (?)", ("Produto ID 1 criado",))
    db_logs.commit()

    cursor.execute("SELECT COUNT(*) FROM auditoria")
    total = cursor.fetchone()[0]

    assert total == 2