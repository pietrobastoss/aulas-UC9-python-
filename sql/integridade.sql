PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Quantidade antes da tentativa de inserir uma disciplina sem curso.
SELECT count(*) AS disciplinas_antes
FROM disciplina;

INSERT INTO disciplina (id, curso_id, nome, carga_horaria)
VALUES (99, 99, 'Disciplina sem curso', 40);

-- A tentativa deve ser recusada e a quantidade deve continuar igual.
SELECT count(*) AS disciplinas_depois
FROM disciplina;
