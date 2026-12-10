
from pathlib import Path
import sqlite3

# Localiza a pasta do projeto
pasta_projeto = Path(__file__).resolve().parent

# Define os caminhos dos arquivos
caminho_banco = pasta_projeto / "database" / "clinica.db"
caminho_sql = pasta_projeto / "database" / "schema.sql"

# Abre a conexão com o banco
conexao = sqlite3.connect(caminho_banco)

# Lê e executa os comandos SQL
comandos_sql = caminho_sql.read_text(encoding="utf-8")
conexao.executescript(comandos_sql)

# Fecha a conexão
conexao.close()

print("Banco de dados criado com sucesso!")
