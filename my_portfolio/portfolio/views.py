"""
Views for the app:
- home: renders the home page.
- project: renders the project page.
- contact: handles contact form submission and saves it to the database.
"""
from django.shortcuts import render
from .models import Contact

# Create your views here.

def home(request):
    """Render the home page."""
    return render(request, 'home.html')

def project(request):
    """Render the project page."""
    return render(request, 'project.html')

def contact(request):
    """
    Handle contact form submission.

    If POST request, save the contact form data to the database.
    """
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']
        contact_n = Contact(name=name, email=email, subject=subject, message=message)
        contact_n.save()
    return render(request, 'home.html')
