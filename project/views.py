from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Book

def index(request):
    books = Book.objects.all()
    content = {
        'books': books,
    }
    return render(request, 'project/index.html', content)

def register(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']
        if password == password2:
            user = User(first_name=first_name, last_name=last_name, username=username, email=email, password=password)
            user.set_password(password)
            user.save()
            return redirect('login')

    return render(request, 'project/register.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')

    return render(request, 'project/login.html')

def logout_user(request):
    logout(request)
    return render(request, 'project/index.html')

def add_book(request):
    if request.method == "POST":
        name = request.POST['bookname']
        author = request.POST['author']
        pub_date = request.POST['publishDate']
        book = Book(name=name, author=author, pub_date=pub_date)
        book.save()
        return redirect('index')

    return render(request, 'project/add-book.html')

def book_delete(request, pk):
    book = Book.objects.get(pk=pk)
    book.delete()
    return redirect('index')

def book_edit(request, pk):
    book = Book.objects.get(pk=pk)
    if request.method == "POST":
        book.name = request.POST['bookname']
        book.author = request.POST['author']
        book.pub_date = request.POST['publishDate']
        book.save()
        return redirect('index')
    return render(request, 'project/book-edit.html')