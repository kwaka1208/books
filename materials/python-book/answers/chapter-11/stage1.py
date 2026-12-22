open_time = "11:30"
close_time = "14:00"

with open("log.txt", "w", encoding="utf-8") as file:
    file.write(f"Open: {open_time}\n")
    file.write(f"Close: {close_time}\n")

with open("log.txt", encoding="utf-8") as file:
    print(file.read())
