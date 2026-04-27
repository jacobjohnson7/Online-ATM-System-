from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Account, Transaction
from decimal import Decimal

# Helper to check if user is admin
def is_admin(user):
    return user.is_authenticated and user.is_staff

# --- ATM USER VIEWS ---

def get_current_account(request):
    account_number = request.session.get('account_number')
    if account_number:
        try:
            return Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            return None
    return None

def index(request):
    if request.method == 'POST':
        account_number = request.POST.get('account_number')
        pin = request.POST.get('pin')
        try:
            account = Account.objects.get(account_number=account_number, pin=pin)
            if account.status == 'Frozen':
                messages.error(request, 'This account is currently frozen. Please contact support.')
                return redirect('index')
            elif account.status == 'Closed':
                messages.error(request, 'This account has been closed.')
                return redirect('index')
                
            request.session['account_number'] = account.account_number
            return redirect('dashboard')
        except Account.DoesNotExist:
            messages.error(request, 'Invalid Account Number or PIN')
            return redirect('index')
    return render(request, 'index.html')

def dashboard(request):
    account = get_current_account(request)
    if not account:
        return redirect('index')
    transactions = Transaction.objects.filter(account=account).order_by('-timestamp')[:5]
    return render(request, 'dashboard.html', {'account': account, 'transactions': transactions})

def withdraw(request):
    account = get_current_account(request)
    if not account:
        return redirect('index')
    
    if request.method == 'POST':
        amount = Decimal(request.POST.get('amount'))
        if amount > account.balance:
            messages.error(request, 'Insufficient funds!')
        elif amount <= 0:
            messages.error(request, 'Please enter a valid amount.')
        else:
            account.balance -= amount
            account.save()
            Transaction.objects.create(account=account, transaction_type='Withdrawal', amount=amount)
            messages.success(request, f'Successfully withdrawn ${amount}')
            return redirect('dashboard')
    
    return render(request, 'withdraw.html', {'account': account})

def deposit(request):
    account = get_current_account(request)
    if not account:
        return redirect('index')
    
    if request.method == 'POST':
        amount = Decimal(request.POST.get('amount'))
        if amount <= 0:
            messages.error(request, 'Please enter a valid amount.')
        else:
            account.balance += amount
            account.save()
            Transaction.objects.create(account=account, transaction_type='Deposit', amount=amount)
            messages.success(request, f'Successfully deposited ${amount}')
            return redirect('dashboard')
            
    return render(request, 'deposit.html', {'account': account})

def change_pin(request):
    account = get_current_account(request)
    if not account:
        return redirect('index')
        
    if request.method == 'POST':
        old_pin = request.POST.get('old_pin')
        new_pin = request.POST.get('new_pin')
        confirm_pin = request.POST.get('confirm_pin')
        
        if account.pin != old_pin:
            messages.error(request, 'Incorrect current PIN.')
        elif new_pin != confirm_pin:
            messages.error(request, 'New PINs do not match.')
        elif len(new_pin) != 4 or not new_pin.isdigit():
            messages.error(request, 'PIN must be exactly 4 digits.')
        else:
            account.pin = new_pin
            account.save()
            messages.success(request, 'PIN successfully changed!')
            return redirect('dashboard')
            
    return render(request, 'change_pin.html', {'account': account})

def logout_view(request):
    if 'account_number' in request.session:
        del request.session['account_number']
    messages.success(request, 'Logged out successfully.')
    return redirect('index')

# --- ADMIN VIEWS ---

def admin_login(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        pwd = request.POST.get('password')
        user = authenticate(request, username=uname, password=pwd)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid admin credentials')
    return render(request, 'admin_login.html')

from django.utils import timezone
from datetime import timedelta

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_dashboard(request):
    filter_type = request.GET.get('filter', 'all')
    transactions = Transaction.objects.all().order_by('-timestamp')
    
    if filter_type == 'today':
        today = timezone.now().date()
        transactions = transactions.filter(timestamp__date=today)
    elif filter_type == 'last_month':
        last_month = timezone.now() - timedelta(days=30)
        transactions = transactions.filter(timestamp__gte=last_month)
        
    accounts = Account.objects.all()
    return render(request, 'admin_dashboard.html', {
        'accounts': accounts, 
        'transactions': transactions[:50],
        'current_filter': filter_type
    })

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_add_account(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        account_number = request.POST.get('account_number')
        name = request.POST.get('name')
        pin = request.POST.get('pin')
        balance = request.POST.get('balance', 0)
        
        if len(pin) != 4 or not pin.isdigit():
            messages.error(request, 'PIN must be exactly 4 digits.')
        elif Account.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif Account.objects.filter(account_number=account_number).exists():
            messages.error(request, 'Account Number already exists.')
        else:
            Account.objects.create(username=username, account_number=account_number, name=name, pin=pin, balance=balance)
            messages.success(request, f'Account {username} for {name} created successfully!')
            return redirect('admin_manage_accounts')
            
    return render(request, 'admin_add_account.html')

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_manage_accounts(request):
    accounts = Account.objects.exclude(status='Closed')
    return render(request, 'admin_manage_accounts.html', {'accounts': accounts})

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_freeze_account(request, account_id):
    account = Account.objects.get(id=account_id)
    account.status = 'Frozen'
    account.save()
    messages.success(request, f'Account {account.account_number} frozen.')
    return redirect('admin_manage_accounts')

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_unfreeze_account(request, account_id):
    account = Account.objects.get(id=account_id)
    account.status = 'Active'
    account.save()
    messages.success(request, f'Account {account.account_number} unfrozen.')
    return redirect('admin_manage_accounts')

@user_passes_test(is_admin, login_url='/admin_login/')
def admin_close_account(request, account_id):
    account = Account.objects.get(id=account_id)
    account.status = 'Closed'
    account.save()
    messages.success(request, f'Account {account.account_number} closed permanently.')
    return redirect('admin_manage_accounts')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')
