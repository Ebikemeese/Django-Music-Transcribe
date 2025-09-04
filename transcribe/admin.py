from django.contrib import admin
from .models import MusicXMLFile

#Register your models here.
class MusicXMLFileAdmin(admin.ModelAdmin):
    list_display = ('name', 'solfa')

admin.site.register(MusicXMLFile, MusicXMLFileAdmin)