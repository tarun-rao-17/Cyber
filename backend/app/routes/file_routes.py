from flask import Blueprint, request, jsonify, send_file
from app.models import File, User
from app import db
import jwt, os, io
from werkzeug.utils import secure_filename
from app.utils.security import encrypt_file, decrypt_file
from flask_cors import cross_origin 


file_bp=Blueprint('files', __name__)
SECRET_KEY='SECRET_KEY'
UPLOAD_FOLDER='uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def get_user_from_token(token):
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return User.query.get(payload["user_id"])
    except:
        return None
    



    
    
@file_bp.route('/upload', methods=['POST'])

def upload_file():
    token=request.headers.get('Authorization')
    if not token:
        return jsonify({'message':'Token is missing'}), 401
    user=get_user_from_token(token)
    if not user:
        return jsonify({'message':'Invalid token'}), 401
    
    if "file" not in request.files:
        return jsonify({'message':'No file part in the request'}), 400
    
    file=request.files['file']
    filename=secure_filename(file.filename)
    file_data=file.read()
    encrypted_data=encrypt_file(file_data)
    encrypted_path=os.path.join(UPLOAD_FOLDER, f"{user.id}_{filename}.enc")
    with open(encrypted_path,'wb') as f:
        f.write(encrypted_data)
    new_file=File(filename=filename, encrypted_path=encrypted_path, owner=user)
    db.session.add(new_file)
    db.session.commit()
    return jsonify({'message':'File uploaded successfully'}), 201

@file_bp.route('/list', methods=['GET'])
@cross_origin(origin="http://localhost:5173", headers=["Content-Type", "Authorization"])

def list_files():
    token=request.headers.get('Authorization')
    if not token:
        return jsonify({'message':'Token is missing'}), 401

    user=get_user_from_token(token)
    if not user:
        return jsonify({'message':'Invalid token'}), 401

    files=File.query.filter_by(user_id=user.id).all()
    return jsonify({'files':[{'id':f.id,'filename':f.filename,"uploaded_at":f.upload_date} for f in files]}), 200

@file_bp.route('/download/<int:file_id>', methods=['GET'])

def download_file(file_id):
    token=request.headers.get('Authorization')
    if not token:
        return jsonify({'message':'Token is missing'}), 401

    user=get_user_from_token(token)
    if not user:
        return jsonify({'message':'Invalid token'}), 401

    file=File.query.filter_by(id=file_id, user_id=user.id).first()
    if not file:
        return jsonify({'message':'File not found'}), 404
    with open(file.encrypted_path,'rb') as f:
        encrypted_data=f.read()
    decrypted_data=decrypt_file(encrypted_data)

    return send_file(
        io.BytesIO(decrypted_data),
        download_name=file.filename,
        as_attachment=True
    )

@file_bp.route('/delete/<int:file_id>', methods=['DELETE'])

def delete_file(file_id):
    token=request.headers.get('Authorization')
    if not token:
        return jsonify({'message':'Token is missing'}), 401
    user=get_user_from_token(token)
    if not user:
        return jsonify({'message':'Invalid token'}), 401
    file=File.query.filter_by(id=file_id, user_id=user.id).first()
    if not file:
        return jsonify({'message':'File not found'}), 404
    try:
        os.remove(file.encrypted_path)
    except:
        pass
    db.session.delete(file)
    db.session.commit()
    return jsonify({'message':'File deleted successfully'}), 200



    
    

