from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
import uuid

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('Admin', _('Admin')),
        ('Student', _('Student')),
        ('Faculty', _('Faculty')),
        ('Staff', _('Staff')),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Student')

    def __str__(self):
        return f"{self.username} ({self.role})"


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "Categories"


class Complaint(models.Model):
    CATEGORY_CHOICES = [
        ('Infrastructure Issues', _('Infrastructure Issues')),
        ('IT or Technical Issues', _('IT or Technical Issues')),
        ('College Hostel Issues', _('College Hostel Issues')),
        ('Academic Issues', _('Academic Issues')),
        ('Administrative Issues', _('Administrative Issues')),
        ('Library Issues', _('Library Issues')),
        ('Transport Issues', _('Transport Issues')),
        ('Security Issues', _('Security Issues')),
        ('Other', _('Other')),
    ]

    PRIORITY_CHOICES = [
        ('Low', _('Low')),
        ('Medium', _('Medium')),
        ('High', _('High')),
    ]

    STATUS_CHOICES = [
        ('Open', _('Open')),
        ('Pending', _('Pending')),
        ('In Progress', _('In Progress')),
        ('Resolved', _('Resolved')),
    ]

    complaint_id = models.CharField(max_length=20, unique=True, blank=True)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='complaints')
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    custom_category_name = models.CharField(max_length=255, blank=True, null=True, help_text=_("Specify category if 'Other' is selected"))
    
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='Medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    
    # Mandatory attachment as requested
    attachment = models.FileField(upload_to='attachments/', null=False, blank=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.complaint_id:
            # Generate a unique Complaint ID like CMP-UUID
            self.complaint_id = f"CMP-{str(uuid.uuid4().hex[:8]).upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.complaint_id} - {self.title}"
