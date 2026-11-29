import os
from flask import render_template, request, redirect, flash
from werkzeug.utils import secure_filename
from app import app, db
from models import Categoria, Produto

EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "gif", "webp"}


def arquivo_permitido(filename):
    return (
        "." in filename and filename.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS
    )


@app.route("/")
def index():
    busca = request.args.get("busca", "").strip()
    categorias = Categoria.query.all()

    produtos = (
        Produto.query.filter(Produto.nome.ilike(f"%{busca}%"))
        .order_by(Produto.nome.asc())
        .all()
    )

    return render_template(
        "index.html", produtos=produtos, categorias=categorias, busca=busca
    )


@app.route("/salvar", methods=["POST"])
def salvar():
    nome = request.form.get("nome", "")
    preco = request.form.get("preco", "")
    categoria_id = request.form.get("categoria_id")

    if len(nome) < 3:
        flash("O nome do produto deve ter pelo menos 3 caracteres!", "danger")
        return redirect("/")

    try:
        preco = float(preco)
    except ValueError:
        flash("Informe um preço válido!", "danger")
        return redirect("/")

    if preco <= 0:
        flash("O preço deve ser maior que zero!", "danger")
        return redirect("/")

    arquivo = request.files.get("foto")
    nome_imagem = "padrao.png"

    if arquivo and arquivo.filename != "":
        if arquivo_permitido(arquivo.filename):
            nome_imagem = secure_filename(arquivo.filename)
            arquivo.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem))
        else:
            flash(
                "Extensão de arquivo não permitida. Use PNG, JPG, JPEG, GIF ou WEBP.",
                "danger",
            )
            return redirect("/")

    novo = Produto(
        nome=nome, preco=preco, imagem=nome_imagem, categoria_id=categoria_id
    )

    db.session.add(novo)
    db.session.commit()

    flash("Salvo com sucesso!", "success")
    return redirect("/")


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    produto = db.session.get(Produto, id)

    if not produto:
        return redirect("/")

    categorias = Categoria.query.all()

    if request.method == "POST":
        nome = request.form.get("nome", "")
        preco = request.form.get("preco", "")
        categoria_id = request.form.get("categoria_id")

        if len(nome) < 3:
            flash("O nome do produto deve ter pelo menos 3 caracteres!", "danger")
            return redirect(f"/editar/{id}")

        try:
            preco = float(preco)
        except ValueError:
            flash("Informe um preço válido!", "danger")
            return redirect(f"/editar/{id}")

        if preco <= 0:
            flash("O preço deve ser maior que zero!", "danger")
            return redirect(f"/editar/{id}")

        arquivo = request.files.get("foto")

        if arquivo and arquivo.filename != "":
            if arquivo_permitido(arquivo.filename):
                nome_imagem_antiga = produto.imagem
                nome_imagem_nova = secure_filename(arquivo.filename)

                arquivo.save(
                    os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem_nova)
                )
                produto.imagem = nome_imagem_nova

                if (
                    nome_imagem_antiga != "padrao.png"
                    and nome_imagem_antiga != nome_imagem_nova
                ):
                    caminho_antigo = os.path.join(
                        app.config["UPLOAD_FOLDER"], nome_imagem_antiga
                    )
                    if os.path.exists(caminho_antigo):
                        os.remove(caminho_antigo)
            else:
                flash(
                    "Extensão de arquivo não permitida. Use PNG, JPG, JPEG, GIF ou WEBP.",
                    "danger",
                )
                return redirect(f"/editar/{id}")

        produto.nome = nome
        produto.preco = preco
        produto.categoria_id = categoria_id

        db.session.commit()

        flash("Produto atualizado com sucesso!", "success")
        return redirect("/")

    return render_template("editar.html", produto=produto, categorias=categorias)


@app.route("/excluir/<int:id>")
def excluir(id):
    produto = db.session.get(Produto, id)

    if produto:
        nome_imagem = produto.imagem

        db.session.delete(produto)
        db.session.commit()

        if nome_imagem != "padrao.png":
            caminho_imagem = os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem)
            if os.path.exists(caminho_imagem):
                os.remove(caminho_imagem)

    return redirect("/")
