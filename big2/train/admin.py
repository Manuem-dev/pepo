from django.contrib import admin
from .models import Formation
# Register your models here.
class FormationAdmin(admin.ModelAdmin):
    list_display = ['title','description', 'time', 'level']
    search_fields = ['title', 'level','time']
    list_filter = ['level','time']
admin.site.register(Formation, FormationAdmin)