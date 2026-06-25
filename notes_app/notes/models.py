from django.db import models

# Create your models here.
class Note(models.Model):
    note_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("Date published", auto_now_add=True)

    def __str__(self):
        return self.note_text
