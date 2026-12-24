
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage, Service


def home(request):
    return render(request, 'core/index.html')


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        messages.success(
            request,
            'Your message has been sent successfully!'
        )

        return redirect('contact')

    return render(request, 'core/contact.html')


def services(request):
    service_list = Service.objects.filter(is_active=True)

    service_order = {
        'Web Development': 1,
        'Backend Development': 2,
        'API Development': 3,
    }

    service_list = sorted(
        service_list,
        key=lambda service: service_order.get(service.title, 99)
    )

    return render(
        request,
        'core/services.html',
        {'services': service_list}
    )
