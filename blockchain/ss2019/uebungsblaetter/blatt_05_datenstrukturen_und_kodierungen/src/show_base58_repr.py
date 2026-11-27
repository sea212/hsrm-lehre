number = 0x07E4410B 
# number = 38761
result = ""
counter = 0

while True:
    place = number % 58
    number //= 58
    result = " + {} * 58^{}".format(place, counter) + result
    counter += 1

    if not number:
        break

print(result[3:])

# Ergebnis: Chain
