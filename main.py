from disk_alert import check_disk,run_cmd
from ram_alert  import check_ram
from process_check import top_processes

print ("=== LINUX SYSTEM CHECKER ===")
print (f"Kullanıcı: {run_cmd(['whoami'])}")
print (f"Çalışma Süresi: {run_cmd(['uptime','-p'])}")
print (f"Bilgisayar: {run_cmd(['hostname'])}")





print (check_disk())
print (check_ram())
print (top_processes())
