first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

days = []
for i in range(len(first)):
    days.append(first[i] + " is short for " + second[i])

    print(days)