import imageio.v3 as iio

filenames = ['JK1.jpg', 'JK.jpg']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('team.gif', images, duration = 500, loop = 0)