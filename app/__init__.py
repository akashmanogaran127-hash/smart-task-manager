from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO
from app.config import Config

db = SQLAlchemy()
socketio = SocketIO(cors_allowed_origins="*", async_mode="eventlet")

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    
    db.init_app(app)
    socketio.init_app(app)

    
    from app.routes.auth import auth_bp
    from app.routes.task import task_bp

   
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    return app