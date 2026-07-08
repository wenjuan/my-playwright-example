#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/25 16:32
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CONFIG_DIR = BASE_DIR / "configs"
ENV_CONFIG_DIR = CONFIG_DIR / "env"
URL_CONFIG_FILE = CONFIG_DIR / "url_config.yaml"


def env_config_file(env_name: str) -> Path:
    """返回某个环境对应的 YAML 文件路径，不保证存在。"""
    return ENV_CONFIG_DIR / f"{env_name}.yaml"
