from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views  # <-- Import your views here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),  # All app URLs handled in core/urls.py
    path('contact/export/', views.export_messages_excel, name='export_messages_excel'),  # Export Excel
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
