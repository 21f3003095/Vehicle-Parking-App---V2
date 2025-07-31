from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timezone
from flask_cors import CORS
from redis import Redis
from flask_caching import Cache
import math 
import os

# --- App setup ---
app = Flask(__name__)
CORS(app)

redis_client = Redis(host='localhost', port=6379, decode_responses=True)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'secretkey'
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_HOST'] = 'localhost'
app.config['CACHE_REDIS_PORT'] = 6379
cache = Cache(app)

db = SQLAlchemy(app)

# --- Models ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120))
    address = db.Column(db.String(200))
    pin_code = db.Column(db.String(10))
    is_admin = db.Column(db.Boolean, default=False)
    reservations = db.relationship('Reservation', backref='user', lazy=True)

class ParkingLot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    address = db.Column(db.String(200))
    pin_code = db.Column(db.String(10))
    price_per_hour = db.Column(db.Float)
    number_of_spots = db.Column(db.Integer)
    spots = db.relationship('ParkingSpot', backref='lot', lazy=True)

class ParkingSpot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.id'), nullable=False)
    status = db.Column(db.String(1), default='A')
    reservations = db.relationship('Reservation', backref='spot', lazy=True)

class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    parking_timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    leaving_timestamp = db.Column(db.DateTime, nullable=True)
    parking_cost = db.Column(db.Float, nullable=True)
    vehicle_number = db.Column(db.String(20))

# --- Auth ---
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists'}), 409

    user = User(
        username=data['username'],
        password=generate_password_hash(data['password']),
        email=data.get('email', ''),
        address=data.get('address', ''),
        pin_code=data.get('pincode', ''),
        is_admin=False
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'Registered successfully'})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data['username']).first()
    if user and check_password_hash(user.password, data['password']):
        return jsonify({'message': 'Login success', 'user_id': user.id, 'is_admin': user.is_admin})
    return jsonify({'message': 'Invalid credentials'}), 401

# --- Parking Lot APIs ---
@app.route('/api/lots', methods=['GET'])
def get_lots():
    lots = ParkingLot.query.all()
    return jsonify([{
        'id': l.id, 'name': l.name, 'address': l.address,
        'pin_code': l.pin_code, 'price_per_hour': l.price_per_hour,
        'number_of_spots': l.number_of_spots,
        'available_spots': sum(1 for s in l.spots if s.status == 'A')
    } for l in lots])

@app.route('/api/lots', methods=['POST'])
def create_lot():
    data = request.json
    lot = ParkingLot(
        name=data['name'], address=data['address'], pin_code=data['pin_code'],
        price_per_hour=data['price_per_hour'], number_of_spots=data['number_of_spots']
    )
    db.session.add(lot)
    db.session.commit()
    for _ in range(lot.number_of_spots):
        db.session.add(ParkingSpot(lot_id=lot.id, status='A'))
    db.session.commit()
    return jsonify({'message': 'Lot created'})

@app.route('/api/lots/<int:lot_id>', methods=['DELETE'])
def delete_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    if any(spot.status == 'O' for spot in lot.spots):
        return jsonify({'message': 'Cannot delete. Spots occupied'}), 400

    spot_ids = [s.id for s in lot.spots]
    Reservation.query.filter(Reservation.spot_id.in_(spot_ids)).delete(synchronize_session=False)
    for s in lot.spots:
        db.session.delete(s)
    db.session.delete(lot)
    db.session.commit()
    return jsonify({'message': 'Lot deleted'})

@app.route('/api/lots/<int:lot_id>', methods=['PUT'])
def update_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    data = request.json
    lot.name = data.get('name', lot.name)
    lot.address = data.get('address', lot.address)
    lot.pin_code = data.get('pin_code', lot.pin_code)
    lot.price_per_hour = data.get('price_per_hour', lot.price_per_hour)
    lot.number_of_spots = data.get('number_of_spots', lot.number_of_spots)
    db.session.commit()
    return jsonify({'message': 'Lot updated'})

# --- Booking APIs ---
@app.route('/api/book', methods=['POST'])
def book():
    data = request.json
    spot = ParkingSpot.query.filter_by(lot_id=data['lot_id'], status='A').first()
    if not spot:
        return jsonify({'message': 'No available spots'}), 400

    spot.status = 'O'
    reservation = Reservation(
        spot_id=spot.id,
        user_id=data['user_id'],
        vehicle_number=data.get('vehicle_number')
    )
    db.session.add(reservation)
    db.session.commit()
    return jsonify({'message': 'Spot booked', 'reservation_id': reservation.id, 'spot_id': spot.id}), 201

