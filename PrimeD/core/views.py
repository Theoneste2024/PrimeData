from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.csrf import csrf_exempt
from .models import ContactMessage
import openpyxl
import json
import os
import openai

# -------------------------
# Main Pages
# -------------------------
def home(request):
    return render(request, 'core/home.html')

def services(request):
    return render(request, 'core/services.html')

def about(request):
    return render(request, 'core/about.html')

def insights(request):
    return render(request, 'core/insights.html')

def connect(request):
    return render(request, 'core/connect.html')

# -------------------------
# Services Subpages
# -------------------------
def data_analytics(request):
    return render(request, 'core/data_analytics.html')

def ai_predictive(request):
    return render(request, 'core/ai_predictive.html')

def research_policy(request):
    return render(request, 'core/research_policy.html')

def info_systems(request):
    return render(request, 'core/info_systems.html')

def training_capacity(request):
    return render(request, 'core/training_capacity.html')

def business_advisory(request):
    return render(request, 'core/business_advisory.html')

# -------------------------
# About Subpages
# -------------------------
def about_overview(request):
    return render(request, 'core/about_overview.html')

def about_team(request):
    return render(request, 'core/about_team.html')

def about_vision(request):
    return render(request, 'core/about_vision.html')

def about_values(request):
    return render(request, 'core/about_values.html')

# -------------------------
# Connect Subpages
# -------------------------
def connect_career(request):
    return render(request, 'core/connect_career.html')

def connect_events(request):
    return render(request, 'core/connect_events.html')

def connect_projects(request):
    return render(request, 'core/connect_projects.html')

def chatbot_page(request):
    return render(request, 'core/chatbot_openai.html')

# -------------------------
# Contact Page
# -------------------------
def contact(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        uploaded_file = request.FILES.get("uploaded_file")

        ContactMessage.objects.create(
            full_name=full_name,
            email=email,
            message=message,
            uploaded_file=uploaded_file
        )
        success = True
    else:
        success = False

    messages_list = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'core/contact.html', {
        "success": success,
        "messages_list": messages_list
    })

# -------------------------
# OpenAI Chat API
# -------------------------
openai.api_key = os.getenv("OPENAI_API_KEY")

@csrf_exempt
def chat_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            message = data.get("message", "")

            if not message:
                return JsonResponse({"reply": "Please enter a message."})

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": message}],
                max_tokens=200
            )
            reply = response['choices'][0]['message']['content']
            return JsonResponse({"reply": reply})

        except Exception as e:
            return JsonResponse({"reply": f"Error: {str(e)}"})

    return JsonResponse({"reply": "Invalid request method. Use POST."})

# -------------------------
# Export Contact Messages to Excel (Admin Only)
# -------------------------
def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin)
def export_messages_excel(request):
    messages = ContactMessage.objects.all().order_by('-created_at')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Contact Messages"

    # Header row
    ws.append(["Full Name", "Email", "Message", "Uploaded File", "Created At"])

    # Data rows
    for msg in messages:
        uploaded_file_url = msg.uploaded_file.url if msg.uploaded_file else ""
        ws.append([
            msg.full_name,
            msg.email,
            msg.message,
            uploaded_file_url,
            msg.created_at.strftime("%Y-%m-%d %H:%M")
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=contact_messages.xlsx'
    wb.save(response)
    return response
