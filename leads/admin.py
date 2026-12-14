from django.contrib import admin

from .models import Lead, MessageLog


class MessageLogInline(admin.TabularInline):
    model = MessageLog
    extra = 0
    can_delete = False
    readonly_fields = ("message_type", "status", "response", "created_at")

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "whatsapp_number",
        "city",
        "experience_level",
        "plan_interest",
        "status",
        "created_at",
    )
    list_filter = ("status", "experience_level", "created_at")
    search_fields = ("name", "whatsapp_number", "email", "city")
    list_editable = ("status",)
    inlines = [MessageLogInline]


@admin.register(MessageLog)
class MessageLogAdmin(admin.ModelAdmin):
    list_display = ("lead", "message_type", "status", "created_at")
    list_filter = ("message_type", "status")