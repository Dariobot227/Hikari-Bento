from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Contact, MenuItem, Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("name", "date", "time", "guests", "phonenumber")
    list_filter = ("date", "guests")
    search_fields = ("name", "email", "phonenumber")
    ordering = ("-date", "time")


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "email", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "is_available", "image_preview")
    list_filter = ("category", "is_available")
    search_fields = ("name", "description")
    list_editable = ("price", "is_available")
    readonly_fields = ("image_preview",)

    @admin.display(description="Image preview")
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="object-fit:cover" />', obj.image.url)
        return "No image uploaded"
