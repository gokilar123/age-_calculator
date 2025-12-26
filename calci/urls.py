from django.contrib import admin
from django.urls import path
from calci.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('agecalci/',agecalci,name='agecalci')
]
