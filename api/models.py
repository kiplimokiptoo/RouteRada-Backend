from django.conf import settings
from django.db import models


class Route(models.Model):
    name = models.CharField(max_length=120)
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    location = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Stop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='stops')
    name = models.CharField(max_length=120)
    order = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class CrowdReport(models.Model):
    LEVELS = [
        ('empty', 'Empty'),
        ('light', 'Light'),
        ('medium', 'Medium'),
        ('full', 'Full'),
        ('jammed', 'Jammed'),
    ]
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='reports')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    crowd_level = models.CharField(max_length=20, choices=LEVELS)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    report = models.ForeignKey(CrowdReport, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class FavoriteRoute(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
