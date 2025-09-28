
## Lecture provided imports-----
import jetson.inference
import jetson.utils
from jetson.inference import detectNet
from jetson.utils import videoSource, videoOutput
# import argparse
##-----------------------------

# import sys
# import select
import numpy as np
import cv2

font = jetson.utils.cudaFont()

## Lecture provided framworks-----

# parser = argparse.ArgumentParser(description="Classify the action/activity of an image sequence.", 
#                                  formatter_class=argparse.RawTextHelpFormatter)
# parser.add_argument("output", type=str, default="", nargs='?', help="URI of the output stream")
# try:
#     args = parser.parse_known_args()[0]
# except:
#     print("")
#     parser.print_help()
#     sys.exit(0)

net = detectNet("ssd-mobilenet-v2", threshold=0.5)

'''
camera = videoSource("/dev/video0")
# output = videoOutput(args.output, argv=sys.argv)
display = videoOutput("display://0")

while display.IsStreaming():
    
    img = camera.Capture()

    if img is None:
        print("Camera is disconneted, or img is not captured")
        continue
    detections = net.Detect(img)
'''
##-----------------------------------------------------
# Detection info display

img_path = input("Please input img path:\n")
save_name = input("Please input save name:\n")
# img_path = '/home/nvidia/jetson-inference/data/images/cat_2.jpg'
img = cv2.imread(img_path)
rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

# print(type(rgb))
cuda_img = jetson.utils.cudaFromNumpy(rgb)
# print(type(cuda_img))

detections = net.Detect(cuda_img)

for i, detection in enumerate(detections):
    # Extract info for each detection
    class_id = detection.ClassID
    class_name = net.GetClassDesc(class_id)
    confidence = detection.Confidence
    left = detection.Left
    right = detection.Right
    top = detection.Top
    bot = detection.Bottom

    # Calculated info
    width = detection.Width
    height = detection.Height
    area = detection.Area
    center_x = detection.Center[0]
    center_y = detection.Center[1]

text = f"Class:{class_name}(ClassID:{class_id}),\n\
Confidence:{confidence:.3f},\n\
BBox:Top:{top:.2f},Bottom:{bot:.2f},\n\
      Left:{left:.2f},Right:{right:.2f},\n\
Width:{width:.2f}, Height:{height:.2f},\n\
Area:{area:.3f},\n\
Center:({center_x:.1f},{center_y:.1f}).\n"
lines = text.split('\n')

cv2.rectangle(img,(int(left),int(top)),(int(right),int(bot)),(0,255,0),2)

for i,line in enumerate(lines):
    y = int(top+30) + i*20
    cv2.putText(img,line,(int(left)+10, y),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255, 255, 255),1,cv2.LINE_AA)
cv2.circle(img,(int(center_x),int(center_y)),3,(255,0,0),-1)

cv2.imshow('Result', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite(save_name + '.jpg',img)

# To the terminal
print(text)
print("-"*70)



## Lecture provided framworks-----
    # display.Render(img)
    # output.Render(img)
    # display.SetStatus(f"FPS:{net.GetNetworkFPS():.1f}")
    # output.SetStatus("actionNet {:s} | Network {:.0f} FPS".format(net.GetNetworkName(), net.GetNetworkFPS()))
    # net.PrintProfilerTimes()
##-----------------------------------------------------
'''
# Exit
if sys.stdin in select.select([sys.stdin],[],[],0)[0]:
    key = sys.stdin.read(1)
    if key=="q":
        break
'''