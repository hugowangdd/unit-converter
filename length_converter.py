# length_converter.py v7
# 單位轉換工具：長度 + 溫度，含輸入驗證、彙整報表與參考表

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

def summarize(conversions):
    lines = []
    for label, value in conversions.items():
        lines.append(f"  {label}: {value:.2f}")
    return "\n".join(lines)

def show_temperature_table():
    print("攝氏 -> 華氏參考表：")
    for c in [0, 20, 37, 100]:
        print(f"  {c} 度C = {celsius_to_fahrenheit(c)} 度F")

def main():
    meters = ask_float("請輸入長度(公尺): ")
    feet = ask_float("請輸入長度(英呎): ")
    c = ask_float("請輸入溫度(攝氏): ")
    conversions = {
        f"{meters} 公尺 -> 公里": meter_to_km(meters),
        f"{meters} 公尺 -> 公分": meter_to_cm(meters),
        f"{meters} 公尺 -> 英呎": meter_to_feet(meters),
        f"{feet} 英呎 -> 公尺": feet_to_meter(feet),
        f"{feet} 英呎 -> 英吋": feet * 12.0,
        f"{c} 度C -> 度F": celsius_to_fahrenheit(c),
    }
    print("轉換結果彙整：")
    print(summarize(conversions))
    show_temperature_table()

if __name__ == "__main__":
    main()