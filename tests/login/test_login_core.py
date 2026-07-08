#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/28
"""
from playwright.sync_api import expect
from pages.login_page import LoginPage


class TestLoginCore:

    # TC-Login-001: valid user login
    def test_login_with_valid_credentials(self, login_page):
        pass
        
