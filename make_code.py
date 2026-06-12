import qrcode
import sys

if len(sys.argv) <= 1:
	print('No URL provided')

url = sys.argv[1]
img = qrcode.make(url)

path = 'code.png'

img.save(path)
print('QR code saved as '+path)

