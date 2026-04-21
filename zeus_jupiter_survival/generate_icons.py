"""Generate icon images for the game using PIL."""

from PIL import Image, ImageDraw
import os

# Create assets directory if it doesn't exist
os.makedirs('assets', exist_ok=True)

def create_heart_icon(filename='assets/heart.png', size=32, color=(255, 0, 0)):
    """Create a heart icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a simple heart shape
    w, h = size, size
    x, y = w / 2, h / 2
    
    # Two circles at the top
    draw.ellipse([x - w*0.3, y - h*0.25, x - w*0.05, y + h*0.05], fill=color)
    draw.ellipse([x + w*0.05, y - h*0.25, x + w*0.3, y + h*0.05], fill=color)
    
    # Triangle at the bottom
    points = [(x - w*0.35, y + h*0.1), (x + w*0.35, y + h*0.1), (x, y + h*0.4)]
    draw.polygon(points, fill=color)
    
    img.save(filename)
    print(f"Created {filename}")

def create_lightning_icon(filename='assets/lightning.png', size=32, color=(255, 255, 0)):
    """Create a lightning bolt icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a lightning bolt shape
    points = [
        (size * 0.5, size * 0.1),
        (size * 0.35, size * 0.4),
        (size * 0.5, size * 0.4),
        (size * 0.3, size * 0.9),
        (size * 0.5, size * 0.5),
        (size * 0.65, size * 0.5),
        (size * 0.5, size * 0.1),
    ]
    draw.polygon(points, fill=color)
    
    img.save(filename)
    print(f"Created {filename}")

def create_cloud_icon(filename='assets/cloud.png', size=32, color=(200, 200, 200)):
    """Create a cloud icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw cloud bumps
    bump_size = size * 0.25
    y_pos = size * 0.4
    
    draw.ellipse([size * 0.1, y_pos, size * 0.4, y_pos + bump_size * 1.5], fill=color)
    draw.ellipse([size * 0.25, y_pos - bump_size * 0.3, size * 0.55, y_pos + bump_size * 1.2], fill=color)
    draw.ellipse([size * 0.45, y_pos, size * 0.75, y_pos + bump_size * 1.5], fill=color)
    draw.ellipse([size * 0.6, y_pos - bump_size * 0.3, size * 0.9, y_pos + bump_size * 1.2], fill=color)
    
    img.save(filename)
    print(f"Created {filename}")

def create_puzzle_icon(filename='assets/puzzle.png', size=32, color=(100, 200, 255)):
    """Create a puzzle piece icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a simple puzzle piece shape (square with notch)
    border = 2
    # Main square
    draw.rectangle([border, border, size - border, size - border], fill=color, outline=(255, 255, 255), width=1)
    
    # Add a notch/bump for puzzle aesthetic
    notch_size = size * 0.2
    draw.ellipse([size * 0.4, size - border - notch_size, size * 0.6, size - border + notch_size * 0.5], 
                 fill=color, outline=(255, 255, 255))
    
    img.save(filename)
    print(f"Created {filename}")

def create_checkmark_icon(filename='assets/checkmark.png', size=32, color=(0, 255, 0)):
    """Create a checkmark icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a checkmark
    points = [
        (size * 0.2, size * 0.5),
        (size * 0.4, size * 0.7),
        (size * 0.8, size * 0.2),
    ]
    draw.line(points, fill=color, width=3)
    
    img.save(filename)
    print(f"Created {filename}")

def create_shield_icon(filename='assets/shield.png', size=32, color=(255, 100, 100)):
    """Create a shield icon."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a shield shape
    points = [
        (size * 0.5, size * 0.15),
        (size * 0.15, size * 0.35),
        (size * 0.15, size * 0.65),
        (size * 0.5, size * 0.85),
        (size * 0.85, size * 0.65),
        (size * 0.85, size * 0.35),
    ]
    draw.polygon(points, fill=color)
    
    img.save(filename)
    print(f"Created {filename}")

if __name__ == '__main__':
    create_heart_icon()
    create_lightning_icon()
    create_cloud_icon()
    create_puzzle_icon()
    create_checkmark_icon()
    create_shield_icon()
    print("\nAll icons generated successfully!")
