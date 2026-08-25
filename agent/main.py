import  psutil


print("Agent is starting...")


def get_cpu_usage():
    psutil.cpu_percent(interval=1)
    CPU = psutil.cpu_percent(interval=1)
    return CPU

def get_memory_usage():
    memory = psutil.virtual_memory()
    return memory.percent

def get_disk_usage():
    disk = psutil.disk_usage('/')
    return disk.percent

print(f"CPU Usage: {get_cpu_usage()}%") 
print(f"Memory Usage: {get_memory_usage()}%") 
print(f"Disk Usage: {get_disk_usage()}%") 