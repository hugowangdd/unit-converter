# length_converter.py v4
# 單位轉換工具：長度 + 溫度，含輸入驗證

def meter_to_km(meters):
    return meters / 1000.0

def meter_to_cm(meters):
    return meters * 100.0

def meter_to_feet(meters):
    return meters * 3.28084

def feet_to_meter(feet):
    return feet / 3.28084

def inch_to_meter(inches):
    return inches / 39.3701

def celsius_to_fahrenheit(c):
    return c * 9.0 / 5.0 + 32.0

def fahrenheit_to_celsius(f):
    return (f - 32.0) * 5.0 / 9.0

def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("這不是數字，請重新輸入。")

def main():
    meters = ask_float("請輸入長度(公尺): ")
    print(f"{meters} 公尺 = {meter_to_km(meters)} 公里")
    print(f"{meters} 公尺 = {meter_to_cm(meters)} 公分")
    print(f"{meters} 公尺 = {meter_to_feet(meters)} 英呎")

    feet = ask_float("請輸入長度(英呎): ")
    print(f"{feet} 英呎 = {feet_to_meter(feet)} 公尺")
    print(f"{feet} 英呎 = {feet * 12.0} 英吋")

    c = ask_float("請輸入溫度(攝氏): ")
    print(f"{c} 度C = {celsius_to_fahrenheit(c)} 度F")
    print(f"{c} 度C 再轉回華氏 = {fahrenheit_to_celsius(celsius_to_fahrenheit(c))} 度C")

if __name__ == "__main__":
    main()