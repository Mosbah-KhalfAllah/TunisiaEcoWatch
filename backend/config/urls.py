from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/economic/', include('apps.economic_data.urls')),
    path('api/ai/', include('apps.ai_engine.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
    path('api/alerts/', include('apps.alerts.urls')),
]
