from PIL import Image, ImageDraw, ImageFont
import barcode
from barcode.writer import ImageWriter

def generate_barcode(product_number, entry_time, quantity):
    barcode_data = f"{product_number}"
    barcode_file = f"static/img/{product_number}.png"
    
    try:
        # 生成条形码
        ean = barcode.get('code128', barcode_data, writer=ImageWriter())
        barcode_path = ean.save(barcode_file)
        
        # 打开生成的条形码图像
        barcode_image = Image.open(barcode_path)
        
        # 使用 Raspbian 上的中文字体路径
        font_path = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"  # 或者使用 Noto 字体
        text_font = ImageFont.truetype(font_path, 14)  # 指定字体和字体大小
        
        # 创建新的图像，大小比条形码多60像素用于添加文字
        total_height = barcode_image.height + 60
        new_image = Image.new("RGB", (barcode_image.width, total_height), "white")
        new_image.paste(barcode_image, (0, 0))
        
        # 添加文本信息
        draw = ImageDraw.Draw(new_image)
        draw.text((10, barcode_image.height), f"产品编号: {product_number}", font=text_font, fill=(0, 0, 0))
        draw.text((10, barcode_image.height + 20), f"入库日期: {entry_time}", font=text_font, fill=(0, 0, 0))
        draw.text((10, barcode_image.height + 40), f"入库数量: {quantity}", font=text_font, fill=(0, 0, 0))
        
        # 保存最终的带文字的图像
        final_image_path = f"static/img/{product_number}_final.png"
        new_image.save(final_image_path)
        
        return final_image_path
    except Exception as e:
        raise e
