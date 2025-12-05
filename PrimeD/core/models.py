from django.db import models

class ContactMessage(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    uploaded_file = models.FileField(upload_to='uploads/', blank=True, null=True)  # Accept file or photo
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
