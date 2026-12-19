
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from .models import Event
from .models import Event, EventRegistration



def home(request):
    events = Event.objects.all()

    return render(request, 'home.html', {
        'events': events
    })


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')

        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')

        elif password != confirm_password:
            messages.error(request, 'Passwords do not match!')

        elif len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters!')

        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            login(request, user)
            return redirect('dashboard')

    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')

    return render(request, 'login.html')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('dashboard')



@login_required
def register_event(request, event_id):

    if request.method != 'POST':
        return redirect('home')

    event = get_object_or_404(Event, id=event_id)

    already_registered = EventRegistration.objects.filter(
        student=request.user,
        event=event
    ).exists()

    if already_registered:
        messages.info(request, 'You are already registered for this event!')

    elif event.available_seats <= 0:
        messages.error(request, 'Sorry! No seats are available.')

    else:
        EventRegistration.objects.create(
            student=request.user,
            event=event
        )

        event.available_seats -= 1
        event.save()

        messages.success(request, 'You have successfully registered!')

    return redirect('dashboard')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password!')

    return render(request, 'login.html')
