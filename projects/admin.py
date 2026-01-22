from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Category, Project, ProjectImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "year", "created_at", "updated_at", "views_count", "likes_count")
    list_filter = ("category", "year")
    search_fields = ("title", "description", "customer", "authors", "tags")
    inlines = [ProjectImageInline]
