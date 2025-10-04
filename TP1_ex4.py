with open("arc-en-ciel.txt","w") as rainbowfire:
    rainbowfire.write("red \n orange \n yellow \n green \n blue \n indigo \n violet")
with open("arc-en-ciel.txt", "r") as rainbowfire:
    arc_lines = rainbowfire.readlines()

arc_lines.sort()

for color in arc_lines:
    print(color.strip())