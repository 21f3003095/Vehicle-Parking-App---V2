from flask import Flask
from application.database import db
from application.models import Role, User, Parking_lot, Parking_spot, Reservation, Booking_spot
from application.config import LocalDevelopmentConfig
from flask_security import Security, SQLAlchemyUserDatastore, hash_password

def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    datastore = SQLAlchemyUserDatastore(db, User, Role)
    app.security = Security(app, datastore)
    app.app_context().push()
    return app

app = create_app()

with app.app_context(): 
    db.create_all() 

    app.security.datastore.find_or_create_role(name='admin', description='Administrator role')
    app.security.datastore.find_or_create_role(name='user', description='User role')

    if not app.security.datastore.find_user(email="admin@admin.com"):
        app.security.datastore.create_user(email="admin@admin.com",
                                            username="admin",
                                            password=hash_password("admin"),
                                            name="Admin",
                                            address="Admin Address",
                                            pin_code="000000",
                                            roles=['admin'])
    db.session.commit()

from application.routes import *


if __name__ == "__main__":
    app.run(debug=True)