from PIL import Image

def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print("Image Encrypted Successfully!")


def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print("Image Decrypted Successfully!")


print("1. Encrypt")
print("2. Decrypt")

choice = input("Choose option: ")

key = int(input("Enter Secret Key (0–255): "))


if choice == "1":
    encrypt_image(
        "input.jpg",
        "encrypted.png",
        key
    )

elif choice == "2":
    decrypt_image(
        "encrypted.png",
        "decrypted.png",
        key
    )

else:
    print("Invalid Choice")