from django.db import models

# Create your models here.
class Topic(models.Model):
    """A topic the user is lerning about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        """Return a sting representation of the model."""
        return self.text