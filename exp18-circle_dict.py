from typing import Final

radius: dict[str, float] = {"rad1": 1.02, "rad2": 2.5, "rad3": 2.5}

PI: Final[float] = 3.14

print("AREA OF THE CIRCLES\n")
area = {item: PI * (value**2) for (item, value) in radius.items()}
print(f"Area of the circles:\n{area.values()}\n")

print("CIRCUMFERENCE OF THE CIRCLES\n")
circumference = {item: PI * value for (item, value) in radius.items()}
print(f"Circumferences of the circles:\n{circumference.values()}\n")
