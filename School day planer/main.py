print("=== Smart School Day Planner ===")
print("Answer 2 quick questions and I will plan your day!?n")

day = input("What day is it? (Monday to Sunday): ").strip().capitalize()
homework = input("Is your homework done? (yes / no): ").strip().capitalize()

print()
print(f"=== Your Plan for{day} ===")

if day in ("Saturday", "Sunday"):
    print("Day type    :Weekend - enjoy your free time!")
elif day == "Monday":
    print("Day type    :First day of the week. Pack your  weekly planner.")
elif day == "friday":
    print("Day type    :Last school day. Return library books today.")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("DAy type    :Rebular school day. Stay focused!")
else:
    print("Day type    : Day not recognised. Plasecheck the spelling.")

if not (homework == "yes"):
    print("Homework    :Not done yet. Finish it before going out!")
if day == "monday" and not (homework == "yes"):
    print("Best plan   : Stay in, finish homework, then watch your favourite show.")
elif homework == "yes" and not (day in ("Saturday", "Sunday")):
    print("Best plan   : All set for a great school day - you are prepared!")
elif day in ("Saturday", "Sunday") and homework == "yes":
    print("Best plan   : Perfect weekend weather - head outside and have fun!")
else:
    print("Best plan   : Take it one step at a time - you have got this!")

print()
print("Plan complete! Have a wonderful day!")