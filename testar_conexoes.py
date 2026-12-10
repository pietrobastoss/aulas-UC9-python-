from sistema_escolar.banco_mysql import conexao_mysql

for banco in ("mysql", "teste"):
    with conexao_mysql(banco) as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT DATABASE()")
        resultado = cursor.fetchone()
        cursor.close()

        print(f"Conectado ao banco: {resultado[0]}")