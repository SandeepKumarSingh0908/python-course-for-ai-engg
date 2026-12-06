data = [4, 1, 7, 2, 7, 3, 7, 1]

def mean(values):
  return sum(values)/len(values)

def median(values):
  s = sorted(values)
  n = len(s)
  mid = n // 2
  return values[mid] if mid % 2 == 1 else (s[mid+1] + s[mid])/2

def test():
  print(f"Mean: {mean(data)}")
  print(f"Median: {median(data)}")

test()
