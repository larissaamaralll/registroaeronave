from flask import Flask, request, jsonify, render_template

from database import SistemaAeronavesDB

app = Flask(__name__)

db = SistemaAeronavesDB()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/aeronaves', methods=['GET'])
def get_aeronaves():

    aeronaves = db.listar_aeronaves()
    
    lista_aeronaves = []
    for aeronave in aeronaves:
        lista_aeronaves.append({
            'modelo': aeronave[0],
            'ano': aeronave[1],
            'fabricante': aeronave[2]
        })

    return jsonify(lista_aeronaves)

@app.route('/aeronaves', methods=['POST'])
def add_aeronave():
    data = request.json
    modelo = data.get('modelo')
    ano = data.get('ano')
    fabricante = data.get('fabricante')

    if not all([modelo, ano, fabricante]):
        return jsonify({'message': 'Dados incompletos'}), 400

    sucesso, mensagem = db.adicionar_aeronave(modelo, ano, fabricante)
    
    if sucesso:
        return jsonify({'message': mensagem}), 201
    else:
        return jsonify({'message': mensagem}), 500

if __name__ == '__main__':
    app.run(debug=True)
