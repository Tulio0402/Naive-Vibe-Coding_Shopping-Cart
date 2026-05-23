from django.contrib import admin
from django.urls import path, include # 務必確認有 import include

urlpatterns = [
    # 管理後台路徑
    path('admin/', admin.site.urls),
    
    # 將根目錄 ('') 的所有請求都導向到 shop 這個 app 裡的 urls.py
    path('', include('shop.urls')),
]