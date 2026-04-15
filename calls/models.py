from django.db import models
from django.conf import settings


class Call(models.Model):

    SOURCE_CHOICES = [
        ("Website", "Website"),
        ("Facebook", "Facebook"),
        ("Instagram", "Instagram"),
        ("Referral", "Referral"),
        ("Cold Call", "Cold Call"),
    ]

    STATUS_CHOICES = [
        ("Connected", "Connected"),
        ("Not Answered", "Not Answered"),
        ("Follow-up Required", "Follow-up Required"),
    ]

    PRIORITY_CHOICES = [
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    ]

    # ✅ USER LINK (OK - but better keep NOT NULL in CRM)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    client_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    source = models.CharField(
        max_length=50,
        choices=SOURCE_CHOICES,
        default="Website"
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="Medium"
    )

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="Connected"
    )

    notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    # ========================
    # CLEAN STRING DISPLAY
    # ========================
    def __str__(self):
        return f"{self.client_name} - {self.phone}"