
import platform
import shutil
import subprocess

print("=" * 40)
print("       PC SYSTEM INFORMATION TOOL")
print("=" * 40)

# Operating system
print("\nOPERATING SYSTEM")
print("System:", platform.system())
print("Version:", platform.mac_ver()[0])

# Computer information
print("\nCOMPUTER INFORMATION")
print("Computer Name:", platform.node())
print("Architecture:", platform.machine())

# Processor information
print("\nPROCESSOR INFORMATION")

try:
    cpu = subprocess.check_output(
        ["sysctl", "-n", "machdep.cpu.brand_string"],
        text=True
    ).strip()
except subprocess.CalledProcessError:
    cpu = platform.processor()

print("Processor:", cpu)


# RAM INFORMATION
print("\nRAM INFORMATION")

ram_bytes = int(subprocess.check_output(
    ["sysctl", "-n", "hw.memsize"],
    text=True
).strip())

ram_gb = ram_bytes / (1024 ** 3)

print(f"Total RAM: {ram_gb:.2f} GB")


# Storage information
print("\nSTORAGE INFORMATION")

storage = shutil.disk_usage("/")

total = storage.total / (1024 ** 3)
used = storage.used / (1024 ** 3)
free = storage.free / (1024 ** 3)

print(f"Total Storage: {total:.2f} GB")
print(f"Used Storage: {used:.2f} GB")
print(f"Free Storage: {free:.2f} GB")


# STORAGE HEALTH CHECK
print("\nSTORAGE HEALTH CHECK")

if free < 10:
    print("WARNING: Your computer is running low on storage!")
elif free < 25:
    print("NOTICE: Your available storage is getting low.")
else:
    print("STATUS: Your available storage is healthy.")


print("\n" + "=" * 40)
print("       SYSTEM REPORT COMPLETE")
print("=" * 40)


# AUTOMATIC SYSTEM REPORT
report = f"""
PC SYSTEM INFORMATION REPORT
============================

OPERATING SYSTEM
System: {platform.system()}
Version: {platform.mac_ver()[0]}

COMPUTER INFORMATION
Computer Name: {platform.node()}
Architecture: {platform.machine()}

PROCESSOR
{cpu}

MEMORY
Total RAM: {ram_gb:.2f} GB

STORAGE
Total: {total:.2f} GB
Used: {used:.2f} GB
Free: {free:.2f} GB
"""

with open("system_report.txt", "w") as file:
    file.write(report)

print("\nSystem report saved successfully!")
