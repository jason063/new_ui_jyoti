from django.db import models

class BotUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)
    has_doc_access = models.BooleanField(default=False)

    def __str__(self):
        return self.username
