# -*- coding: utf-8 -*-
"""
MySQL 密码测试工具 - 极简版
只测试连接是否成功，不进行其他操作
"""
import pymysql


def test_mysql_password(host='localhost', user='root', password='', port=3306):
    """
    测试MySQL密码是否正确

    参数:
        host: 主机地址
        user: 用户名
        password: 密码
        port: 端口号

    返回:
        bool: 连接成功返回True，失败返回False
    """
    try:
        # 尝试连接
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            connect_timeout=5  # 5秒超时
        )

        # 连接成功，立即关闭
        connection.close()
        print(f"✓ 密码正确! 成功连接到 {user}@{host}:{port}")
        return True

    except pymysql.Error as e:
        print(f"✗ 密码错误或连接失败: {e}")
        return False


# 使用示例
if __name__ == "__main__":
    # 安装依赖: pip install pymysql

    # 测试本地MySQL（无密码）
    test_mysql_password(host='localhost', user='root', password='111111')

    # 测试带密码的连接
    # test_mysql_password(host='localhost', user='root', password='your_password')

    # 测试远程MySQL
    # test_mysql_password(host='192.168.1.100', user='test', password='password', port=3306)