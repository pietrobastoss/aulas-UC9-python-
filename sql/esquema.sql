PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

CREATE TABLE curso (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE disciplina (
    id INTEGER PRIMARY KEY,
    curso_id INTEGER NOT NULL REFERENCES curso(id),
    nome TEXT NOT NULL,
    carga_horaria INTEGER NOT NULL CHECK (carga_horaria > 0)
);
