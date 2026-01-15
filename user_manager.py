#!/usr/bin/env python3
"""
用户管理模块
"""

import hashlib
import json
import os
import datetime

class UserManager:
    """用户管理器"""
    
    def __init__(self, users_file='users.json'):
        """初始化用户管理器
        
        Args:
            users_file: 用户数据文件路径
        """
        self.users_file = users_file
        self.users = self.load_users()
    
    def load_users(self):
        """加载用户数据
        
        Returns:
            dict: 用户数据字典
        """
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_users(self):
        """保存用户数据"""
        with open(self.users_file, 'w', encoding='utf-8') as f:
            json.dump(self.users, f, ensure_ascii=False, indent=2)
    
    def hash_password(self, password):
        """加密密码
        
        Args:
            password: 原始密码
            
        Returns:
            str: 加密后的密码
        """
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register(self, username, password):
        """注册用户
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            bool: 注册是否成功
        """
        if username in self.users:
            return False
        
        self.users[username] = {
            'password': self.hash_password(password),
            'created_at': str(datetime.datetime.now())
        }
        self.save_users()
        return True
    
    def verify(self, username, password):
        """验证用户
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            bool: 验证是否成功
        """
        if username not in self.users:
            return False
        
        hashed_password = self.hash_password(password)
        return self.users[username]['password'] == hashed_password
    
    def user_exists(self, username):
        """检查用户是否存在
        
        Args:
            username: 用户名
            
        Returns:
            bool: 用户是否存在
        """
        return username in self.users
