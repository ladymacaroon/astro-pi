from astro_pi_orbit import ISS
from picamzero import Camera
import PIL.Image
import time

cam = Camera()
iss = ISS()

imagename1 = cam.take_photo("gps_image1.jpg")
image1 = PIL.Image.open(imagename1)

# time.sleep(10)
# imagename2 = cam.take_photo("gps_image2.jpg")
# image2 = PIL.Image.open(imagename1)

with image1 as im:
    px = im.load()
print(px[4, 4])
px[4, 4] = (255, 0, 0)
print(px[4, 4])

image1 = PIL.Image.open(imagename1)