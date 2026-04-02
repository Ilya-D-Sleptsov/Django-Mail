from django.db import models

class MailMessage(models.Model):
    FOLDER_OPTIONS = [
        ('inbox', 'Входящие'),
        ('outbox', 'Исходящие'),
        ('archive', 'Архив'),
        ('trash', 'Корзина'),
    ]

    sender = models.CharField(max_length=100, verbose_name="Отправитель")
    receiver = models.CharField(max_length=100, verbose_name="Получатель")
    title = models.CharField(max_length=200, verbose_name="Тема")
    content = models.TextField(verbose_name="Текст сообщения")
    is_read = models.BooleanField(default=False, verbose_name="Статус прочтения")
    folder = models.CharField(max_length=20, choices=FOLDER_OPTIONS, default='inbox', verbose_name="Текущая папка")
    sent_at = models.DateTimeField(auto_now_add=True, verbose_name="Время отправки")

    def __str__(self):
        return self.title