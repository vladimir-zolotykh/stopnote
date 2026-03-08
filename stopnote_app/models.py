from django.db import models


class StopwatchSession(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)


class Lap(models.Model):
    session = models.ForeignKey(
        StopwatchSession, on_delete=models.CASCADE, related_name="laps"
    )
    lap_number = models.IntegerField()
    lap_time = models.CharField(max_length=20)  # e.g., "00:03.14"
    total_time = models.CharField(max_length=20)  # e.g., "13:59.18"
    note = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ["-lap_number"]
