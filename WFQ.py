# Input packets
input_packets = [
    "S Mary", "P Dee", "P Dee", "P Dee", "E Eileen",
    "E Mike", "E Joe", "P Dee", "E Vicky", "E George",
    "P Dee", "P Joe", "E Sally", "P Joe", "S Pete",
    "P Dee", "S Bill", "S Chase", "E Price", "P Dee",
    "E Sue"
]

# Make three queues (lists)
premium = []
standard = []
economy = []

# Put each packet into the right queue
for packet in input_packets:
    kind, name = packet.split(maxsplit=1)
    if kind == "P":
        premium.append(name)
    elif kind == "S":
        standard.append(name)
    elif kind == "E":
        economy.append(name)

# Now print them in the 3P, 2S, 1E pattern
while premium or standard or economy:
    # 3 Premium
    for _ in range(3):
        if premium:
            print("P", premium.pop(0))

    # 2 Standard
    for _ in range(2):
        if standard:
            print("S", standard.pop(0))

    # 1 Economy
    if economy:
        print("E", economy.pop(0))