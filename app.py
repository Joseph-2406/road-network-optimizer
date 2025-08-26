from flask import Flask, render_template, request, jsonify
from tinydb import TinyDB
from graph_algorithms import build_graph, prim_mst, dfs

app = Flask(__name__)
db = TinyDB('db/graph_data.json')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add-edge', methods=['POST'])
def add_edge():
    data = request.json
    db.insert(data)
    return jsonify({'message': 'Edge added successfully'})

@app.route('/get-graph', methods=['GET'])
def get_graph():
    return jsonify(db.all())

@app.route('/clear-graph', methods=['POST'])
def clear_graph():
    db.truncate()
    return jsonify({'message': 'Graph cleared'})

@app.route('/get-mst', methods=['GET'])
def get_mst():
    edges = db.all()
    graph = build_graph(edges)
    mst, cost = prim_mst(graph)
    return jsonify({'mst': mst, 'cost': cost})

@app.route('/check-connected', methods=['GET'])
def check_connected():
    edges = db.all()
    graph = build_graph(edges)
    result = dfs(graph)
    return jsonify({'connected': result})

if __name__ == '__main__':
    app.run(debug=True)
