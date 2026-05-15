import cv2
import numpy
import time
for photo in range(1,21):
	time.sleep(0.5) 
	myimg = cv2.imread(str(photo)+'.png')
	avg_color_per_row = numpy.average(myimg, axis=0)
	avg_color = numpy.average(avg_color_per_row, axis=0)
	print '%s.png\n Average HEX color: #%02x%02x%02x\n RGB Vector magnitude: %.2f' % (photo, avg_color[2], avg_color[1], avg_color[0], numpy.linalg.norm(avg_color))
