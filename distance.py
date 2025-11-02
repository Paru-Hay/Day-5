x1, y1 = input("Enter the coordinates of point 1 (x1 y1): ").split()
x2, y2 = input("Enter the coordinates of point 2 (x2 y2): ").split()
x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
distance = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
print(f"The distance between point 1 ({x1}, {y1}) and point 2 ({x2}, {y2}) is {distance}")