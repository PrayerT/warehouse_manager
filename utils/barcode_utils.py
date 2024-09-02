import barcode
from barcode.writer import ImageWriter
from PIL import Image, ImageDraw, ImageFont

def generate_barcode(product_number, entry_time, quantity):
    barcode_data = f"{product_number}"
    barcode_file = f"{product_number}.png"
    
    # 生成条形码
    ean = barcode.get('code128', barcode_data, writer=ImageWriter())
    barcode_path = ean.save(barcode_file)
    
    # 打开生成的条形码图像
    barcode_image = Image.open(barcode_path)
    
    # 创建一个比条形码更高的图像，以便在下方添加文本
    total_height = barcode_image.height + 60  # 为文本预留60像素的高度
    new_image = Image.new("RGB", (barcode_image.width, total_height), "white")
    
    # 将条形码粘贴到新图像的顶部
    new_image.paste(barcode_image, (0, 0))
    
    # 准备文本
    # 使用支持中文的字体路径，你需要在系统中找到一个支持中文的字体
    font_path = "C:/Windows/Fonts/simsun.ttc"  # Windows系统中的宋体
    text_font = ImageFont.truetype(font_path, 14)  # 指定字体和大小
    draw = ImageDraw.Draw(new_image)
    
    # 在条形码下方添加文本
    text_color = (0, 0, 0)  # 黑色文字
    line_spacing = 20  # 每行文字的间距
    
    # 第一行：产品编号
    draw.text((10, barcode_image.height), f"产品编号: {product_number}", font=text_font, fill=text_color)
    # 第二行：入库日期
    draw.text((10, barcode_image.height + line_spacing), f"入库日期: {entry_time}", font=text_font, fill=text_color)
    # 第三行：入库数量
    draw.text((10, barcode_image.height + 2 * line_spacing), f"入库数量: {quantity}", font=text_font, fill=text_color)
    
    # 保存最终的带有文字的图像
    final_image_path = f"{product_number}_final.png"
    new_image.save(final_image_path)
    
    print(f"生成带有信息的条形码: {final_image_path}")
