from os import listdir
from pathlib import Path
from PIL import Image

from timeit import timeit

PATH_APP = Path('C:/dev/watermarking')
PATH_GALLERY = Path('D:/LRO/')
PATH_STATIC = PATH_APP / 'static'
WATERMARK_ASSET = 'watermark_base.jpg'
watermark_file = PATH_STATIC / WATERMARK_ASSET


@timeit
def watermarker(name: str, path_in: Path, path_out: Path, letterbox=192):
    source_file = path_in / name
    output_file = path_out / f'watermarked_{name}'
    image_layer = Image.open(source_file)
    watermark_layer = Image.open(watermark_file)
    source_width, source_height = image_layer.size
    base_width = source_width + (letterbox * 2)
    base_height = source_height + (letterbox * 2)
    base_layer = Image.new(
        mode='RGB', 
        size=(base_width, base_height)
    )
    base_layer.paste(image_layer, (letterbox, letterbox))
    watermark_width = base_width - (letterbox + watermark_layer.width)
    watermark_height = base_height - letterbox
    base_layer.paste(watermark_layer, (watermark_width, watermark_height))
    base_layer.save(output_file)


if __name__ == '__main__':
    for directory in listdir(PATH_GALLERY):
        path_output = PATH_GALLERY / directory / 'output'
        try:
            path_output.mkdir()
        except FileExistsError:
            pass
        path_input = PATH_GALLERY / directory
        for source_file in listdir(path_input):
            if source_file != 'output':
                print(source_file)
                watermarker(source_file, path_input, path_output)
