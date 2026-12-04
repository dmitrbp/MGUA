# time elapsed = 09:25:43
time_seconds_full = 9 * 60 * 60 + 25 * 60 + 43
print(time_seconds_full)
time_hours = time_seconds_full // 3600
time_minutes = time_seconds_full % 3600 // 60
time_seconds = time_seconds_full % 60
print(f"{time_hours}:{time_minutes}:{time_seconds}")