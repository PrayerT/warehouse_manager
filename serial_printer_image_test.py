import serial
import argparse
from utils.png2print import create_print_command  # 引入你之前封装的函数
import time

def print_image_to_printer(serial_port, image_path, x=0, y=0, baud_rate=9600):
    try:
        # 打开串口连接
        with serial.Serial(serial_port, baud_rate, timeout=1) as ser:
            print(f"已连接到串口: {serial_port}")

            # 等待打印机准备就绪
            time.sleep(2)

            # 调用 create_print_command 函数生成打印机指令
            hex_command = create_print_command(image_path, x, y)
            # print(f"生成的指令: {hex_command}")

            # 发送指令到打印机
            ser.write(bytes.fromhex(hex_command))
            print("图片打印命令已发送！")

    except serial.SerialException as e:
        print(f"串口错误: {e}")
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    # 使用 argparse 解析命令行参数
    parser = argparse.ArgumentParser(description="通过串口发送图片到打印机")
    parser.add_argument("serial_port", help="串口号, 如 COM3 或 /dev/ttyUSB0")
    parser.add_argument("image_path", help="要打印的图片路径")
    parser.add_argument("--x", type=int, default=0, help="图片左上角的X坐标 (默认: 0)")
    parser.add_argument("--y", type=int, default=0, help="图片左上角的Y坐标 (默认: 0)")
    parser.add_argument("--baud_rate", type=int, default=115200, help="串口波特率 (默认: 9600)")

    # 解析参数
    args = parser.parse_args()

    # 调用打印图片的函数
    print_image_to_printer(args.serial_port, args.image_path, args.x, args.y, args.baud_rate)
