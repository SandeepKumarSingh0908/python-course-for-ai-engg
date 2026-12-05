# Block A
score = 85
if score >= 60:
    status = "pass"
else:
    status = "fail"

#In ternary
status = "pass" if score >= 60 else "fail"

# Block B
value = None
if value is None:
    display = "N/A"
else:
    display = str(value)

#In ternary
value = "N/A" if value is None else str(value)

# Block C
temperature = 102.5
if temperature > 100.4:
    alert = "FEVER"
else:
    alert = "NORMAL"

#In ternary
alert = "FEVER" if temperature > 100.4 else "NORMAL"
