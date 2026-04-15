from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver


# =========================
# CUSTOM USER MODEL
# =========================
class CustomUser(AbstractUser):

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )

    phone = models.CharField(max_length=15, null=True, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.username


# =========================
# PROFILE MODEL (UPDATED)
# =========================
class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    phone = models.CharField(max_length=15, blank=True, null=True)

    # 🔥 IMPORTANT: store generated password
    temp_password = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.user.username


# =========================
# SIGNAL (FIXED)
# =========================
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        # always ensure profile exists
        Profile.objects.get_or_create(user=instance)