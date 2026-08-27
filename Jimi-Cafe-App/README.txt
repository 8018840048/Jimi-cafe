JIMI CAFE — MOBILE ORDERING APP

1) Open PowerShell in this folder.
2) Create virtual environment:
   python -m venv .venv
3) Activate it:
   .venv\Scripts\Activate.ps1
4) Install:
   pip install -r requirements.txt
5) Create database:
   python manage.py makemigrations
   python manage.py migrate
6) Create admin:
   python manage.py createsuperuser
7) Set starter menu + PhonePe:
   python manage.py seed_jimi_cafe
8) Run:
   python manage.py runserver

PC only:
   http://127.0.0.1:8000/

Phone on same Wi-Fi/hotspot:
   python manage.py runserver 0.0.0.0:8000
   Then open http://YOUR-PC-IP:8000/ on the phone.

ADMIN:
   http://127.0.0.1:8000/admin/

Add MenuItem records with the real prices.
Add ONE PaymentSettings record and enter:
- PhonePe number
- Google Pay number
- QR code image
- Delivery charge

ORDER FEATURES:
- Mobile responsive menu
- Morning / tea-time / evening / Sunday special menu labels
- Quantity selection
- Customer name, phone and address
- Cash, PhonePe, Google Pay, QR payment choices
- Payment reference/UTR field
- Order number
- Admin can change status: Pending, Confirmed, Preparing, Out for delivery, Delivered, Cancelled
- Customer can track order by order number

IMPORTANT:
The included menu prices are 0 until you set real prices in Admin.
For internet/public deployment, do not use Django's development server. Use a proper hosting/server setup and HTTPS.


CURRENT USER DETAILS CONFIGURED:
PhonePe: 8018840048
Morning items: ₹10 each piece
Tea-time (10–11 AM): ₹10 each piece
Evening prices: NOT YET SET — add later in Admin.
