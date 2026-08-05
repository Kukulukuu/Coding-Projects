'''
Assign Programs with ram, cpu, and storage usages
Output results
Assign true if usages are above given.
'''
totalRam = 16
totalCpuCores = 8 
totalStorage = 512

programName = "USE RESOURCES"
ramUsage = 8
cpuUsage = 4
storageUsage = 512

ramAvailable = totalRam - ramUsage
cpuCoresAvailable = totalCpuCores - cpuUsage  
storageAvailable = totalStorage - storageUsage

criticalRam = ramAvailable < 1
criticalCpu = cpuCoresAvailable < 1
criticalStorage = storageAvailable < 1

print("Our Total Ram:", totalRam)
print("Our Total CPU cores:", totalCpuCores)
print("Our Total Storage:", totalStorage)
print(programName, " is running")
print("Opening system viewer")
print("Ram available: ", ramAvailable, "| Critical Alert: ", criticalRam)
print("CPU CORES available: ", cpuCoresAvailable, "| Critical Alert: ", criticalCpu)
print("Storage available: ", storageAvailable, "| Critical Alert: ", criticalStorage)