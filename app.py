import os
from flask import Flask
app = Flask(__name__)

@app.route("/")
def ola():
    return {"mensagem": "olá mundo"}

if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 5000))  # usa a porta da nuvem, ou 5000 no seu PC
    app.run(host="0.0.0.0", port=porta)