from flask import Flask, render_template 

app = Flask(__name__)

@app.route('/pizzaria/<sabor>')
def pizzaria(sabor):

    pizzas={
        "calabresa":"img/ calabresa.jpg", "margherita": "img/ margherita.jpg", "frango": "img/frango.jpg"
    } 

    if sabor in pizzas: 
        return render_template(
            'pizza.html',
            sabor="Sabor não disponível",
            imagem=None
        )