records = [{"id": 1, "value": 42, "quality": "high"},{"id": 2, "value": None, "quality": "low"}, {"id": 3, "value": -5, "quality": "high"}, {"id": 4, "value": 100, "quality": "medium"}, {"id": 5, "value": 0, "quality": "high"}]

quality_validator = ["high","medium"]

def validate_records(record):
  value = record["value"]
  quality = record["quality"]
  if value is None:
    print("REJECTED: Value is missing")
  elif value < 0:
    print("REJECTED: Value is negative")
  elif not (quality in quality_validator):
    print("REJECTED: Quality is not high or medium")
  else:
    print("ACCEPTED: Record is Validated")

for record in records:
  validate_records(record)
