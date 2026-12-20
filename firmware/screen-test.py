#!/usr/bin/env python3
"""
Test script for Pimoroni Display HAT Mini (ST7789)
Tests if the display is working properly
"""

import time
from PIL import Image, ImageDraw, ImageFont

try:
    import st7789
    print("✓ st7789 library imported successfully")
except ImportError:
    print("✗ st7789 library not found. Installing...")
    import os
    os.system("pip3 install displayhatmini --break-system-packages")
    import st7789
    print("✓ st7789 library installed and imported")

# Display HAT Mini Configuration
print("\n=== Display HAT Mini Test ===\n")

try:
    # Create display instance
    # Display HAT Mini uses:
    # - SPI port 0, CS 1
    # - DC pin: 9
    # - Backlight pin: 13
    # - Resolution: 240x240
    print("Initializing display...")
    display = st7789.ST7789(
        port=0,
        cs=1,
        dc=9,
        backlight=13,
        spi_speed_hz=80 * 1000 * 1000,
        width=240,
        height=240,
        rotation=270  # Portrait mode
    )
    print("✓ Display initialized (portrait mode)")

    # Turn on backlight
    display.set_backlight(1)
    print("✓ Backlight turned on")

    # Test 1: Fill screen with colors
    print("\nTest 1: Color test (5 seconds each color)...")

    colors = [
        ("Red", (255, 0, 0)),
        ("Green", (0, 255, 0)),
        ("Blue", (0, 0, 255)),
        ("Yellow", (255, 255, 0)),
        ("White", (255, 255, 255))
    ]

    for name, color in colors:
        print(f"  Displaying {name}...")
        img = Image.new('RGB', (240, 240), color)
        display.display(img)
        time.sleep(5)

    # Test 2: Display text
    print("\nTest 2: Text display...")
    img = Image.new('RGB', (240, 240), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Try to load a font, fallback to default
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        font = ImageFont.load_default()

    # Draw text
    draw.text((20, 100), "Pi-Reader", fill=(255, 255, 0), font=font)
    draw.text((20, 140), "Display Test", fill=(255, 255, 0), font=font)

    display.display(img)
    print("  Text displayed for 10 seconds...")
    time.sleep(10)

    # Test 3: Brutalist style test
    print("\nTest 3: Brutalist UI test...")
    img = Image.new('RGB', (240, 240), (255, 229, 0))  # Yellow background
    draw = ImageDraw.Draw(img)

    # Black border
    draw.rectangle([0, 0, 239, 239], outline=(0, 0, 0), width=6)

    # Title
    draw.text((30, 80), "PI-READER", fill=(0, 0, 0), font=font)
    draw.text((50, 120), "READY!", fill=(0, 0, 0), font=font)

    display.display(img)
    print("  Brutalist UI displayed for 10 seconds...")
    time.sleep(10)

    # Clear screen
    print("\nClearing screen...")
    img = Image.new('RGB', (240, 240), (0, 0, 0))
    display.display(img)

    print("\n✓ All tests passed!")
    print("\nYour Display HAT Mini is working correctly!")

except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Check that SPI is enabled: sudo raspi-config → Interface Options → SPI → Enable")
    print("2. Check physical connections of the Display HAT Mini")
    print("3. Reboot the Pi: sudo reboot")
    print("4. Check that no other process is using the display")
