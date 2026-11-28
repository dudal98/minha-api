from flask import Flask
app = Flask(__name__)

@app.route("/")
def ola():
    return {"mensagem": "olá"}

if __name__ == "__main__":
    app.run(debug=True)