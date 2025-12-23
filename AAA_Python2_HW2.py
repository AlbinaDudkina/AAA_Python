class Color:
    def __init__(self, r, g, b):
        if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
            self.r = r
            self.g = g
            self.b = b
        else:
            raise ValueError("RGB values must be between 0 and 255!")

    def __str__(self):
        END = '\033[0m'
        START = '\033[1;38;2'
        MOD = 'm'
        return f'{START};{self.r};{self.g};{self.b}{MOD}●{END}'

    def __eq__(self, another):
        if isinstance(another, Color):
            return (self.r == another.r and self.g == another.g
                    and self.b == another.b)
        return NotImplemented

    def __hash__(self):
        return hash((self.r, self.g, self.b))

    def __add__(self, another):
        if isinstance(another, Color):
            crt_red = min(self.r + another.r, 255)
            crt_grn = min(self.g + another.g, 255)
            crt_blue = min(self.b + another.b, 255)
            return Color(crt_red, crt_grn, crt_blue)
        return NotImplemented

    def __mul__(self, c):
        if not (0 <= c <= 1):
            raise ValueError('c must be in range [0, 1].')
        c_level = -256 * (1 - c)
        f_coefficient = (259 * (c_level + 255)) / (255 * (259 - c_level))
        red_new = int(self.r * f_coefficient)
        grn_new = int(self.g * f_coefficient)
        blue_new = int(self.b * f_coefficient)
        return Color(red_new, grn_new, blue_new)

    def __rmul__(self, c):
        return self.__mul__(c)


if __name__ == '__main__':
    red = Color(255, 0, 0)
    green = Color(0, 255, 0)
    orange1 = Color(255, 165, 0)
    orange2 = Color(255, 165, 0)

    print('1. Color: ', red)
    print('2. Red == Green: ', red == green)
    print('3. Red + Green: ', red + green)
    color_list = [orange1, red, green, orange2]
    unique_colors = set(color_list)
    print('4. Unique set: ', *unique_colors)
    print('5. Red * 0.5: ', 0.5 * red)
