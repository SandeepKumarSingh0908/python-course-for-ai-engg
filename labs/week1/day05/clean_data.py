def validate_nulls(records, rules_config):
  if not rules_config.get("remove_nulls", False):
    return records
  local_records = []
  for record in records:
    if any(value is None for value in record.values()):
      continue
    else:
      local_records.append(record)
  return local_records

def validate_required_fields(records, rules_config):
  local_records = []
  required = rules_config.get("required_fields",[])
  for record in records:
    if all(field in record for field in required):
      local_records.append(record)
  return local_records

def validate_min_value(records, rules_config):
  local_records = []
  min_value = rules_config.get("min_value",{})
  for record in records:
    if all(record.get(field,float("-inf")) >= value for field, value in min_value.items()):
      local_records.append(record)
  return local_records

def clean_data(records, **rules):
  non_null_records = validate_nulls(records,rules)
  required_field_records = validate_required_fields(non_null_records, rules)
  final_records = validate_min_value(required_field_records, rules)
  return final_records

# Test
records = [
    {"name": "Alice", "age": 30, "score": 85},
    {"name": "Bob",   "age": None, "score": 90},
    {"name": "Carol", "score": 70},               # missing "age"
    {"name": "Dave",  "age": 22, "score": -5},    # score below 0
    {"name": "Eve",   "age": 28, "score": 95},
]

result = clean_data(
    records,
    remove_nulls=True,
    required_fields=["name", "age"],
    min_value={"score": 0},
)

print(result)
