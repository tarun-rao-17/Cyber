from flask import Blueprint, request, jsonify
from app.utils.security import hash_password, check_password

from app.models import User
from app import db
from datetime import datetime, timedelta,timezone
import jwt

auth_bp = Blueprint('auth', __name__)
SECRET_KEY='SECRET_KEY'

@auth_bp.route('/register', methods=['POST'])

def register():
    data=request.get_json()
    username=data.get('username')
    password=data.get('password')


    if User.query.filter_by(username=username).first():
        return jsonify({'message':'Username already exists'}), 400

    new_user=User(username=username, pass_hash=hash_password(password))
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message':'User registered successfully'}), 201
@auth_bp.route('/login', methods=['POST'])

def login():
    data=request.get_json()
    username=data.get('username')
    password=data.get('password')

    user=User.query.filter_by(username=username).first()
    if not user or not check_password(password, user.pass_hash):
        return jsonify({'message':'Invalid credentials'}), 401
    

    token=jwt.encode({'user_id':user.id,'exp': datetime.now(timezone.utc) + timedelta(hours=1)
                      }, SECRET_KEY, algorithm='HS256')
    

    return jsonify({'token':token}), 200


