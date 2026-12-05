# Person 1
weight_1 = 52.0
height_1 = 1.65

# Person 2
weight_2 = 85.0
height_2 = 1.75

# Person 3
weight_3 = 110.0
height_3 = 1.70

def bmi_category(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    elif bmi < 30:
        return "overweight"
    else:
        return "obese"

# For each person:
# 1. Compute BMI
person_1_bmi = weight_1 / (height_1 ** 2)
person_2_bmi = weight_2 / (height_2 ** 2)
person_3_bmi = weight_3 / (height_3 ** 2) 
# 2. Print the BMI rounded to 1 decimal place
print(f"Person1 BMI: {round(person_1_bmi,1)}, {getObeseCategory(person_1_bmi)}")
print(f"Person2 BMI: {round(person_2_bmi,1)}, {getObeseCategory(person_2_bmi)}")
print(f"Person3 BMI: {round(person_3_bmi,1)}, {getObeseCategory(person_3_bmi)}")
# 3. Use chained comparisons to determine category:

#    underweight (<18.5), normal (18.5-24.9), overweight (25.0-29.9), obese (>=30)
