from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone


class HealthyProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='healthy_profile',
    )
    current_streak = models.PositiveIntegerField(default=0)
    best_streak = models.PositiveIntegerField(default=0)
    meals_logged = models.PositiveIntegerField(default=0)
    last_logged_at = models.DateTimeField(null=True, blank=True)

    def __str__(self) -> str:
        return f"Healthy profile for {self.user.username}"

    def record_meal(self, is_healthy: bool) -> None:
        if is_healthy:
            self.current_streak += 1
            if self.current_streak > self.best_streak:
                self.best_streak = self.current_streak
        else:
            self.current_streak = 0
        self.meals_logged += 1
        self.last_logged_at = timezone.now()
        self.save(update_fields=[
            'current_streak',
            'best_streak',
            'meals_logged',
            'last_logged_at',
        ])


class MealLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='meal_logs',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_healthy = models.BooleanField(default=True)
    description = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        status = 'healthy' if self.is_healthy else 'unhealthy'
        return f"{self.user.username} ate {status} at {self.created_at:%Y-%m-%d %H:%M}"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    if created:
        HealthyProfile.objects.create(user=instance)
