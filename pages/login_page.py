#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/24 16:43
"""


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.get_by_role("button", name="Log In")
        self.register_link = page.get_by_role("link", name="Register")

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def goto_register(self) -> None:
        self.register_link.click()
