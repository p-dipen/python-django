from django.db import models
from django.conf import settings
# Create your models here.
class Temp(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)  # optional
    # IMPORTANT: keep this nullable at first so migrations won’t ask for a default
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    class Meta:
        db_table = "temp"