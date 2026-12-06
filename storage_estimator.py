student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

total_mb = file_count * average_size_mb # Calculate the total storage required in megabytes
total_gb = total_mb / 1024 # Convert the total storage from MB to GB
total_megabits = total_mb * 8 # Convert megabytes into megabits (1 MB = 8 megabits)
# Calculate storage required for multiple backup copies
storage_needed_copies = number_of_backup_copies * total_mb
storage_needed_copies_gb = storage_needed_copies / 1024

# Calculate the ideal file transfer time in seconds and minutes
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
transfer_hours = transfer_minutes / 60

print("-----STORAGE ESTIMATOR-----")
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Storage for backup copies (MB):", storage_needed_copies)
print("Storage for backup copies (GB):", storage_needed_copies_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Ideal transfer time (hours):", transfer_hours)
