with open('output.txt', 'rb') as f:
    data = f.read()
try:
    text = data.decode('utf-16')
except UnicodeError:
    text = data.decode('utf-16-le', errors='replace')
print(text)