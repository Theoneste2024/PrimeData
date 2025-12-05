from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('insights/', views.insights, name='insights'),
    path('connect/', views.connect, name='connect'),

    path('services/data-analytics/', views.data_analytics, name='data_analytics'),
    path('services/ai-predictive/', views.ai_predictive, name='ai_predictive'),
    path('services/research-policy/', views.research_policy, name='research_policy'),
    path('services/info-systems/', views.info_systems, name='info_systems'),
    path('services/training-capacity/', views.training_capacity, name='training_capacity'),
    path('services/business-advisory/', views.business_advisory, name='business_advisory'),

    path('about/overview/', views.about_overview, name='overview'),
    path('about/team/', views.about_team, name='team'),
    path('about/vision/', views.about_vision, name='vision'),
    path('about/values/', views.about_values, name='values'),

    path('connect/career/', views.connect_career, name='connect_career'),
    path('connect/events/', views.connect_events, name='connect_events'),
    path('connect/projects/', views.connect_projects, name='connect_projects'),

    path('chatbot/', views.chatbot_page, name='chatbot_page'),
    path('chat/', views.chat_api, name='chatbot_api'),
    path('contact/export/', views.export_messages_excel, name='export_messages_excel'),
]
