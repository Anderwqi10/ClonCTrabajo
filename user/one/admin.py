from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Perfil

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('user', 'rol', 'empresa', 'ciudad')
    list_filter = ('rol',)
    search_fields = ('user__username', 'empresa')
