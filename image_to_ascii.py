from PIL import Image
import numpy as np


# Loading image
img = Image.open("")

# Printing image size (height and width)
# print("Image size: ", img.height, " x ", img.width)

# Resize if image is squashed
# resized_img = img.resize(({width}, {height}))
# resized_img.save('')

# Loading pixel's image data into a 2d array
pixel_array = np.array(img)

# Iterating through pixel array data
"""
for x in range(pixel_array.shape[0]):
    for y in range(pixel_array.shape[1]):
        r, g, b = pixel_array[x][y]
        print(f"({r}, {g}, {b})")
"""

# Conversion of RGB tuples to single brightness number
"""
for x in range(pixel_array.shape[0]):
    for y in range(pixel_array.shape[1]):
        r, g, b = pixel_array[x][y]
        brightness = int((r + g + b) / 3)
        print(brightness)
"""


# Every character corresponds to a brightness increment of three
ascii_characters = '`^",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$'

ascii_char = list(ascii_characters)

ascii_matrix = []

for x in range(pixel_array.shape[0]):
    for y in range(pixel_array.shape[1]):
        # Conversion of RGB tuples to single brightness number
        r, g, b = pixel_array[x][y]
        brightness = int((r + g + b) / 3)
        
        # Converts brightness to a value between 0 and 1, then scales it to match the character list range
        char_index = int((brightness / 255) * len(ascii_char) - 1)
        
        # Takes character of index and appends to ASCII matrix
        ascii_matrix.append(ascii_char[char_index])
        

# Iterates through each row and prints the ASCII characters as a joined string to display the ASCII art
for x in range(pixel_array.shape[0]):
    row = ascii_matrix[x * pixel_array.shape[1] : (x + 1) * pixel_array.shape[1]]
    print("".join(row))
