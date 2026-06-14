import base64

data = 'iVBORw0KGgoAAAANSUhEUgAAArAAAAKeCAIAAADSgL+nAAAQAElEQVR4nOydBWAcx9XH357YMjMzM8WMYaaGGdqmlLZpvzZpmqb49WtSTDlNGuY4DI4dxzEzMzOzLdmyJOv2++/Owizenu4ky9L7RVnP7c7Ozs7Ce/Pem9nMxx//BQFFIR1VVclCXymtiZGRy5VZMRdW'
with open('sdi_market/installer_overlay.png', 'wb') as f:
    f.write(base64.b64decode(data))
print('saved sdi_market/installer_overlay.png')
