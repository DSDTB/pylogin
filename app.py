#!/usr/bin/env python3
"""
Streamlit登录页面应用
"""

import streamlit as st
import base64
from captcha import CaptchaGenerator
from user_manager import UserManager

def main():
    """主函数"""
    st.set_page_config(
        page_title="登录页面",
        page_icon="🔐",
        layout="centered"
    )
    
    # 初始化session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'captcha_text' not in st.session_state:
        st.session_state.captcha_text = None
    if 'captcha_image' not in st.session_state:
        st.session_state.captcha_image = None
    if 'user_manager' not in st.session_state:
        st.session_state.user_manager = UserManager()
    if 'register_success' not in st.session_state:
        st.session_state.register_success = False
    if 'registered_username' not in st.session_state:
        st.session_state.registered_username = None
    
    # 登录后页面
    if st.session_state.logged_in:
        show_logged_in_page()
    else:
        show_login_page()

def show_login_page():
    """显示登录页面"""
    st.title("🔐 用户登录")
    st.markdown("---")
    
    # 初始化验证码（如果不存在）
    if st.session_state.captcha_text is None:
        captcha_generator = CaptchaGenerator()
        captcha_text, captcha_image = captcha_generator.generate()
        st.session_state.captcha_text = captcha_text
        st.session_state.captcha_image = captcha_image
    
    # 选项卡
    tab1, tab2 = st.tabs(["登录", "注册"])
    
    with tab1:
        show_login_form()
    
    with tab2:
        show_register_form()

def show_login_form():
    """显示登录表单"""
    st.subheader("登录")
    
    # 显示验证码
    st.markdown("### 验证码")
    st.image(f"data:image/png;base64,{st.session_state.captcha_image}", use_column_width=False)
    
    # 登录表单
    with st.form("login_form"):
        username = st.text_input("用户名", placeholder="请输入用户名")
        password = st.text_input("密码", type="password", placeholder="请输入密码")
        captcha_input = st.text_input("验证码", placeholder="请输入验证码", max_chars=4)
        
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("登录", use_container_width=True)
        with col2:
            refresh = st.form_submit_button("刷新验证码", use_container_width=True)
    
    # 刷新验证码
    if refresh:
        captcha_generator = CaptchaGenerator()
        captcha_text, captcha_image = captcha_generator.generate()
        st.session_state.captcha_text = captcha_text
        st.session_state.captcha_image = captcha_image
        st.rerun()
    
    # 处理登录
    if submit:
        if not username or not password or not captcha_input:
            st.error("请填写所有字段")
            return
        
        # 验证验证码
        if captcha_input.upper() != st.session_state.captcha_text:
            st.error("验证码错误")
            return
        
        # 验证用户
        user_manager = st.session_state.user_manager
        if user_manager.verify(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"登录成功！欢迎，{username}")
            st.rerun()
        else:
            st.error("用户名或密码错误")

def show_register_form():
    """显示注册表单"""
    st.subheader("注册")
    
    # 显示注册成功消息
    if st.session_state.register_success:
        st.success(f"🎉 注册成功！请使用用户名 {st.session_state.registered_username} 登录")
        if st.button("去登录", use_container_width=True):
            st.session_state.register_success = False
            st.session_state.registered_username = None
            st.rerun()
        return
    
    # 显示验证码
    st.markdown("### 验证码")
    st.image(f"data:image/png;base64,{st.session_state.captcha_image}", use_column_width=False)
    
    # 注册表单
    with st.form("register_form"):
        username = st.text_input("用户名", placeholder="请输入用户名")
        password = st.text_input("密码", type="password", placeholder="请输入密码")
        confirm_password = st.text_input("确认密码", type="password", placeholder="请再次输入密码")
        captcha_input = st.text_input("验证码", placeholder="请输入验证码", max_chars=4)
        
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("注册", use_container_width=True)
        with col2:
            refresh = st.form_submit_button("刷新验证码", use_container_width=True)
    
    # 刷新验证码
    if refresh:
        captcha_generator = CaptchaGenerator()
        captcha_text, captcha_image = captcha_generator.generate()
        st.session_state.captcha_text = captcha_text
        st.session_state.captcha_image = captcha_image
        st.rerun()
    
    # 处理注册
    if submit:
        if not username or not password or not confirm_password or not captcha_input:
            st.error("请填写所有字段")
            return
        
        # 验证密码
        if password != confirm_password:
            st.error("两次输入的密码不一致")
            return
        
        if len(password) < 6:
            st.error("密码长度至少为6位")
            return
        
        # 验证验证码
        if captcha_input.upper() != st.session_state.captcha_text:
            st.error("验证码错误")
            return
        
        # 注册用户
        user_manager = st.session_state.user_manager
        if user_manager.register(username, password):
            st.session_state.register_success = True
            st.session_state.registered_username = username
            st.rerun()
        else:
            st.error("用户名已存在")

def show_logged_in_page():
    """显示登录后页面"""
    st.title(f"👋 欢迎，{st.session_state.username}")
    st.markdown("---")
    
    st.success("您已成功登录！")
    
    # 显示用户信息
    st.subheader("用户信息")
    st.write(f"用户名：{st.session_state.username}")
    
    # 登出按钮
    if st.button("退出登录", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.rerun()

if __name__ == "__main__":
    main()
