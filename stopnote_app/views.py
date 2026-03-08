from django.shortcuts import render, redirect
from .models import StopwatchSession, Lap


def stopwatch_view(request):
    # For this example, we'll just use the latest session
    session, created = StopwatchSession.objects.get_or_create(id=1)

    if request.method == "POST":
        lap_time = request.POST.get("lap_time")
        total_time = request.POST.get("total_time")
        note = request.POST.get("note")
        lap_num = session.laps.count() + 1

        Lap.objects.create(
            session=session,
            lap_number=lap_num,
            lap_time=lap_time,
            total_time=total_time,
            note=note,
        )
        return redirect("stopwatch")

    laps = session.laps.all()
    return render(request, "stopwatch.html", {"laps": laps})
