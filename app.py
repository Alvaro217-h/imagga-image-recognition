from flask import Flask, render_template
from dotenv import load_dotenv
#crear app
def create_app():
    load_dotenv()
    app = Flask(__name__)
#importar rutas
    from routes.upload_image import upload_image

    app.register_blueprint(upload_image)
#definir ruta inical
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

