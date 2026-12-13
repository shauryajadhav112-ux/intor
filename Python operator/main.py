a = 120
b = 85
c = 150
d = 95
e = 110

total  = a + b + c + d + e
average = total / 5

print("Total harvest :", total, "kg")
print("Average per field :", average, "kg")

price_per_kg = 15
earning = total * price_per_kg
print("total earning    :Rs.", earning)

bags     = total //25
leftover = total %25

print("Full bags pcaked    :", bags)
print("leftover grain      :", leftover, "kg")

last_year = 500
print("Better than last year?   :", total > last_year)
print("same as last year?       :", total == last_year)
print("At least as good         :", total >= last_year)

total += 30
print("After bonus crop      :", total, "kg")

# Subtract 15 kg saved as seeds for next season
total -= 15
print("After seeds reserve :", total, "kg")

bags = total //25
print("Final bags packed  :", bags)
