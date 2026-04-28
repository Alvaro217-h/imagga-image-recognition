from flask import jsonify, request, Blueprint
from requests.auth import HTTPBasicAuth
import requests
import os

API_KEY = os.getenv('IMAGGA_API_KEY')
API_SECRET = os.getenv('IMAGGA_API_SECRET')

if not API_KEY or not API_SECRET:
    raise ValueError("Faltan variables de entorno")

upload_image = Blueprint('upload_image', __name__)
# Ruta para la carga y validaciond e la imagen
@upload_image.route('/upload', methods=['POST'])
def upload():
    file = request.files['image']

    print(file)

    # Subir imagen a Imagga
    upload_response = requests.post(
        "https://api.imagga.com/v2/uploads",
        auth=HTTPBasicAuth(API_KEY, API_SECRET),
        files={"image": file}
    )
    # Validacion de respuesta
    upload_data = upload_response.json()

    if "result" not in upload_data:
        return jsonify({
            "error": "Error en upload",
            "detalle": upload_data
        }), 500

    upload_id = upload_response.json()["result"]["upload_id"]

    # Analizar imagen
    tags_response = requests.get(
        "https://api.imagga.com/v2/tags",
        auth=HTTPBasicAuth(API_KEY, API_SECRET),
        params={"image_upload_id": upload_id}
    )

    data = tags_response.json()

    tags = [
        f"{tag['tag']['en']} ({tag['confidence']:.2f}%)"
        for tag in data["result"]["tags"][:5]
    ]

    return jsonify(tags)