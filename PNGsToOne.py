from PIL import Image

def combine_images(file_list, output_path, horizontal=True):
    images = [Image.open(file) for file in file_list]

    if horizontal:
        total_width = sum(image.width for image in images)
        max_height = max(image.height for image in images)
        combined_image = Image.new('RGB', (total_width, max_height))
    else:
        total_height = sum(image.height for image in images)
        max_width = max(image.width for image in images)
        combined_image = Image.new('RGB', (max_width, total_height))

    x_offset, y_offset = 0, 0
    for image in images:
        if horizontal:
            combined_image.paste(image, (x_offset, 0))
            x_offset += image.width
        else:
            combined_image.paste(image, (0, y_offset))
            y_offset += image.height

    combined_image.save(output_path)

# Example usage
combine_images([
    "/Users/fan/Desktop/Evisa/page_1.png",
    "/Users/fan/Desktop/Evisa/page_2.png",
    "/Users/fan/Desktop/Evisa/page_3.png"  # Replace this with the actual path of your third image
], "/Users/fan/Desktop/Evisa/combined.png", horizontal=False)
