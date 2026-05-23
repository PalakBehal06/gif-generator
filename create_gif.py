import imageio.v3 as iio
from PIL import Image

filenames = [
    'Desktop/team-pic1.png',
    'Desktop/team-pic2.png'
]

images = []

first = Image.open(filenames[0])
target_size = first.size

images.append(first)

for filename in filenames[1:]:
    img = Image.open(filename)
    img = img.resize(target_size)
    images.append(img)

iio.imwrite('team.gif', images, duration=0.5, loop=0)