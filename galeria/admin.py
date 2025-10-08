from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'band_artist', 'category', 'location', 'created']
    list_filter = ['category', 'created']
    search_fields = ['title', 'band_artist', 'location']
    readonly_fields = ['created', 'updated']
    
    fieldsets = (
        ('Información del Proyecto', {
            'fields': ('title', 'description', 'category', 'band_artist', 'location')
        }),
        ('Imagen', {
            'fields': ('image',)
        }),
        ('Fechas', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )
