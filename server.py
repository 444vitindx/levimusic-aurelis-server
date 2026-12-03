# server.py — Servidor Aurelis gratuito para LeviMusic (Flask)
# Coloque este arquivo juntamente com o requirements.txt
# Para testar localmente: python server.py
# Para deploy no Render: conectar repositório GitHub e definir start command `python server.py`

from flask import Flask, request, jsonify

app = Flask(__name__)

# --- Endpoints que o mod liblevimusic.so consome ---

@app.route('/v1/search')
def search():
    """Busca de músicas pelo parâmetro query"""
    query = request.args.get('query', '')
    # Retorna estrutura que o mod espera (pode ser substituído depois)
    return jsonify({
        "success": True,
        "results": [
            {
                "title": "Música Exemplo",
                "artist": "Artista Exemplo",
                "duration": "3:45",
                "url": "https://www.youtube.com/watch?v=example"
            }
        ]
    })

@app.route('/v1/playlist/create')
def playlist_create():
    """Cria nova playlist"""
    name = request.args.get('name', 'Minhas Músicas')
    return jsonify({
        "success": True,
        "playlist_id": "temp_123",
        "name": name
    })

@app.route('/v1/playlist/add')
def playlist_add():
    """Adiciona música à playlist"""
    playlist_id = request.args.get('playlist_id', '')
    track_title = request.args.get('track_title', '')
    return jsonify({
        "success": True,
        "message": f"'{track_title}' adicionada à playlist {playlist_id}"
    })

@app.route('/v1/playlist/play')
def playlist_play():
    """Toca playlist"""
    playlist_id = request.args.get('playlist_id', '')
    return jsonify({
        "success": True,
        "message": f"Tocando playlist {playlist_id}"
    })

@app.route('/v1/playlist/import')
def playlist_import():
    """Importa playlist por URL"""
    url = request.args.get('url', '')
    return jsonify({
        "success": True,
        "message": f"Playlist importada de: {url}"
    })

@app.route('/v1/playlist/remove')
def playlist_remove():
    """Remove música da playlist"""
    playlist_id = request.args.get('playlist_id', '')
    track_index = request.args.get('index', '')
    return jsonify({
        "success": True,
        "message": f"Removida da playlist {playlist_id}"
    })

@app.route('/v1/playlist/rename')
def playlist_rename():
    """Renomeia playlist"""
    playlist_id = request.args.get('playlist_id', '')
    new_name = request.args.get('new_name', '')
    return jsonify({
        "success": True,
        "message": f"Playlist renomeada para '{new_name}'"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)