from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'band_artist', 'event_date', 'published', 'created']
    list_filter = ['published', 'created', 'event_date']
    search_fields = ['title', 'band_artist', 'content']
    readonly_fields = ['created', 'updated', 'slug']
