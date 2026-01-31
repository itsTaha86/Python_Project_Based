# global variables and imports



# get infos from user
def get_data():
    weight = float(input("Please enter your weight (kg): "))
    height = float(input("Please enter your height (m): "))
    return weight, height


# calculate bmi
def calculate(weight, height):
    bmi = (weight // (height**2))
    return bmi


# analysis
def analysis(bmi):
    situation = None
    if bmi < 18.5:
        situation = "Under weight"
    elif 18.5 <= bmi < 25:
        situation = "Normal"
    elif 25 <= bmi < 30:
        situation = "Over weight"
    elif 30 <= bmi < 35:
        situation = "Obese"
    else:
        situation = "Extreamly obese"

    print(f"You're bmi is {bmi} and you are {situation}")

# run the program
def main():
    weight, height = get_data()
    bmi = calculate(weight, height)
    analysis(bmi)



# main function
if __name__ == "__main__":
    main()