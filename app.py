import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "avaliacao_final_ds1"

app.config["UPLOAD_FOLDER"] = os.path.join("static", "uploads")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///produtos.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

db = SQLAlchemy(app)

from models import Categoria, Produto

with app.app_context():
    db.create_all()

    if Categoria.query.count() == 0:
        db.session.add_all(
            [
                Categoria(nome="Informática"),
                Categoria(nome="Eletrônicos"),
                Categoria(nome="Acessórios"),
            ]
        )
        db.session.commit()

from routes import *

if __name__ == "__main__":
    app.run(debug=True)
