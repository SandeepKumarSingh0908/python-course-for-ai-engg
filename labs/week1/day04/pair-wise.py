points_a = [(0, 0), (1, 1), (2, 2)]
points_b = [(3, 3), (4, 4)]

for x1,y1 in points_a:
  for x2,y2 in points_b:
    print(f"For X1: {x1}, Y1: {y1}, X2: {x2}, Y2: {y2} eucliean distance is {((x1-x2)**2 + (y1-y2)**2) ** 0.5}")
