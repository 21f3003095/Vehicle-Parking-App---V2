# from app import app
import uuid
from application.database import db
from flask_security import UserMixin, RoleMixin
# from werkzeug.security import generate_password_hash
from datetime import datetime

# db = SQLAlchemy(app)

class User(db.Model, UserMixin, RoleMixin):
      id = db.Column(db.Integer, primary_key=True)
      username = db.Column(db.String(80), unique=True, nullable=False)
      email = db.Column(db.String(120), unique=True, nullable=False)
      password = db.Column(db.String(256), nullable=False)
      fs_uniquifier = db.Column(db.String(64), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
      active = db.Column(db.Boolean, default=True)
      is_admin = db.Column(db.Boolean, default=False)
      address = db.Column(db.Text)
      pin_code = db.Column(db.String(10))
      name = db.Column(db.String(100))
      roles = db.relationship('Role', backref='bearer', secondary= 'users_roles')

      reservations = db.relationship('Reservation', backref='user', lazy=True, cascade="all, delete-orphan")
      booking_spots = db.relationship('Booking_spot', backref='user', lazy=True, cascade="all, delete-orphan")


class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(255))

class UsersRoles(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))

class Parking_lot(db.Model):
      id = db.Column(db.Integer, primary_key=True)
      name = db.Column(db.String(32), unique=True)
      address = db.Column(db.String(128), nullable=False)
      pin_code = db.Column(db.String(6), nullable=False)
      price_per_hour = db.Column(db.Float, nullable=False)
      max_no_spot = db.Column(db.Integer, nullable=False) 

      parking_spots = db.relationship('Parking_spot', backref='parking_lot', lazy=True, cascade="all, delete", passive_deletes=True)

class Parking_spot(db.Model):
      id = db.Column(db.Integer, primary_key=True)
      parking_lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.id'), nullable=False)
      status = db.Column(db.String(1), nullable=False, default='A')

      booking_spots = db.relationship('Booking_spot', backref='parking_spot', lazy=True, cascade='all, delete-orphan')
      reservations = db.relationship('Reservation', backref='spot', cascade="all, delete", passive_deletes=True)

class Reservation(db.Model):
      id = db.Column(db.Integer, primary_key=True)
      parking_spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id', ondelete='CASCADE'), nullable=False)
      user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
      parking_tstamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
      leaving_tstamp = db.Column(db.DateTime, nullable=True)
      cost_per_time = db.Column(db.Float, nullable=True)
      vehicle_number = db.Column(db.String(10), nullable=True)


class Booking_spot(db.Model):
      id = db.Column(db.Integer, primary_key=True)
      parking_spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id', ondelete='CASCADE'), nullable=False)
      user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), nullable=False)
      vehicle_number = db.Column(db.String(20), nullable=True)
      booking_time = db.Column(db.DateTime, default=datetime.utcnow)


# with app.app_context():
#     db.create_all()
#     admin= User.query.filter_by(is_admin=True).first()
#     if not admin:
#         password_hash= generate_password_hash('admin')
#         admin= User(username='admin', password=password_hash, email='admin@example.com', is_admin=True)
#         db.session.add(admin)
#         db.session.commit()