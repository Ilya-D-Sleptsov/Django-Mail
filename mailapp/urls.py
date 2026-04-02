from django.urls import path
from . import views

urlpatterns = [
    # Post: отправка нового письма
    path('messages/send/', views.send_new_message, name='create_message'),
    # Get: список входящих/исходящих
    path('messages/', views.fetch_message_list, name='get_messages'),
    # Get/Patch/Delete: просмотр, перемещение, удаление (по ID)
    path('messages/<int:message_id>/', views.handle_single_message, name='manage_message'),
]