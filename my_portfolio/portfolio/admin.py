"""Importing django contribution """
from django.contrib import admin
#from home.models import Home
from portfolio.models import Contact

# Register your models here.

#admin.site.register(Home)
admin.site.register(Contact)
