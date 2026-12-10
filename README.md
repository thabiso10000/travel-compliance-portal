
# 🏢 Travel Compliance Portal (SaaS MVP)


*https://magenta-llama-d755d5.netlify.app

A full-stack, enterprise-grade web application designed to solve travel cost-containment and policy compliance issues for public sector entities. Inspired by the South African Compensation Fund's tender (TCF 03:2026/27).

## 📖 The Business Problem


<img width="1920" height="1080" alt="Screenshot (3100)" src="https://github.com/user-attachments/assets/e0b3a0c4-5d9e-4e55-9869-991b0bc90c35" />
<img width="1920" height="1080" alt="Screenshot (3101)" src="https://github.com/user-attachments/assets/ac4aa0e8-7b9f-4742-b235-70fb29957427" />
<img width="1920" height="1080" alt="Screenshot (3127)" src="https://github.com/user-attachments/assets/1e370224-66ec-43a9-8357-994c5fd7403f" />



Government entities and large corporations lose millions annually due to unauthorized travel expenses (e.g., employees booking Business Class flights or 5-star hotels when policy dictates Economy or 3-star). 

## 💡 The Solution
This portal acts as an automated "Gatekeeper." It evaluates travel requests against strict company policies in real-time. 
*   **Blocks** non-compliant bookings automatically.
*   **Routes** violation requests to a Manager Dashboard for manual override.
*   **Calculates** agency management fees (profit) in real-time.
*   **Generates** downloadable invoices for government travel costs.

## 🛠️ Tech Stack
*   **Frontend:** HTML5, Tailwind CSS (for modern UI), Vanilla JavaScript (Fetch API)
*   **Backend:** Python (FastAPI, Pydantic)
*   **Database:** SQLite (Relational Database)
*   **Architecture:** RESTful API, Role-Based Access Control (RBAC)

## ✨ Key Features
*   **Role-Based Authentication:** Secure login for Employees (to book) and Managers (to approve exceptions).
*   **Automated Policy Engine:** Backend logic that validates flight duration, rank, and hotel star ratings.
*   **Live Financial Dashboard:** Tracks Agency Profit vs. Client Travel Costs in real-time.
*   **Session Management:** Persistent login states so users don't get logged out on page refresh.
*   **Data Persistence:** All bookings and approvals are permanently saved to an SQLite database.

## ⚙️ How to Run Locally
1. Clone the repository:
   `git clone https://github.com/thabiso10000/travel-compliance-portal.git`
2. Navigate to the directory:
   `cd travel-compliance-portal`
3. Install dependencies:
   `pip install fastapi uvicorn`
4. Start the backend server:
   `python -m uvicorn main:app --reload`
5. Open `index.html` in your browser (or use VS Code Live Server).

## 🔐 Test Accounts
*   **Employee:** Username: `thabiso` | Password: `password123`
*   **Manager:** Username: `manager_boss` | Password: `boss456`
