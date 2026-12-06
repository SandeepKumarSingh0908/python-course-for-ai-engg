MAX_STEPS = 100
start_value = 100.0
multiplication_factor = 0.85
steps = 1
while(steps <= MAX_STEPS):
  start_value *= multiplication_factor
  if(start_value < 1.0):
    print("Converged")
    break
  steps+=1
else:
  print("Reached End without converegence")
