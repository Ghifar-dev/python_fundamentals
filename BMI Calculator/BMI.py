from library import welcome_tag, BMI_Underweight, BMI_overweight, BMI_idealweight
welcome_tag("BMI Index")
Berat_badan = float(input("What is your weight?(kg):"))
Tinggi_badan = float(input("What is your height?(m):"))


BMI = Berat_badan / pow(Tinggi_badan, 2)
print(f"Your Body Measure Index (BMI) is {BMI}" )

if BMI <= 18.5:
    BMI_Underweight()
elif BMI <= 23.0:
    BMI_idealweight()
elif BMI <= 30.0:
    BMI_overweight()
else:
    print("you won't last long lol")
