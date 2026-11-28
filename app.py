import os
import psycopg2
from flask import Flask
app = Flask(__name__)

@app.route("/")
def ola():
    return {"mensagem": "olá"}

@app.route("/tarefas")
def tarefas():
    conn = psycopg2.connect(os.environ["DATABASE_URL"])  # endereço do banco vem do ambiente
    cur = conn.cursor()
    cur.execute("SELECT id, titulo, feita FROM tarefas")
    linhas = cur.fetchall()
    conn.close()
    return [{"id": i, "titulo": t, "feita": f} for i, t, f in linhas]

if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=porta)