PRAGMA foreign_keys = ON;

-- Curso sem disciplinas.
INSERT INTO curso (id, nome)
VALUES (3, 'Curso sem disciplinas');

-- JOIN comum esconderia o curso vazio. LEFT JOIN mantém todos os cursos.
SELECT c.id, c.nome AS curso, d.id AS disciplina_id, d.nome AS disciplina
FROM curso AS c
LEFT JOIN disciplina AS d ON d.curso_id = c.id
ORDER BY c.id, d.id;
