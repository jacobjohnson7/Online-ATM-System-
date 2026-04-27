# NEXUS ATM - Premium Django Web Application

NEXUS ATM is a fully functional, premium-designed ATM web application built with Django. It features a modern, glassmorphic UI, mimicking a state-of-the-art digital banking experience. The project is split into two distinct portals: a secure User Dashboard for ATM operations and a powerful Admin Portal for account management.

## 🚀 Features

### User Portal (ATM Interface)
* **Secure Login**: Users authenticate using their unique Account Number and 4-digit PIN.
* **Animated Balance**: The total balance smoothly animates upon login for a premium feel.
* **Banking Operations**: Perform core ATM tasks like:
  * **Withdrawals**: Custom amounts with validation against available funds.
  * **Deposits**: Add funds to the account instantly.
  * **PIN Change**: Securely update the 4-digit PIN.
* **Quick Cash**: Instantly withdraw preset amounts ($20, $40, $60, $100, $200, $500) via a single click.
* **Recent Activity**: View a detailed, color-coded transaction history indicating deposits (income) and withdrawals (debits).
* **24/7 Live Support Widget**: An integrated UI card for customer assistance.

### Admin Portal (Management Interface)
* **Sidebar Navigation**: A professional, sidebar-driven dashboard for easy management.
* **Overview & Filtering**: View all system-wide transactions with the ability to filter by "Today", "Last 30 Days", or "All Time".
* **Account Creation**: A dedicated form to register new users, assigning an initial balance, username, and account number.
* **Account Management**: View all registered users and control their account status.
  * **Freeze/Unfreeze**: Temporarily disable an account. Frozen users are blocked from logging in.
  * **Close Account**: Permanently deactivate an account.

## 🛠️ Technology Stack
* **Backend**: Django (Python)
* **Frontend**: HTML5, Vanilla CSS3 (Custom Glassmorphism Design)
* **Database**: SQLite3 (Default for Development)
* **Icons**: FontAwesome

## ⚙️ Installation & Setup

1. **Prerequisites**: Ensure you have Python and Django installed on your system.
   ```bash
   pip install django
   ```

2. **Navigate to the Project Directory**:
   ```bash
   cd e:/intern/django/atm
   ```

3. **Apply Database Migrations**:
   Run the following commands to set up the SQLite database and schemas.
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a Superuser (Admin)**:
   To access the Admin Portal, create a Django superuser.
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**:
   * **User Portal**: `http://127.0.0.1:8000/`
   * **Admin Portal**: `http://127.0.0.1:8000/admin_login/`

## 🎨 Design Philosophy
The UI was meticulously crafted to deliver a "WOW" factor. It heavily utilizes modern web design trends:
* **Dark Mode Aesthetics**: Deep navy and dark slate backgrounds (`#111827`, `#1f2937`).
* **Vibrant Accents**: Mint green (`#2dd4bf`) highlights and gradients for active states and positive balances.
* **Modern Typography**: Utilizing the 'Inter' font family for clean, highly legible text.
* **Micro-animations**: Smooth hover transitions on buttons and dynamic count-up animations for balance displays.

---
*Developed as a premium Django project.*
