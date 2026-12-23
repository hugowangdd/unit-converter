# length_converter.py v6 (BUG: fahrenheit missing +32)
# 单位转换工具：长度 + 温度，含输入验证与彙整报表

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
    return c * 9.0 / 5.0

def fahrenheit_to_celsius(f):
    return (f - 32.0) * 5.0 / 9.0

def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("这不是数字，请重新输入。")

def summarize(conversions):
    lines = []
    for label, value in conversions.items():
        lines.append(f"  {label}: {value:.2f}")
    return "\n".join(lines)

def main():
    meters = ask_float("请输入长度(公尺): ")
    feet = ask_float("请输入长度(英呎): ")
    c = ask_float("请输入温度(摄氏): ")
    conversions = {
        f"{meters} 公尺 -> 公里": meter_to_km(meters),
        f"{meters} 公尺 -> 公分": meter_to_cm(meters),
        f"{meters} 公尺 -> 英呎": meter_to_feet(meters),
        f"{feet} 英呎 -> 公尺": feet_to_meter(feet),
        f"{feet} 英呎 -> 英吋": feet * 12.0,
        f"{c} 度C -> 度F": celsius_to_fahrenheit(c),
    }
    print("转换结果彙整：")
    print(summarize(conversions))

if __name__ == "__main__":
    main()