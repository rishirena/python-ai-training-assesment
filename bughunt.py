#Bug 1 — Variable aur Print
#Given Code
#vehicle_count = 15
#green_time = 10 + vehiclecount * 2
#print('Green time:', green_time)


#issue:  Variable name galat likha hua hai.
# Error- vehiclecount is not defined  
#fixed code -
vehicle_count = 15
green_time = 10 + vehicle_count * 2
print('Green time:', green_time)




# Bug 2 — if condition
# Given Code
# signal_state = 'GREEN'

# if signal_state = 'GREEN':
#     print('Gaadiyaan chal sakti hain!')
# else:
#     print('Ruko!')

# Issue:
# 
#  Condition mein = use kiya gaya hai.
# Comparison ke liye == use hota hai.

# fixed code - 

signal_state = 'GREEN'

if signal_state == 'GREEN':
    print('Gaadiyaan chal sakti hain!')
else:
    print('Ruko!')



# Bug 3 — Loop aur List
# Given Code
# #  List aur Loop
# # Given Code
# lanes = ['North', 'South', 'East', 'West']

# for lane in lanes
#     print('Lane:', lane)


#issue -SyntaxError: expected ':'

# fixed code - 
lanes = ['North', 'South', 'East', 'West']
for lane in lanes:
    print('Lane:', lane)







#     Bug 4 — OpenCV
# Given Code
import cv2

img = cv2.imread('traffic.jpg')

cv2.imshow('Traffic', img)

cv2.destroyAllWindows()


#issue - cv2.waitKey() missing hai.

# fixed code -
import cv2

img = cv2.imread('traffic.jpg')

cv2.imshow('Traffic', img)

cv2.waitKey(0)

cv2.destroyAllWindows()






# Bug 5 — YOLO Detection
# Given Code
from ultralytics import YOLO
import cv2

model = YOLO('yolov8n.pt')

img = cv2.imread('traffic.jpg')

results = model(img)

for box in results.boxes:
    class_id = int(box.cls[0])
    print(model.names[class_id])



    # issue - results ek list hoti hai.

# Direct results.boxes access nahi kar sakte.

# Pehle first result nikalna padega:

# results[0]





# fixed code - 
from ultralytics import YOLO
import cv2

model = YOLO('yolov8n.pt')

img = cv2.imread('traffic.jpg')

results = model(img)

for box in results[0].boxes:
    class_id = int(box.cls[0])
    print(model.names[class_id])