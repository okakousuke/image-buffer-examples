"""Small, explicit examples for interleaved RGB24 and 10-in-16 grayscale."""


def rows(data, width, height, stride, order="RGB"):
    """Read a top-down byte buffer. Padding after the final row is optional."""
    if width <= 0 or height <= 0 or stride < width * 3:
        raise ValueError("invalid dimensions or stride")
    if len(data) < (height - 1) * stride + width * 3:
        raise ValueError("short buffer")
    if order not in ("RGB", "BGR"):
        raise ValueError("unknown channel order")
    image = []
    for y in range(height):
        line = []
        for x in range(width):
            offset = y * stride + x * 3
            pixel = data[offset:offset + 3]
            line.append(tuple(pixel if order == "RGB" else pixel[::-1]))
        image.append(line)
    return image


def crop(image, left, top, right, bottom):
    """Right and bottom are exclusive."""
    if not (0 <= top < bottom <= len(image) and
            all(0 <= left < right <= len(line) for line in image[top:bottom])):
        raise ValueError("invalid crop")
    return [line[left:right] for line in image[top:bottom]]


def unpack10(word, alignment):
    if not 0 <= word <= 65535:
        raise ValueError("not a 16-bit word")
    if alignment == "high":
        return word >> 6
    if alignment == "low":
        return word & 1023
    raise ValueError("unknown alignment")
