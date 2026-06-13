import math

max_i = 40 

# 1. 初始化資料與常數
y0_target = 0.51713
x = 1.0 / 1.647
y = y0_target / 1.647
phi = 0.0

theta = [math.degrees(math.atan(2**-i)) for i in range(max_i)]
history = []

# 將輸出目標設為寫入檔案
with open("VectorMode.txt", "w", encoding="utf-8") as f:
    # 寫入表頭
    f.write(f"{'i':<4} | {'xi':<24} | {'yi':<24} | {'i':<4} | {'phi_i (deg)':<22}\n")
    f.write("-" * 85 + "\n")

    # 2. 進行 CORDIC 疊代
    for i in range(max_i):
        d = -1 if y >= 0 else 1
        history.append((i, x, y, d, phi))
        
        # 寫入每一輪的數據
        f.write(f"{i:<4} | {x:<24.20f} | {y:<24.20f} | {d:<4} | {phi:<22.16f}\n")
        
        next_x = x - y * d * (2**-i)
        next_y = y + x * d * (2**-i)
        next_phi = phi - d * theta[i]
        
        x, y, phi = next_x, next_y, next_phi

    f.write("-" * 85 + "\n")

    # 3. 尋找 y 的絕對值最小的那一輪並寫入
    best_step = min(history, key=lambda item: abs(item[2]))
    f.write(f"\n[結果分析]\n")
    f.write(f"在總共 {max_i} 次迭代中，當 y 絕對值最小時 (在 i = {best_step[0]} 輪):\n")
    f.write(f"  yi   = {best_step[2]:.20f}\n")
    f.write(f"  phi_i = {best_step[4]:.16f}°\n")

print("計算完成！請到專案資料夾中開啟 'VectorMode.txt' 查看。")