CREATE TABLE tarefas (
  id SERIAL PRIMARY KEY,
  titulo TEXT NOT NULL,
  feita BOOLEAN DEFAULT FALSE
);
INSERT INTO tarefas (titulo) VALUES ('Aprender Docker'), ('Aprender Compose');