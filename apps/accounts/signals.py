from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import UserProfile

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Creates or updates the user profile whenever the user is saved
    """
    if created:
        # Only create if it doesn't exist
        UserProfile.objects.get_or_create(user=instance)
    else:
        # Save if already exists, or create fallback
        try:
            instance.userprofile.save()
        except UserProfile.DoesNotExist:
            UserProfile.objects.create(user=instance)
