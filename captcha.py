#!/usr/bin/env python3
"""
验证码生成模块
"""

import random
import string
from PIL import Image, ImageDraw, ImageFont
import io
import base64

class CaptchaGenerator:
    """验证码生成器"""
    
    def __init__(self, width=160, height=60, length=4):
        """初始化验证码生成器
        
        Args:
            width: 验证码图片宽度
            height: 验证码图片高度
            length: 验证码字符长度
        """
        self.width = width
        self.height = height
        self.length = length
        self.font_size = 36
    
    def generate_text(self):
        """生成随机验证码文本"""
        chars = string.ascii_uppercase + string.digits
        return ''.join(random.choice(chars) for _ in range(self.length))
    
    def create_image(self, text):
        """创建验证码图片
        
        Args:
            text: 验证码文本
            
        Returns:
            PIL Image对象
        """
        # 创建白色背景图片
        image = Image.new('RGB', (self.width, self.height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 尝试使用系统字体，如果失败则使用默认字体
        try:
            font = ImageFont.truetype("arial.ttf", self.font_size)
        except:
            font = ImageFont.load_default()
        
        # 添加干扰线
        for _ in range(5):
            x1 = random.randint(0, self.width)
            y1 = random.randint(0, self.height)
            x2 = random.randint(0, self.width)
            y2 = random.randint(0, self.height)
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            draw.line([(x1, y1), (x2, y2)], fill=color, width=1)
        
        # 添加干扰点
        for _ in range(50):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            draw.point((x, y), fill=color)
        
        # 绘制验证码字符
        char_width = self.width // (self.length + 1)
        for i, char in enumerate(text):
            x = char_width * (i + 1) - 10
            y = random.randint(5, 15)
            color = (random.randint(0, 150), random.randint(0, 150), random.randint(0, 150))
            draw.text((x, y), char, font=font, fill=color)
        
        return image
    
    def generate(self):
        """生成验证码
        
        Returns:
            tuple: (验证码文本, base64编码的图片)
        """
        text = self.generate_text()
        image = self.create_image(text)
        
        # 将图片转换为base64编码
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return text, img_str
