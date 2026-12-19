from django.contrib import admin
from .models import TimberProduct

@admin.register(TimberProduct)
class TimberProductAdmin(admin.ModelAdmin):
    list_display = ("name", "wood_type", "quantity", "unit_price", "updated_at")
    search_fields = ("name", "wood_type")
    list_filter = ("wood_type",)
