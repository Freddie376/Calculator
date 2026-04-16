from multiprocessing.spawn import _main
def convert_length(value, from_unit, to_  ):
    length_units = {  
        "meters": 1,
        "kilometers": 0.001,
        "miles": 0.000621371,
        "feet": 3.28084,
        "inches": 39.3701
    }

def convert_weight (value, from_unit, to_unit):
    weight_units = {
        "grams": 1 ,
        "kilograms": 0.001 ,
        "pounds": 0.00220462 ,
        "onces": 0.035274
    }
    return value * (weight_units[to_unit] / weight_units[from_unit])

def convert_temperature(value, from_unit, to_unit):
    if from_unit == "celsius" and to_unit == "fahrenheit":
        return (value * 9/5) + 32
    elif from_unit == "fahrenheit" and to_unit == "celsius":
        return (value - 32) * 5/9
    elif from_unit == "celsus" and to_unit == "kelvin":
        return value + 273.15
    elif from_unit == "kelvin" and to_unit == "celsius":
        return value - 273.15
    else:
        return value

    def main():
        print("Measurenent Concerter") 
        category = input("Choose category (lenghth/weight/temperature)").lower()
        value = float(input("Enter value"))
        from_unit = input("Enter from unit:").lower()
        to_unit = input("Enter to unit:").lower()

        if category == "length":
            result = convert_length(value, from_unit, to_unit)
        elif category == "weight":
            result = convert_weight(value, from_unit, to_unit)
        elif category == "temperature":
            result = convert_temperature(value, from_unit, to_unit)
        else:
            print("Invalid category!")
            return
        
        print(f"{value} {from_unit} is {result:,2f} {to_unit}")

if __name__ == "__name__":
 _main()