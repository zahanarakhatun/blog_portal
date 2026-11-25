from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Post

admin.site.register(CustomUser, UserAdmin)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at',)