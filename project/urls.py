
from django.urls import path
from .views import index, login_user, logout_user, add_book, register, book_delete, book_edit

urlpatterns = [
    path('', index, name='index'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    path('add_book/', add_book, name='add_book'),
    path('register/', register, name='register'),
    path('book_delete/<int:pk>/', book_delete, name='book_delete'),
    path('book_edit/<int:pk>/', book_edit, name='book_edit'),

]