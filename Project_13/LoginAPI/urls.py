
from django.urls import path
from . import views

urlpatterns = [
    # نمایش صفحه ورود کاربران
    path('', views.login_page, name='login_page'),

    # سرویس بررسی اطلاعات ورود
    path('login/', views.login, name='login'),
]