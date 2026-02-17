from django.db import models
from django.utils import timezone

STATUS_CHOICES = [
    ('open', 'Open'),
    ('in_progress', 'In Progress'),
    ('resolved', 'Resolved'),
    ('closed', 'Closed'),
]

CATEGORY_CHOICES = [
    ('billing', 'Billing'),
    ('technical', 'Technical'),
    ('account', 'Account'),
    ('general', 'General'),
]

PRIORITY_CHOICES = [
    ('low', 'Low'),
    ('medium', 'Medium'),
    ('high', 'High'),
    ('critical', 'Critical'),
]

class Ticket(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()        # no max_length needed on TextField
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(default=timezone.now)