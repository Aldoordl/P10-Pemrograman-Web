from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # -----------------------------------------------------------------
    # [LANGKAH 6B] SAMBUNGKAN SEMUA ROUTE MILIK APP 'blog'
    # Aksi : Tambahkan path('', include('blog.urls')), di bawah baris ini:
    # -----------------------------------------------------------------
    path('', include('blog.urls')),
]
