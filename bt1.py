# (1) PHAN TICH LOI

# Trace code voi heart_rate = 135

# if heart_rate > 100
# 135 > 100 -> True

# Chuong trinh in:
# Priority: YELLOW

# Cac elif ben duoi bi bo qua.

# Giai thich:
# if-elif-else duoc thuc thi
# tu tren xuong duoi.
# Khi gap dieu kien True dau tien,
# chuong trinh se dung va khong kiem tra tiep.

# Nguyen nhan:
# Dieu kien heart_rate > 100
# dat truoc heart_rate > 120
# nen 135 BPM bi xep YELLOW thay vi RED.



# (2) SUA LOI

print("--- EMERGENCY TRIAGE SYSTEM ---")

heart_rate = int(input("Enter patient's heart rate (bpm): "))

# He thong phan loai uu tien

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")

elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")

elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")

else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")