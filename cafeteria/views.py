from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.views.decorators.http import require_http_methods


def landing(request):
    return render(request, 'cafeteria/landing.html')


@login_required
def secret_menu(request):
    menu_items = [
        {'name': 'Roasted Gorax Ribs', 'desc': 'So tender, even Scout Troopers would defect for a bite. (They never get any.)'},
        {'name': 'Endorian Sunberries', 'desc': 'Picked at dawn. Keeps Ewok warriors sharp. Keeps Imperials confused.'},
        {'name': "Wicket's Forest Stew", 'desc': 'Legendary. Secret recipe. If we told you, we would have to glider-nap you.'},
        {'name': 'Bright Tree Village Berry Pie', 'desc': 'One slice = one happy Ewok. Two slices = Yub Nub for days.'},
    ]
    return render(request, 'cafeteria/secret_menu.html', {'menu_items': menu_items})


@require_http_methods(['GET', 'POST'])
def logout_view(request):
    logout(request)
    return redirect('landing')
