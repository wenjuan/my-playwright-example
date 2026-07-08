#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pytest

from pages.login_page import LoginPage


@pytest.fixture
def login_page(page, urls):
    """
    导航到登录页并返回 LoginPage 实例。

    职责划分：
      - urls fixture      → 提供路径（唯一真源 url_config.yaml）
      - login_page fixture → 完成导航，构造 page object
      - LoginPage         → 只操作页面元素，不关心 URL 来源
      - 测试函数           → 直接使用 login_page 做功能断言
    """
    page.goto(urls["login"])
    return LoginPage(page)
