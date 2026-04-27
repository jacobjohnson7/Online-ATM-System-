from django.urls import path
from . import views

urlpatterns = [
    # ATM User Routes
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('deposit/', views.deposit, name='deposit'),
    path('change_pin/', views.change_pin, name='change_pin'),
    path('logout/', views.logout_view, name='logout'),

    # Admin Routes
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin_add_account/', views.admin_add_account, name='admin_add_account'),
    path('admin_manage_accounts/', views.admin_manage_accounts, name='admin_manage_accounts'),
    path('admin_freeze_account/<int:account_id>/', views.admin_freeze_account, name='admin_freeze_account'),
    path('admin_unfreeze_account/<int:account_id>/', views.admin_unfreeze_account, name='admin_unfreeze_account'),
    path('admin_close_account/<int:account_id>/', views.admin_close_account, name='admin_close_account'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
]