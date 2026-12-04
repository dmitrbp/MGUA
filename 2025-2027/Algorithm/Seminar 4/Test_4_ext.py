# time elapsed = 09:25:43
time_seconds = 9 * 60 * 60 + 25 * 60 + 43
part_hours = time_seconds // 3600
part_minutes = time_seconds % 3600 // 60
part_seconds = time_seconds % 60
print(f"{time_seconds}s = {part_hours}:{part_minutes}:{part_seconds}")

# time elapsed = 9.634
time_hours = 9.634
part_hours = int(time_hours)
part_minutes = int(time_hours * 60) % 60
part_seconds = int(time_hours * 3600) % 60
print(f"{time_hours:.4f}h = {part_hours:02d}:{part_minutes:02d}:{part_seconds:02d}")

# time elapsed = 9.634
time_hours = 9.634
part_hours = int(time_hours)
part_minutes = int((time_hours - part_hours) * 60) % 60
part_seconds = int((((time_hours - part_hours) * 60) - part_minutes) * 60) % 60
print(f"{time_hours:.4f}h = {part_hours:02d}:{part_minutes:02d}:{part_seconds:02d}")
