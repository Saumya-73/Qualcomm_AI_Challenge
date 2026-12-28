import os

print("PROJECT DIRECTORY")

print("Current Folder:", os.getcwd())

print("\nFiles Available:")

for file in os.listdir():
    print(file)

print("\nFILE NAVIGATION COMPLETED")