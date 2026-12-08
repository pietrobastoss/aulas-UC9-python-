PRAGMA foreign_keys = ON;

-- Dois cursos ficticios.
INSERT INTO curso (id, nome) VALUES
    (1, 'Desenvolvimento de Sistemas'),
    (2, 'Tecnico em Informatica');

-- Tres disciplinas. O nome "Logica de Programacao" aparece nos dois cursos.
INSERT INTO disciplina (id, curso_id, nome, carga_horaria) VALUES
    (1, 1, 'Logica de Programacao', 60),
    (2, 1, 'Banco de Dados', 80),
    (3, 2, 'Logica de Programacao', 60);
