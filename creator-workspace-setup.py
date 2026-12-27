import os

title = input("What is the title of the next video?")

print("Project in preparation:" , title)

os.makedirs(f"{title}/audio")
os.makedirs(f"{title}/script")
os.makedirs(f"{title}/images")

print("The folders have been created successfully.")