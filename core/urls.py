from django.urls import path
from . import views

urlpatterns = [
    # path('', views.home, name='home'),
    # path("chat/", views.chat_page, name="chat"),
    path('', views.index, name='index'),          # The container page
    
    # AJAX Partial Views (We will build these views in the next steps)
    path('documents/', views.documents, name='documents'), 
    path('chats/', views.chats, name='chats'),
    path('notes/', views.notes, name='notes'),
    path('chat_window/', views.chat_window, name='chat_window'),
    path('upload_doc/', views.upload_doc, name='upload_doc'),
]
