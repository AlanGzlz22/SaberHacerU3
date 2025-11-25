from flask import Flask, jsonify, request, make_response
import json
import yaml
from dicttoxml import dicttoxml
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXPORT_FOLDER = os.path.join(BASE_DIR, "DOCENTES")

app = Flask(__name__)

# --- Base de datos temporal en memoria ---
docentes = []
contador_id = 1   # Para asignar ID único


# --------------------------------------------------
# HOME
# --------------------------------------------------
@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Registro de Docentes</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: #f3f3f3;
                    margin: 0;
                    padding: 0;
                    text-align: center;
                }
                .container {
                    margin: 50px auto;
                    background: white;
                    width: 60%;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0px 0px 15px rgba(0,0,0,0.2);
                }
                h1 {
                    color: #2c3e50;
                }
                p {
                    font-size: 18px;
                    color: #34495e;
                }
                a.button {
                    display: inline-block;
                    margin: 10px;
                    padding: 12px 20px;
                    background: #3498db;
                    color: white;
                    text-decoration: none;
                    border-radius: 8px;
                    font-size: 16px;
                }
                a.button:hover {
                    background: #2980b9;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📚 API de Registro de Docentes</h1>
                <p>Bienvenido. Selecciona una acción:</p>

                <a class="button" href="/profes">Registrar docente</a>
                <a class="button" href="/docentes">Listar docentes</a>
                <br><br>
                <h3>Exportar datos</h3>
                <a class="button" href="/exportar/json">Exportar JSON</a>
                <a class="button" href="/exportar/xml">Exportar XML</a>
                <a class="button" href="/exportar/yaml">Exportar YAML</a>
            </div>
        </body>
    </html>
    """


# --------------------------------------------------
# CREATE (POST)
# --------------------------------------------------
@app.route("/profes", methods=["GET", "POST"])
def registrar_docente():
    global contador_id

    if request.method == "POST":
        data = request.get_json() if request.is_json else request.form

        docente = {
            "id": contador_id,
            "nombre": data.get("nombre"),
            "num_empleado": data.get("num_empleado"),
            "carrera": data.get("carrera")
        }

        docentes.append(docente)
        contador_id += 1

        return jsonify({"mensaje": "Docente registrado", "total": len(docentes)}), 201

    else:
        return '''
        <h2>Registrar Docente</h2>
        <form method="POST" action="/profes">
            Nombre: <input type="text" name="nombre"><br>
            Número de empleado: <input type="text" name="num_empleado"><br>
            Carrera: <input type="text" name="carrera"><br>
            <button type="submit">Registrar</button>
        </form>
        '''


# --------------------------------------------------
# READ (GET ALL)
# --------------------------------------------------
@app.route("/docentes", methods=["GET"])
def listar_docentes():
    return jsonify(docentes), 200


# --------------------------------------------------
# READ (GET ONE BY ID)
# --------------------------------------------------
@app.route("/docentes/<int:id_docente>", methods=["GET"])
def buscar_docente(id_docente):
    for d in docentes:
        if d["id"] == id_docente:
            return jsonify(d), 200
    return jsonify({"error": "Docente no encontrado"}), 404


# --------------------------------------------------
# UPDATE (PUT)
# --------------------------------------------------
@app.route("/docentes/<int:id_docente>", methods=["PUT"])
def actualizar_docente(id_docente):
    data = request.get_json()

    for d in docentes:
        if d["id"] == id_docente:
            d["nombre"] = data.get("nombre", d["nombre"])
            d["num_empleado"] = data.get("num_empleado", d["num_empleado"])
            d["carrera"] = data.get("carrera", d["carrera"])
            return jsonify({"mensaje": "Docente actualizado", "docente": d}), 200

    return jsonify({"error": "Docente no encontrado"}), 404


# --------------------------------------------------
# DELETE
# --------------------------------------------------
@app.route("/docentes/<int:id_docente>", methods=["DELETE"])
def eliminar_docente(id_docente):
    for d in docentes:
        if d["id"] == id_docente:
            docentes.remove(d)
            return jsonify({"mensaje": "Docente eliminado"}), 200

    return jsonify({"error": "Docente no encontrado"}), 404


# --------------------------------------------------
# EXPORTAR JSON
# --------------------------------------------------
@app.route("/exportar/json", methods=["GET"])
def exportar_json():
    json_data = json.dumps(docentes, ensure_ascii=False, indent=4)
    return app.response_class(
        response=json_data,
        status=200,
        mimetype="application/json"
    )


# --------------------------------------------------
# EXPORTAR YAML
# --------------------------------------------------
@app.route("/exportar/yaml", methods=["GET"])
def exportar_yaml():
    yaml_data = yaml.dump(docentes, allow_unicode=True)
    return app.response_class(
        response=yaml_data,
        status=200,
        mimetype="text/yaml"
    )


# --------------------------------------------------
# EXPORTAR XML
# --------------------------------------------------
@app.route("/exportar/xml", methods=["GET"])
def exportar_xml():
    xml_data = dicttoxml(docentes, custom_root="docentes", attr_type=False)
    return app.response_class(
        response=xml_data,
        status=200,
        mimetype="application/xml"
    )


if __name__ == "__main__":
    app.run(debug=True)
