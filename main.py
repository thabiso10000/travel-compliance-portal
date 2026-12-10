from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- NEW: User Database & Login ---
USERS_DB = {
    "thabiso": {"password": "password123", "role": "employee", "name": "Thabiso (Admin)"},
    "manager_boss": {"password": "boss456", "role": "manager", "name": "Big Boss"}
}

EMPLOYEE_DB = {
    "thabiso": {"name": "Thabiso (Level 8 Admin)", "rank": 8, "max_flight": "Economy", "max_hotel_star": 3},
    "sarah_14": {"name": "Sarah (Level 14 Director)", "rank": 14, "max_flight": "Business", "max_hotel_star": 5}
}
MANAGEMENT_FEE = 150.00

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(req: LoginRequest):
    user = USERS_DB.get(req.username)
    if not user or user["password"] != req.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"status": "SUCCESS", "role": user["role"], "name": user["name"], "username": req.username}
# ----------------------------------

def init_db():
    conn = sqlite3.connect("travel_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_name TEXT,
            flight_class TEXT,
            flight_cost REAL,
            hotel_star INTEGER,
            hotel_cost REAL,
            fee REAL,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

class BookingRequest(BaseModel):
    employee_id: str
    flight_class: str  
    flight_duration_hours: int
    flight_cost: float
    hotel_star: int
    hotel_cost: float

@app.post("/check-booking")
def check_policy(booking: BookingRequest):
    if booking.employee_id not in EMPLOYEE_DB:
        return {"status": "ERROR", "message": "Employee not found."}
    
    employee = EMPLOYEE_DB[booking.employee_id]
    is_blocked = False
    block_reason = ""

    if booking.flight_class == "Business" and employee["max_flight"] == "Economy":
        if booking.flight_duration_hours <= 5:
            is_blocked = True
            block_reason = f"Policy Violation: {employee['name']} is not authorized for Business Class on a {booking.flight_duration_hours}-hour flight."

    if booking.hotel_star > employee["max_hotel_star"]:
        is_blocked = True
        block_reason = f"Policy Violation: {employee['name']} can only book up to {employee['max_hotel_star']}-star hotels."

    conn = sqlite3.connect("travel_data.db")
    cursor = conn.cursor()

    if is_blocked:
        cursor.execute("""
            INSERT INTO bookings (employee_name, flight_class, flight_cost, hotel_star, hotel_cost, fee, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (employee["name"], booking.flight_class, booking.flight_cost, booking.hotel_star, booking.hotel_cost, MANAGEMENT_FEE, "PENDING"))
        conn.commit()
        conn.close()
        return {"status": "BLOCKED", "reason": block_reason, "message": "Sent to Manager for Approval"}
    else:
        cursor.execute("""
            INSERT INTO bookings (employee_name, flight_class, flight_cost, hotel_star, hotel_cost, fee, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (employee["name"], booking.flight_class, booking.flight_cost, booking.hotel_star, booking.hotel_cost, MANAGEMENT_FEE, "APPROVED"))
        conn.commit()
        conn.close()
        return {"status": "SUCCESS", "message": f"Booking Approved for {employee['name']}!", "fee_charged": MANAGEMENT_FEE}

@app.get("/invoice-report")
def get_invoice_report():
    conn = sqlite3.connect("travel_data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(fee) FROM bookings WHERE status = 'APPROVED'")
    total_profit = cursor.fetchone()[0] or 0.0
    cursor.execute("SELECT SUM(flight_cost + hotel_cost) FROM bookings WHERE status = 'APPROVED'")
    total_travel_cost = cursor.fetchone()[0] or 0.0
    cursor.execute("SELECT employee_name, flight_class, flight_cost, hotel_star, hotel_cost, fee FROM bookings WHERE status = 'APPROVED'")
    rows = cursor.fetchall()
    cursor.execute("SELECT id, employee_name, flight_class FROM bookings WHERE status = 'PENDING'")
    pending_rows = cursor.fetchall()
    conn.close()

    history = [{"employee_name": row[0], "flight_class": row[1], "flight_cost": row[2], "hotel_star": row[3], "hotel_cost": row[4], "fee": row[5]} for row in rows]
    pending = [{"id": row[0], "employee_name": row[1], "flight_class": row[2]} for row in pending_rows]

    return {"total_profit": total_profit, "total_travel_cost": total_travel_cost, "history": history, "pending": pending}

@app.post("/approve-booking/{booking_id}")
def approve_booking(booking_id: int):
    conn = sqlite3.connect("travel_data.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE bookings SET status = 'APPROVED' WHERE id = ?", (booking_id,))
    conn.commit()
    conn.close()
    return {"message": "Booking Approved by Manager!"}

@app.get("/")
def home():
    return {"message": "Travel Compliance System is Online!"}