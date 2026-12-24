
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # اتصال مسیرهای اپلیکیشن LoginAPI
    path('api/', include('LoginAPI.urls')),
]
