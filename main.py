import qrcode

data = input("Enter the text to encode: ").strip()
filename = input("Enter the filename to save the QR code (e.g., 'qrcode.png'): ").strip()
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(data)
qr.make_image(fill_color="black", back_color="white").save(filename)
print(f"QR code saved as {filename}")