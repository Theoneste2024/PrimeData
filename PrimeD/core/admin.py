from django.contrib import admin
from django.http import HttpResponse
from .models import ContactMessage
import openpyxl
from django.utils.timezone import localtime

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'created_at', 'uploaded_file')
    list_filter = ('created_at',)
    search_fields = ('full_name', 'email', 'message')

    actions = ['export_selected_messages_as_excel', 'export_all_messages_as_excel']

    def export_selected_messages_as_excel(self, request, queryset):
        return self._export_to_excel(queryset)

    export_selected_messages_as_excel.short_description = "Export Selected Messages to Excel"

    def export_all_messages_as_excel(self, request, queryset=None):
        queryset = ContactMessage.objects.all()
        return self._export_to_excel(queryset)

    export_all_messages_as_excel.short_description = "Export All Messages to Excel"

    def _export_to_excel(self, queryset):
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Messages"

        # Header row
        sheet.append(['Full Name', 'Email', 'Message', 'Uploaded File', 'Submitted At'])

        # Data rows
        for msg in queryset:
            uploaded_file_name = msg.uploaded_file.name if msg.uploaded_file else ''
            # Convert timezone-aware datetime to naive datetime
            submitted_at = localtime(msg.created_at).replace(tzinfo=None)
            sheet.append([msg.full_name, msg.email, msg.message, uploaded_file_name, submitted_at])

        # Prepare response
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        response['Content-Disposition'] = 'attachment; filename=contact_messages.xlsx'
        workbook.save(response)
        return response
