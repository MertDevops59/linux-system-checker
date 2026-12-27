from disk_alert import check_disk,run_cmd
from ram_alert  import check_ram
from process_check import top_processes
from login_check import check_logins
print ("=== LINUX SYSTEM CHECKER ===")
print (f"User: {run_cmd(['whoami'])}")
print (f"Uptime: {run_cmd(['uptime','-p'])}")
print (f"Hostname: {run_cmd(['hostname'])}")





print (check_disk())
print (check_ram())
print (top_processes())
check_logins()
