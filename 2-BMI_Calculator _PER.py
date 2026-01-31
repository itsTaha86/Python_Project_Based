# global variables and imports



# get infos from user
def get_data():
    weight = float(input("لطفا مقدار وزن خود را به کیلوگرم وارد کنید: "))
    height = float(input("لطفا مقدار قد خود را به متر وارد کنید: "))
    return weight, height


# calculate bmi
def calculate(weight, height):
    bmi = weight // (height**2)
    return bmi


# analysis
def analysis(bmi):
    situation = None
    if bmi < 18.5:
        situation = "کمبود وزن"
    elif 18.5 <= bmi < 25:
        situation = "متعادل"
    elif 25 <= bmi < 30:
        situation = "اضافه وزن"
    elif 30 <= bmi < 35:
        situation = "چاق"
    else:
        situation = "خیلی چاق"

    print(f"شاخص توده بدنی شما {bmi} است\nوضعیت: {situation}")

# run the program
def main():
    weight, height = get_data()
    bmi = calculate(weight, height)
    analysis(bmi)



# main function
if __name__ == "__main__":
    main()