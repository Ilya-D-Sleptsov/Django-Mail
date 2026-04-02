from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import MailMessage
from .serializers import MessageDataSerializer

# 1. Отправка письма (создание записи в БД)
@api_view(['POST'])
def send_new_message(request):
    message_serializer = MessageDataSerializer(data=request.data)
    if message_serializer.is_valid():
        message_serializer.save(folder='inbox')
        return Response(message_serializer.data, status=status.HTTP_201_CREATED)
    return Response(message_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. Получение списка входящих/исходящих писем
@api_view(['GET'])
def fetch_message_list(request):
    request_type = request.GET.get('view', 'inbox')
    if request_type == 'outbox':
        messages = MailMessage.objects.filter(folder='outbox')
    else:
        messages = MailMessage.objects.filter(folder='inbox')
    
    result_serializer = MessageDataSerializer(messages, many=True)
    return Response(result_serializer.data)

# 3, 4, 5. Просмотр, перемещение, удаление (работают по ID письма)
@api_view(['GET', 'PATCH', 'DELETE'])
def handle_single_message(request, message_id):
    try:
        target_msg = MailMessage.objects.get(pk=message_id)
    except MailMessage.DoesNotExist:
        return Response({'error': 'сообщение не найдено в базе'}, status=status.HTTP_404_NOT_FOUND)

    # Просмотр + автоматическая отметка о прочтении
    if request.method == 'GET':
        if not target_msg.is_read:
            target_msg.is_read = True
            target_msg.save()
        return Response(MessageDataSerializer(target_msg).data)

    # Перемещение в другую папку
    elif request.method == 'PATCH':
        target_folder = request.data.get('folder')
        allowed_folders = ['inbox', 'outbox', 'archive', 'trash']
        if target_folder not in allowed_folders:
            return Response({'error': 'Указана несуществующая папка'}, status=status.HTTP_400_BAD_REQUEST)
        
        target_msg.folder = target_folder
        target_msg.save()
        return Response(MessageDataSerializer(target_msg).data)

    # Удаление письма
    elif request.method == 'DELETE':
        target_msg.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)