import psutil

print("System Resource Report")
cpu = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu, "%")
memory = psutil.virtual_memory()
print("Memory Usage:", memory.percent, "%")
if cpu > 80:
    print("WARNING: High CPU Usage!")

if memory.percent > 80:
    print("WARNING: High Memory Usage!")