@app.route('/api/release/<int:reservation_id>', methods=['POST'])
def release(reservation_id):
    reservation = Reservation.query.get_or_404(reservation_id)
    if reservation.leaving_timestamp:
        return jsonify({'message': 'This reservation has already been closed'}), 400

    if reservation.parking_timestamp.tzinfo is None:
        parking_time = reservation.parking_timestamp.replace(tzinfo=timezone.utc)
    else:
        parking_time = reservation.parking_timestamp

    reservation.leaving_timestamp = datetime.now(timezone.utc)
    spot = ParkingSpot.query.get(reservation.spot_id)
    lot = ParkingLot.query.get(spot.lot_id)

    duration = reservation.leaving_timestamp - parking_time
    duration_in_hours = math.ceil(duration.total_seconds() / 3600)
    reservation.parking_cost = duration_in_hours * lot.price_per_hour
    spot.status = 'A'
    db.session.commit()

    return jsonify({'message': 'Spot released', 'total_cost': reservation.parking_cost})

# --- User Reservations ---
@app.route('/api/reservations/<int:user_id>', methods=['GET'])
def user_reservations(user_id):
    reservations = Reservation.query.filter_by(user_id=user_id).order_by(Reservation.parking_timestamp.desc()).all()
    return jsonify([{
        'id': r.id,
        'spot_id': r.spot_id,
        'lot_name': r.spot.lot.name,
        'start_time': r.parking_timestamp.isoformat(),
        'end_time': r.leaving_timestamp.isoformat() if r.leaving_timestamp else 'Active',
        'cost': r.parking_cost
    } for r in reservations])

# --- Admin Summary ---
@app.route('/api/admin/summary', methods=['GET'])
def admin_summary():
    cached = redis_client.get('admin_summary')
    lots = ParkingLot.query.all()
    summary = []
    for lot in lots:
        occupied = sum(1 for s in lot.spots if s.status == 'O')
        revenue = db.session.query(db.func.sum(Reservation.parking_cost)).join(ParkingSpot).filter(
            ParkingSpot.lot_id == lot.id,
            Reservation.leaving_timestamp.isnot(None)
        ).scalar() or 0.0
        summary.append({
            'lot_id': lot.id,
            'lot_name': lot.name,
            'total_spots': lot.number_of_spots,
            'available': lot.number_of_spots - occupied,
            'occupied': occupied,
            'total_revenue': round(revenue, 2)
        })
    redis_client.setex('admin_summary', 60, str(summary))
    return jsonify(summary)

@app.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    user_list = [{
        'id': u.id,
        'username': u.username,
        'email': u.email,
        'address': u.address,
        'pin_code': u.pin_code,
        'is_admin': u.is_admin
    } for u in users]
    return jsonify(user_list)

# --- Daily Reminder Scheduler ---
import schedule
import time
import threading
import smtplib
from email.mime.text import MIMEText

def send_reminder_email(to_email, username):
    subject = "Parking Reminder"
    body = f"Hi {username},\n\nDon’t forget to book your parking spot today.\n\nRegards,\nVehicle Parking App"
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = "rishavonline24@gmail.com"
    msg["To"] = to_email

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login("rishavonline24@gmail.com", "vpjx pfih bmgw ywkb")
            server.sendmail(msg["From"], [msg["To"]], msg.as_string())
            print(f"Reminder sent to {to_email}")
    except Exception as e:
        print(f"Error sending email: {e}")

def send_daily_reminders():
    with app.app_context():  # ✅ FIXED: Ensures access to DB context
        users = User.query.all()
        for user in users:
            has_booking_today = Reservation.query.filter(
                Reservation.user_id == user.id,
                db.func.date(Reservation.parking_timestamp) == datetime.utcnow().date()
            ).first()
            if not has_booking_today and user.email:
                send_reminder_email(user.email, user.username)

def start_scheduler():
    schedule.every().day.at("05:35").do(send_daily_reminders)
    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(60)
    thread = threading.Thread(target=run_scheduler)
    thread.daemon = True
    thread.start()

# --- App Entry Point ---
if __name__ == '__main__':
    with app.app_context():
        if not os.path.exists('instance/parking.db'):
            print("Database not found, creating tables and admin user...")
            db.create_all()
            if not User.query.filter_by(username='admin').first():
                admin = User(username='admin', password=generate_password_hash('admin'), is_admin=True)
                db.session.add(admin)
                db.session.commit()
                print("Admin user created.")
        start_scheduler()
    app.run(debug=True)
