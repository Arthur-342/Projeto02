from django.contrib import admin
from institution import models

@admin.register(models.Institution)
class InstitutionAdmin(admin.ModelAdmin):
    list_display = 'id', 'name', 'itype', 'phone', 'email',
    ordering = '-id',
    search_fields = 'id', 'name', 'itype',
    list_per_page = 2
    list_max_show_all = 100
    list_editable = 'phone',
    list_display_links = 'id', 'name',
    list_filter = 'itype',