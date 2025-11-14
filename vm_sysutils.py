import psutil


def vm_get_cpu_usage():
    return psutil.cpu_percent(interval=None)


def vm_get_memory_usage():
    return psutil.virtual_memory().percent


def vm_get_disk_usage():
    return psutil.disk_usage("/").percent


