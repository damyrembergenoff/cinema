from django.contrib import admin
from .models import Movie
from .models import Hall
from .models import Session
# Register your models here.

admin.site.register(Movie)
admin.site.register(Hall)
admin.site.register(Session)