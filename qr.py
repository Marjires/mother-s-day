import qrcode

# YOUR WEBSITE LINK
my_link = "https://marjires.github.io/mother-s-day/"

# CREATE QR
qr = qrcode.QRCode(
    version=1,
    box_size=12,
    border=4
)

qr.add_data(my_link)
qr.make(fit=True)

# PURPLE QR
img = qr.make_image(
    fill_color="#9333ea",
    back_color="white"
)

# SAVE
img.save("mothers_day_qr.png")

print("💜 QR Code Created!")