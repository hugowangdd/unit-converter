# length_converter.py v2
# 單位轉換工具：公尺 -> 公里/公分/英呎；英呎/英吋 -> 公尺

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

def main():
    meters = float(input("請輸入長度(公尺): "))
    print(f"{meters} 公尺 = {meter_to_km(meters)} 公里")
    print(f"{meters} 公尺 = {meter_to_cm(meters)} 公分")
    print(f"{meters} 公尺 = {meter_to_feet(meters)} 英呎")

    feet = float(input("請輸入長度(英呎): "))
    print(f"{feet} 英呎 = {feet_to_meter(feet)} 公尺")
    print(f"{feet} 英呎 = {feet * 12.0} 英吋")

if __name__ == "__main__":
    main()