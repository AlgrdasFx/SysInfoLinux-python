import psutil
import platform
import datetime
import socket

def get_system_info():
	print(f"\033[92mSystem\033[0m: {platform.system()}")
	print(f"\033[92mNode name\033[0m: {platform.node()}")
	print(f"\033[92mRelease\033[0m: {platform.release()}")
	print(f"\033[92mVersion\033[0m: {platform.version()}")
	print(f"\033[92mMachine\033[0m: {platform.machine()}")
	print(f"\033[92mProcessor\033[0m: {platform.processor()}")

def get_uptime():
	boot_time_timestamp = psutil.boot_time()
	bt = datetime.datetime.fromtimestamp(boot_time_timestamp)
	now = datetime.datetime.now()
	uptime = now - bt
	uptime_str = str(uptime).split(".")[0]
	print(f"\033[1;37mSystem uptime\033[0m: {uptime_str}")

def get_cpu_temp():
	temps = psutil.sensors_temperatures()
	if not temps:
		print("CPU temperature: Not available")
		return

	for name, entries in temps.items():
		for entry in entries:
			print(f"\033[94mCPU Temperature\033[0m: {entry.current}C")

def get_memory():
	mem = psutil.virtual_memory()
	print("\033[94mMemory usage\033[0m:")
	print(f" Total: {mem.total // (1024**2)} MB")
	print(f" Available: {mem.available // (1024**2)} MB")
	print(f" Used: {mem.used // (1024**2)} MB ({mem.percent}%)")

def get_disk():
	disk = psutil.disk_usage('/')
	print("\033[94mDisk usage\033[0m:")
	print(f" Total: {disk.total // (1024**3)} GB")
	print(f" Used: {disk.used // (1024**3)} GB")
	print(f" Free: {disk.free // (1024**3)} GB ({disk.percent}%)")

def get_network():
	addrs = psutil.net_if_addrs()
	stats = psutil.net_io_counters()
	print("\033[94mNetwork info\033[0m:")

	iface_map = {
		"lo": "Lan",
		"wlan0": "Wan"
	}

	for iface, addr_list in addrs.items():
		for addr in addr_list:
			if addr.family == socket.AF_INET:
				label = iface_map.get(iface, iface)
				print(f"  {label}: {addr.address}")

	print(f"  Sent: {stats.bytes_sent // 1024} KB, Received: {stats.bytes_recv // 1024} KB")

def get_datetime():
	now = datetime.datetime.now()
	print(f"\033[1;37mDate & Time\033[0m: {now.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
	print("")
	print("\033[1;92mInformation about system:\033[0m")
	print("-------------------------")
	get_system_info()
	print("-------------------------")
	get_uptime()
	print("-------------------------")
	print("")
	print("\033[1;94mSystem perfomance\033[0m:")
	print("-------------------------")
	get_cpu_temp()
	print("")
	get_memory()
	print("")
	get_disk()
	print("")
	get_network()
	print("-------------------------")
	print("")
	print("-------------------------")
	get_datetime()
	print("-------------------------")
	print("")
	print("-------------------------")
	print("\033[1;91mMade by: AlgirdasFx\033[0m")
	print("-------------------------")
	print("")
