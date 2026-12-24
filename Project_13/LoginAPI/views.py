
import json

from pathlib import Path
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render

from .database.db_manager import DatabaseManager


# تعیین مسیر پایگاه داده
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "UserDB.db"

# ایجاد شیء مدیریت پایگاه داده
database_manager = DatabaseManager(DATABASE_PATH)


# نمایش صفحه ورود کاربران
def login_page(request):
    return render(request, "LoginAPI/login.html")


# بررسی اطلاعات ورود کاربر از طریق Web API
@csrf_exempt
@require_POST
def login(request):

    # دریافت اطلاعات ورودی کاربر
    try:
        data = json.loads(request.body)

    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"success": False, "message": "Invalid JSON"},
            status=400
        )

    # بررسی ساختار داده دریافتی
    if not isinstance(data, dict):
        return JsonResponse(
            {"success": False, "message": "Invalid data format"},
            status=400
        )

    username = data.get("username")
    password = data.get("password")

    # بررسی متنی بودن نام کاربری و رمز عبور
    if not isinstance(username, str) or not isinstance(password, str):
        return JsonResponse(
            {"success": False, "message": "Username and password must be text"},
            status=400
        )

    # حذف فاصله‌های ابتدا و انتهای نام کاربری
    username = username.strip()

    # بررسی خالی نبودن اطلاعات
    if not username or not password:
        return JsonResponse(
            {"success": False, "message": "Username and password are required"},
            status=400
        )

    # محدود کردن طول اطلاعات ورودی
    if len(username) > 150 or len(password) > 128:
        return JsonResponse(
            {"success": False, "message": "Input is too long"},
            status=400
        )

    # جست‌وجوی کاربر از طریق کلاس مدیریت پایگاه داده
    try:
        user = database_manager.find_user(username, password)

    except RuntimeError:
        return JsonResponse(
            {"success": False, "message": "Database error"},
            status=500
        )

    # بررسی نتیجه ورود
    if user is not None:
        return JsonResponse({
            "success": True,
            "message": "Login successful",
            "username": user[1]
        })

    return JsonResponse(
        {
            "success": False,
            "message": "Invalid username or password"
        },
        status=401
    )
