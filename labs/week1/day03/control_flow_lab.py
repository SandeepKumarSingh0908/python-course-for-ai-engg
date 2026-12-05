probabilities = [0.73, 0.05, -0.1, 1.5]

for probability in probabilities: 

  if not (0.0 <= probability <= 1.0):
    print("Invalid Input")
  elif probability >= 0.9:
    print("strong_positive")
  elif probability >= 0.5:
    print("positive")
  elif probability >= 0.1:
    print("negative")
  else:
    print("strog_negative")
