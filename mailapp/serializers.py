from rest_framework import serializers
from .models import MailMessage

class MessageDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = MailMessage
        fields = ['id', 'sender', 'receiver', 'title', 'content', 'is_read', 'folder', 'sent_at']