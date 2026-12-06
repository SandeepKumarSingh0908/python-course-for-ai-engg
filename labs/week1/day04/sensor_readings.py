readings = [22.5, 23.1, None, 21.8, None, 24.0, 22.9, None, 23.5, 25.0]
total = 0.0
count = 0
for reading in readings:
  if reading is None:
    continue
  else:
    total += reading
    count += 1    
    running_avg = total/count
    print(f"For reading {reading}, running avg is {running_avg}")
  
