from django.contrib import admin
from models import Project
# Register your models here.


@admin.action(description="Clean web-site")
def clean_website(modeladmin, request, queryset):
    queryset.update("")

class ModelAdmin(admin.ModelAdmin):
    actions = [clean_website]

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'url',
        'color_indicator',
        'is_active',
        'total_checks',
        'successful_checks',
        'uptime_display',
    )
    list_filter = ('http_method', 'is_active', 'verify_ssl')
    search_fields = ('name', 'url')