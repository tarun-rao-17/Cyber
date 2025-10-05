from app import db
from datetime import datetime, timezone

class User(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String(150), unique=True, nullable=False)
    pass_hash=db.Column(db.String(256), nullable=False)
    files=db.relationship('File', backref='owner', lazy=True)

class File(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    filename=db.Column(db.String(200), nullable=False)
    upload_date=db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    encrypted_path=db.Column(db.String(512), nullable=False)
    user_id=db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)



