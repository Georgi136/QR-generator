import qrcode
from PIL import Image

# Data you want encoded
data = "https://velorasolutions.eu/book"

# Create QR code instance
qr = qrcode.QRCode(
    version=1,  # size (1 = small, higher = bigger)
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # high error correction
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

# Generate image
img = qr.make_image(fill_color="black", back_color="white")

# Optional: add logo in center (GQ-style branding)
logo = Image.open("logo.png")
logo_size = 80

logo = logo.resize((logo_size, logo_size))
pos = ((img.size[0] - logo_size) // 2, (img.size[1] - logo_size) // 2)
img.paste(logo, pos)

# Save QR code
img.save("gq_style_qr.png")

print("QR code generated!")