# Vehicle Parking Management System (V2)

**A full-stack vehicle parking application for managing parking lots, tracking spot availability, handling reservations, and monitoring parking operations.**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask-black?logo=flask)](https://flask.palletsprojects.com/)
[![Vue.js](https://img.shields.io/badge/Frontend-Vue%203-42b883?logo=vuedotjs)](https://vuejs.org/)
[![Vite](https://img.shields.io/badge/Build-Vite-646cff?logo=vite)](https://vite.dev/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003b57?logo=sqlite)](https://www.sqlite.org/)

## Overview

Vehicle Parking Management System V2 is a web application designed to manage parking facilities through separate user and administrator workflows.

Users can create an account, browse parking lots, book an available spot, and view their reservation details. Administrators can manage parking lots and users, while reviewing parking availability and revenue summaries.

The application uses a Flask REST API for backend operations and a Vue 3 single-page frontend built with Vite.

## Key Features

### User features

- User registration and login.
- Browse parking lots with location, pricing, and spot availability.
- Book an available parking spot and provide vehicle details.
- Release a booked spot when leaving.
- Calculate parking charges based on the parking duration and hourly rate.
- View reservation history and active bookings.

### Administrator features

- View and manage parking lots.
- Add parking lots with address, PIN code, hourly price, and number of spots.
- Update and delete parking lot information.
- Prevent deletion of lots that contain occupied spots.
- View registered users.
- Review parking occupancy, availability, and revenue summaries.

### Additional functionality

- Password hashing for stored user passwords.
- Redis integration for caching and summary data.
- Scheduled daily reminder emails for users without a booking that day.
- Dashboard visualizations using Chart.js and Vue Chart.js.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Vue 3, Vite, Vue Router, Vuex |
| UI | Bootstrap 5, Tailwind CSS |
| HTTP communication | Axios |
| Charts | Chart.js, Vue Chart.js |
| Backend | Python, Flask, Flask-CORS |
| Database / ORM | SQLite, Flask-SQLAlchemy, SQLAlchemy |
| Caching | Redis, Flask-Caching |
| Scheduling and email | Schedule, Python SMTP libraries |

## Application Architecture

```text
Vue 3 Frontend
      |
      | Axios / REST API
      v
Flask Backend
      |
      +------ SQLite Database
      |
      +------ Redis Cache
      |
      +------ Scheduled Email Reminders
```

## Project Structure

```text
Vehicle-Parking-App---V2/
├── app.py
├── requirements.txt
└── vehicle-parking-frontend-vite/
    ├── package.json
    ├── package-lock.json
    ├── vite.config.js
    └── src/
        ├── components/
        │   ├── Alert.vue
        │   ├── BarChart.vue
        │   ├── BookingForm.vue
        │   ├── DoughnutChart.vue
        │   ├── NavBar.vue
        │   ├── ParkingLotCard.vue
        │   ├── SummaryCard.vue
        │   └── UserTable.vue
        ├── plugins/
        │   └── axios.js
        ├── router/
        │   └── index.js
        ├── store/
        │   └── index.js
        └── views/
            ├── AdminDashboard.vue
            ├── BookNow.vue
            ├── DashBoard.vue
            ├── LogIn.vue
            ├── ParkingLots.vue
            ├── RegisTer.vue
            └── SummAry.vue
```

## Getting Started

### Prerequisites

Install the following before running the application:

- Python 3
- Node.js and npm
- Redis server

### 1. Clone the repository

```bash
git clone https://github.com/21f3003095/Vehicle-Parking-App---V2.git
cd Vehicle-Parking-App---V2
```

### 2. Set up the backend

Create and activate a virtual environment:

```bash
python -m venv venv
```

macOS / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\\Scripts\\activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Start Redis locally using your operating system's Redis service or Redis installation. The current backend configuration expects Redis at `localhost:6379`.

Run the Flask application:

```bash
python app.py
```

The backend starts with Flask's development server. The application code uses a local SQLite database.

### 3. Set up the frontend

Open a second terminal:

```bash
cd vehicle-parking-frontend-vite
npm install
npm run dev
```

Open the local URL printed by Vite in your terminal.

To create a production frontend build:

```bash
npm run build
```

## API Overview

The Flask backend exposes REST endpoints for the core application workflows.

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/register` | POST | Register a user |
| `/api/login` | POST | Authenticate a user |
| `/api/lots` | GET | Retrieve parking lots |
| `/api/lots` | POST | Create a parking lot |
| `/api/lots/<lot_id>` | PUT | Update a parking lot |
| `/api/lots/<lot_id>` | DELETE | Delete a parking lot |
| `/api/book` | POST | Book an available spot |
| `/api/release/<reservation_id>` | POST | Release a reservation |
| `/api/reservations/<user_id>` | GET | Retrieve a user's reservations |
| `/api/admin/summary` | GET | Retrieve parking lot summary data |
| `/api/users` | GET | Retrieve user records |

## Data Model

The backend defines four main database entities:

- **User** – Account details, contact information, and administrator status.
- **ParkingLot** – Lot name, address, PIN code, hourly price, and total number of spots.
- **ParkingSpot** – Individual spot and its availability status.
- **Reservation** – User, spot, vehicle number, parking timestamps, and calculated parking cost.

## Notes & Security

- The backend currently uses local SQLite and expects Redis to be available on `localhost:6379`.
- The frontend API configuration may need to be adjusted when running the backend on a different host or port.
- This repository contains development-oriented configuration. Before deploying publicly, move all secrets and email credentials out of source code and into environment variables, use a strong secret key, configure appropriate CORS origins, and disable Flask debug mode.
- Do not reuse any credentials that may have been committed to the repository. Rotate exposed credentials before deployment.

## Future Improvements

- Add stronger server-side authorization checks for administrator-only operations.
- Move application secrets and service configuration into environment variables.
- Add automated tests for booking, release, pricing, and administrator workflows.
- Add production deployment configuration and database migration management.

## Author

**Rishav Sagar** · [GitHub](https://github.com/21f3003095)
