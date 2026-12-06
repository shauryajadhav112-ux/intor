name = input("Enter your real name, Agent: ")
gadget = input("Enter your favourite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
heigt_m = 1.65
is_active = True

print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent Number:", agent_number, "-> type:", type(agent_number))
print("Speed Rating", speed_rating, "-> type:", type(speed_rating))
print("Mission Count:", mission_count, "-> type", type(mission_count))

agent_number_text = str(agent_number)
print(agent_number_text,type(agent_number_text))
f = name[0:3]
l = name[-1:]
code= f + l
print(f,l,code)