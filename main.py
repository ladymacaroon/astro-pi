from astro_pi_orbit import ISS
from picamzero import Camera
import PIL.Image
import time

def count_cloud():
        with image1 as im:
            px = im.load()

            for x in range(508):
                for y in range(380):
                    pixel = px[x, y]

                    if pixel >= (200, 200, 200):
                        (r, g, b) = pixel
                        red.append(r)
                        green.append(g)
                        blue.append(b)

def average_cloud(red, green, blue):
    totalRed = 0
    for x in range(len(red)):
        totalRed += red[x]

    totalRed /= len(red)

    # print(totalRed)

    totalGreen = 0
    for x in range(len(green)):
        totalGreen += green[x]
    
    totalGreen /= len(green)

    # print(totalGreen)

    totalBlue = 0
    for x in range(len(blue)):
        totalBlue += blue[x]
    
    totalBlue /= len(blue)

        # print(totalBlue)
    return (totalRed, totalGreen, totalBlue)


cam = Camera()
iss = ISS()

imagename1 = cam.take_photo("gps_image1.jpg")
image1 = PIL.Image.open(imagename1)

red = []
green = []
blue = []

xcount = 0
ycount = 0

count_cloud()
print(red)
print(green)
print(blue)

(averageRed, averageGreen, averageBlue) = average_cloud(red, green, blue)

print(averageRed)
print(averageGreen)
print(averageBlue)