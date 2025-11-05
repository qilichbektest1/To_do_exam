from django.contrib import admin
from django.urls import path
from main.views import *
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view),
    path('studentlar/', views.studentlar_view, name='studentlar'),
    path('rejalar/', views.rejalar_view, name='rejalar'),
    path('rejalar/ochirish/<int:reja_id>/', reja_ochirish_view, name='reja_ochirish'),
    path('bajarilmagan-rejalar/', bajarilmagan_rejalar_view, name='bajarilmagan_rejalar'),
    path('bitiruvchilar/', bitiruvchilar_view, name='bitiruvchilar'),
    path('studentlar/kattalar/', kattalar_view, name='kattalar'),
    path('bitiruvchilar/rejalari/', bitiruvchilar_rejalari_view, name='bitiruvchilar_rejalari'),
    path('talaba/<int:talaba_id>/rejalar/', talaba_rejalari_view, name='talaba_rejalari'),
]

