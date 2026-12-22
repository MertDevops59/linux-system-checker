from disk_alert import check_disk
from ram_alert  import check_ram
from process_check import top_processes

print (check_disk())
print (check_ram())
print (top_processes())
