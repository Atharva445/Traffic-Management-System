from flask import Flask
from flask_cors import CORS
from routes.traffic_routes import traffic_bp

app = Flask(__name__)
CORS(app)

# register routes
app.register_blueprint(traffic_bp, url_prefix="/api/traffic")

if __name__ == "__main__":
    app.run(debug=True, port=5000)