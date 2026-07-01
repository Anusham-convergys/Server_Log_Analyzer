with open("serverlog.txt", "w") as file:
    
    file.write("INFO Server Started\n")
    file.write("INFO User Login\n")
    file.write("ERROR Database Connection Failed\n")
    file.write("WARNING CPU Usage High\n")
    file.write("INFO Backup Started\n")
    file.write("ERROR Memory Full\n")
    file.write("WARNING Disk Space Low\n")
    file.write("INFO Backup Completed\n")
    file.write("ERROR API Timeout\n")
    file.write("INFO User Logout\n")

print("================================")    

print("SERVER HEALTH REPORT")    
print("================================") 

with open("serverlog.txt", "r") as file:
    data = file.read()
    error_count = data.count("ERROR")
    warning_count = data.count("WARNING")
    info_count = data.count("INFO")
     
print("Total INFO logs: ", info_count) 
print("Total WARNING logs: ", warning_count)

print("Total ERROR logs: ", error_count)

status = "Healthy" if error_count == 0 else "Unhealthy" if error_count > 0 and error_count <= 2 else "Critical" if error_count > 2 else "Warning"

print("System Status: ", status)

print("================================")    
print("Report Generated Successfully")
