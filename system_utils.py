#create a function that can be reused, it should show the system info
import psutil
def get_system_health(): #create function put the code in block after:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    system_health = {
        "cpu": cpu,
        "memory": memory,
        "disk": disk
    }
    return system_health