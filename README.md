# Travel Compliance Portal (SaaS MVP)

A full-stack web application designed to solve travel cost-containment and policy compliance issues for public sector entities (inspired by the South African Compensation Fund Tender TCF 03:2026/27). 

## 🚀 The Problem
Government and corporate entities often face massive budget leaks because employees book unauthorized Business Class flights and 5-star hotels. 

## 💡 The Solution
This portal acts as an automated "Gatekeeper." It uses a rule-based engine to evaluate booking requests in real-time. 
*   **Blocks** non-compliant bookings.
*   **Routes** violation requests to a Manager Dashboard for manual override.
*   **Calculates** agency management fees (profit) in real-time.
*   **Generates** downloadable invoices for government travel costs.

## 🛠️ Tech Stack
*   **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript
*   **Backend:** Python (FastAPI, Pydantic)
*   **Database:** SQLite (Relational Database)

## ⚙️ How to Run Locally
1. Clone the repository:
   `git clone https://github.com/thabiso10000/travel-compliance-portal.git`
2. Navigate to the folder:
   `cd travel-compliance-portal`
3. Install dependencies:
   `pip install fastapi uvicorn`
4. Start the backend server:
   `python -m uvicorn main:app --reload`
5. Open `index.html` in your browser (or use VS Code Live Server) to view the frontend.

## 📸 Features
*   **Role-Based Workflows:** Employee booking vs. Manager approval.
*   **Live Financial Dashboard:** Tracks Agency Profit vs. Client Travel Costs.
*   **Persistent Data:** All bookings and approvals are saved in the SQLite database.