
import platform
import psutil
import shutil
import socket
from datetime import datetime

def system_info():
    print("\n===== SYSTEM INFORMATION =====")
    print("Operating System:", platform.system())
    print("OS Version:", platform.version())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor())

def cpu_memory():
    print("\n===== CPU & MEMORY =====")
    print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
    memory = psutil.virtual_memory()
    print("Total RAM:", round(memory.total/(1024**3), 2), "GB")
    print("Used RAM:", round(memory.used/(1024**3), 2), "GB")
    print("Memory Usage:", memory.percent, "%")

def disk_info():
    print("\n===== DISK INFORMATION =====")
    disk = shutil.disk_usage("C:/")
    print("Total Disk:", round(disk.total/(1024**3), 2), "GB")
    print("Used Disk:", round(disk.used/(1024**3), 2), "GB")
    print("Free Disk:", round(disk.free/(1024**3), 2), "GB")

def network_info():
    print("\n===== NETWORK INFORMATION =====")
    print("Hostname:", socket.gethostname())
    print("IP Address:", socket.gethostbyname(socket.gethostname()))

def date_time():
    print("\n===== DATE & TIME =====")
    now = datetime.now()
    print("Current Date:", now.strftime("%d-%m-%Y"))
    print("Current Time:", now.strftime("%H:%M:%S"))

while True:
    print("\n===== ADAPTIVE CLI TOOL =====")
    print("1. System Information")
    print("2. CPU & Memory")
    print("3. Disk Information")
    print("4. Network Information")
    print("5. Date & Time")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system_info()
    elif choice == "2":
        cpu_memory()
    elif choice == "3":
        disk_info()
    elif choice == "4":
        network_info()
    elif choice == "5":
        date_time()
    elif choice == "6":
        print("Thank you for using the Adaptive CLI Tool!")
        break
    else:
        print("Invalid choice! Please try again.")
