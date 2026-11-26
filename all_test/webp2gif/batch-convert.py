from PIL import Image
import os

def convert_webp_to_gif(input_dir, output_dir):
    # 确保输出目录存在
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 遍历输入目录下的所有文件
    for filename in os.listdir(input_dir):
        if filename.endswith('.webp'):
            # 打开图片
            img_path = os.path.join(input_dir, filename)
            im = Image.open(img_path)

            # 移除背景信息（如果有的话）
            im.info.pop('background', None)

            # 构建输出路径和文件名
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_dir, f"{base_name}.gif")

            # 保存为GIF格式
            im.save(output_path, 'GIF', save_all=True)

# 使用方法：指定输入和输出目录
input_directory = '/Users/stevenobelia/Downloads/aria2/webps'
output_directory = '/Users/stevenobelia/Downloads/aria2/webps-gif'


if __name__ == '__main__':
    convert_webp_to_gif(input_directory, output_directory)
