from PIL import Image

# 将PNG图像转换为位图数据
def convert_png_to_bitmap(png_path):
    # 打开PNG图片并转换为黑白模式
    image = Image.open(png_path).convert('1')
    width, height = image.size

    # 宽度需要被8整除，不整除的部分补齐
    byte_width = (width + 7) // 8

    # 生成位图数据
    bitmap_data = []
    for y in range(height):
        row_data = []
        for x in range(byte_width * 8):  # 以8位一组处理
            if x < width:  # 在图像范围内
                pixel = image.getpixel((x, y))
                row_data.append('1' if pixel == 0 else '0')  # 黑色为1，白色为0
            else:
                row_data.append('0')  # 不足的部分补0
        # 每8位转成一个字节
        row_bytes = [int(''.join(row_data[i:i + 8]), 2) for i in range(0, len(row_data), 8)]
        bitmap_data.extend(row_bytes)

    return width, height, byte_width, bitmap_data

# 生成打印机指令的16进制字符串
def create_print_command(png_path, x, y):
    # 转换PNG图片为位图数据
    width, height, byte_width, bitmap_data = convert_png_to_bitmap(png_path)
    
    # 高低字节转换
    x_low, x_high = x & 0xFF, (x >> 8) & 0xFF
    y_low, y_high = y & 0xFF, (y >> 8) & 0xFF
    width_low, width_high = byte_width & 0xFF, (byte_width >> 8) & 0xFF
    height_low, height_high = height & 0xFF, (height >> 8) & 0xFF
    
    # 拼接命令头部 (假设使用指令a)
    command = [0x1A, 0x21, 0x00, x_low, x_high, y_low, y_high, width_low, width_high, height_low, height_high]
    print("command: ", command)
    
    # 拼接位图数据
    command.extend(bitmap_data)
    
    # 将数据转换为十六进制字符串
    hex_command = ''.join(format(byte, '02X') for byte in command)  # 注意这里将列表转为十六进制字符串
    
    return hex_command  # 返回的是字符串

# 使用示例
# png_path = 'static/img/Q321-123_final.png'
# x = 0  # 打印的起始x坐标
# y = 0  # 打印的起始y坐标

# 调用函数，输出打印的16进制指令
# hex_command = create_print_command(png_path, x, y)
# print(hex_command)
