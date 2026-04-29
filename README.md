# QR Code Generator

A Windows desktop application for generating QR codes with logo support.

## Features

### 1. URL/Text QR Code
- Generate QR codes from any URL or plain text
- **Logo Support** - Add your own logo/image in the center
- **Error Correction** - Choose from 4 levels:
  - Low (7%)
  - Medium (15%)
  - Quartile (25%)
  - High (30%) - Recommended when using a logo
- **Custom Colors** - Change fill and background colors

### 2. WiFi QR Code
- Generate QR codes for automatic WiFi connection
- **SSID** - Network name
- **Password** - WiFi password (with show/hide toggle)
- **Security Type** - WPA/WPA2, WEP, or Open (None)
- **Hidden Network** - Support for hidden WiFi networks
- **Logo Support** - Add logo to WiFi QR codes
- **Custom Colors** - Customize appearance

When scanned with a phone, the WiFi QR code automatically connects to the network without typing credentials.

## Installation

1. Navigate to the `dist` folder
2. Run `QR_Generator.exe`
3. No installation required - it's a standalone application

## Usage

### Generating URL/Text QR Codes
1. Open the application
2. Stay on the "URL/Text" tab
3. Enter your URL or text
4. (Optional) Click "Select Logo" to add a logo
5. Choose error correction level
6. Customize colors if desired
7. Click "Generate QR Code"
8. Choose where to save the PNG file

### Generating WiFi QR Codes
1. Open the application
2. Click the "WiFi" tab
3. Enter your network name (SSID)
4. Enter the password
5. Select security type (WPA/WPA2, WEP, or None)
6. Check "Hidden Network" if applicable
7. (Optional) Add a logo
8. Customize colors if desired
9. Click "Generate WiFi QR Code"
10. Save the QR code

## Requirements

- Windows 10/11
- No additional software needed (for the .exe)