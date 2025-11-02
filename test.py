"""
VPython Browser Test
"""
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

from vpython import *

print("\n" + "=" * 60)
print("🌐 VPYTHON BROWSER TEST")
print("=" * 60)
print("Status: Initializing VPython...")
print("\nWhat should happen:")
print("  1. Your default web browser should open")
print("  2. A new tab will show the 3D scene")
print("  3. You'll see a spinning red sphere")
print("\nIf browser doesn't open automatically:")
print("  - Look for a URL in this console (http://localhost:####)")
print("  - Copy and paste it into your browser")
print("=" * 60 + "\n")

# Create scene
scene.title = "✓ VPython Test - You should see a spinning red sphere"
scene.width = 800
scene.height = 600
scene.background = color.white

print("✓ Scene created")

# Create a simple sphere
ball = sphere(pos=vector(0, 0, 0), radius=1, color=color.red)
print("✓ Sphere created")

# Create ground for reference
ground = box(pos=vector(0, -2, 0), length=10, height=0.1, width=10,
             color=color.green, opacity=0.5)
print("✓ Ground created")

print("\n🎯 If you see the 3D scene in your browser, VPython is working!")
print("   The sphere will rotate. Press Ctrl+C to stop.\n")

# Animate
angle = 0
try:
    while True:
        rate(30)  # 30 FPS
        angle += 0.05
        ball.pos = vector(2 * cos(angle), sin(angle), 0)

except KeyboardInterrupt:
    print("\n✓ Test complete! VPython is working correctly.")