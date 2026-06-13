import math

# 設定迭代總次數（40次最適合觀察雙精度浮點數的極限）
max_i = 40  

# 1. 初始化資料
# 題目要求 x0 < 1，因此將 x0 設為 1 / 1.647 ≈ 0.60716
x = 1.0 / 1.647
y = 0.0
phi = 67.0  # 目標旋轉角度為 67 度

# 自動生成 CORDIC 角度表 (以度為單位)
theta = [math.degrees(math.atan(2**-i)) for i in range(max_i)]
history = []

# 將結果輸出並寫入到文字檔
with open("RotationMode.txt", "w", encoding="utf-8") as f:
    f.write(f"{'i':<4} | {'xi':<24} | {'yi':<24} | {'di':<4} | {'phi_i (deg)':<22}\n")
    f.write("-" * 85 + "\n")

    # 2. 進行 CORDIC 旋轉模式疊代
    for i in range(max_i):
        # 旋轉模式下：若 phi_i >= 0 則 d_i = 1，否則 d_i = -1
        d = 1 if phi >= 0 else -1
        
        # 紀錄當前這一輪的狀態
        history.append((i, x, y, d, phi))
        
        # 寫入每一輪的數據 (高精確度顯示)
        f.write(f"{i:<4} | {x:<24.20f} | {y:<24.20f} | {d:<4} | {phi:<22.16f}\n")
        
        # 計算下一輪的數值 (i+1)
        next_x = x - y * d * (2**-i)
        next_y = y + x * d * (2**-i)
        next_phi = phi - d * theta[i]
        
        x, y, phi = next_x, next_y, next_phi

    f.write("-" * 85 + "\n")

    # 3. 尋找 phi 的絕對值最小（最接近 0）的那一輪，這代表角度最逼近 67 度
    best_step = min(history, key=lambda item: abs(item[4]))
    
    # 數學理論值對照
    exact_cos = math.cos(math.radians(67.0))

print("【計算完成】請至專案資料夾開啟 'RotationMode.txt' 進行查看！")
