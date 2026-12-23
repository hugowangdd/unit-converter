# length_converter.py v1
# 單位轉換工具：把公尺換算成公里、公分、英呎

def meter_to_km(meters):
    return meters / 1000.0

def meter_to_cm(meters):
    return meters * 100.0

def meter_to_feet(meters):
    return meters * 3.28084

def main():
    meters = float(input("請輸出長度(公尺): "))
    print(f"{meters} 公尺 = {meter_to_km(meters)} 公里")
    print(f"{meters} 公尺 = {meter_to_cm(meters)} 公分")
    print(f"{meters} 公尺 = {meter_to_feet(meters)} 英呎")

if __name__ == "__main__":
    main()