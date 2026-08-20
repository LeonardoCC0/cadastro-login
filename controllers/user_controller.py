from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from models.user_model import UserModel

class UserController:

    @staticmethod
    def register_user(data):
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return{"error": "Nome de usuário e senha são obrigatórios"},400

        hashed_password = generate_password_hash(password)

        if UserModel.create_user(username, hashed_password):
            return{"message": "Usuário registrado com sucesso"},201
        
        return{"error": "Nome de usuário já existe"},400
