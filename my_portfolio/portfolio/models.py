"""
This module defines the database models for the app.

Currently includes:
- Contact: stores user contact information (name, email, subject, message).
"""
from django.db import models

# Create your models here.

class Contact(models.Model):
    """Information about the contact form submission."""

    name = models.CharField(max_length=25)
    email = models.EmailField()
    subject = models.CharField(max_length=30)
    message = models.CharField(max_length=50)

    def __str__(self):
        """Return a string representation of the contact (the sender's name)."""
        return str(self.name)
