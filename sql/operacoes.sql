PRAGMA foreign_keys = ON;

-- 1. Listagem filtrada e ordenada.
SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE carga_horaria >= 60
ORDER BY nome, id;

-- 2. Cada disciplina com o nome do curso (JOIN).
SELECT d.id, c.nome AS curso, d.nome AS disciplina, d.carga_horaria
FROM disciplina AS d
JOIN curso AS c ON c.id = d.curso_id
ORDER BY c.id, d.id;

-- 3. Conferir, alterar somente a disciplina de id 3 e conferir novamente.
SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE id = 3;

UPDATE disciplina
SET carga_horaria = 70
WHERE id = 3;

SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE id = 3;

-- 4. Conferir, remover a disciplina de id 2 e conferir novamente.
SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE id = 2;

DELETE FROM disciplina
WHERE id = 2;

SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE id = 2;

-- A disciplina de id 1, com o mesmo nome da disciplina de id 3, permanece.
SELECT id, curso_id, nome, carga_horaria
FROM disciplina
WHERE nome = 'Logica de Programacao'
ORDER BY id;
