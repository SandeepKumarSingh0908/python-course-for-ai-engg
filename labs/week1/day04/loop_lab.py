for num in range (1,51):
  if num > 40:
    continue
  elif num % 3 == 0 and num % 5 == 0:
    print("Checkpoint")
  elif(num % 3 == 0):
    print("Batch")
  elif(num % 5 == 0):
    print("Epoch")
  else:
    print(num)
