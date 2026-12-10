
CREATE TABLE curso (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE disciplina (
    id INT AUTO_INCREMENT PRIMARY KEY,
    curso_id INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    carga_horaria INT NOT NULL,

    CONSTRAINT fk_disciplina_curso
        FOREIGN KEY (curso_id)
        REFERENCES curso(id),

    CONSTRAINT chk_disciplina_carga
        CHECK (carga_horaria > 0)
);
