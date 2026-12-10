--criar tabela clienter--

CREATE TABLE clientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR (100) NOT NULL,
    email VARCHAR (100) ,
    telefone VARCHAR (15) NOT NULL,
    data_nascimento DATE

);