#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/25 16:28
"""
import yaml

from configs.path_config import ENV_CONFIG_DIR, URL_CONFIG_FILE, env_config_file


def discover_envs() -> tuple[str, ...]:
    """
    扫描 configs/env/*.yaml，返回所有可用环境名（按字典序）。

    这是 "合法环境名" 的唯一真源：--env 的 choices、TEST_ENV 的校验都基于此。
    新增环境只需新增 YAML 文件，无需改任何代码。
    """
    if not ENV_CONFIG_DIR.exists():
        return ()
    return tuple(sorted(p.stem for p in ENV_CONFIG_DIR.glob("*.yaml") if p.is_file()))


def load_environment_config(env_name: str) -> dict:
    path = env_config_file(env_name)
    if not path.exists():
        raise FileNotFoundError(
            f"环境配置文件不存在: {path}（可用环境: {discover_envs()}）"
        )
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_url_config() -> dict:
    if not URL_CONFIG_FILE.exists():
        raise FileNotFoundError(f"URL 配置文件不存在: {URL_CONFIG_FILE.resolve()}")
    with open(URL_CONFIG_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}
