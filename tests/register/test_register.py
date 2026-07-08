#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/25 17:27
"""


class TestRegister:
    def test_register_url(self, urls):
        register_path = urls["register"]
        print(f"\n[register] relative path = {register_path}")
        assert register_path == "/parabank/register.htm"
