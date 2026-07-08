#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ning
@date: 2026/4/25 10:43
"""
import os

import pytest

from utils.config_loader import discover_envs, load_environment_config, load_url_config


def pytest_addoption(parser):
    """
    --env 的合法值由 configs/env/*.yaml 自动发现，避免硬编码导致不一致。
    """
    envs = discover_envs()
    default = "dev" if "dev" in envs else (envs[0] if envs else None)
    parser.addoption(
        "--env",
        action="store",
        default=default,
        choices=envs or None,  # 空时不约束，避免 configs/env 为空时启动失败
        help=(
            "目标环境（来自 configs/env/*.yaml）："
            f"{' | '.join(envs) if envs else '<未发现>'}；"
            "优先级低于 TEST_ENV 环境变量"
        ),
    )


@pytest.fixture(scope="session")
def env_name(pytestconfig) -> str:
    """
    解析最终环境名。优先级：TEST_ENV 环境变量 > --env 命令行 > default。

    合法环境集合来自 discover_envs()，与 configs/env/*.yaml 同源。

    Jenkins 用法
    ------------
    Freestyle:
        Build Parameters → String Parameter: TEST_ENV = stag

    Declarative Pipeline + Secret file（推荐做法，凭据不进 git/Jenkinsfile）:
        pipeline {
            parameters {
                choice(name: 'TEST_ENV', choices: ['dev','stag','prod'])
            }
            environment { TEST_ENV = "${params.TEST_ENV}" }
            stages {
                stage('Inject env config') {
                    when { not { equals expected: 'dev', actual: env.TEST_ENV } }
                    steps {
                        withCredentials([file(
                            credentialsId: "parabank-${env.TEST_ENV}-config",
                            variable: 'ENV_CFG'
                        )]) {
                            sh 'cp "$ENV_CFG" "configs/env/${TEST_ENV}.yaml"'
                        }
                    }
                }
                stage('Test') { steps { sh 'pytest tests/' } }
            }
        }

    Matrix（多环境并行）:
        matrix {
            axes { axis { name 'TEST_ENV'; values 'dev','stag','prod' } }
            stages { stage('test') { steps { sh 'pytest tests/' } } }
        }
    """
    valid = discover_envs()
    from_env_var = os.environ.get("TEST_ENV", "").strip().lower()
    if from_env_var:
        if from_env_var not in valid:
            raise ValueError(f"TEST_ENV='{from_env_var}' 无效，可选: {valid}")
        return from_env_var
    return pytestconfig.getoption("--env")


@pytest.fixture(scope="session")
def env_config(env_name) -> dict:
    return load_environment_config(env_name)

@pytest.fixture(scope="session")
def base_url(env_config) -> str:
    """
    pytest-playwright 约定 fixture，覆盖后 page.goto("/path") 可用相对路径。
    必须配合下方 browser_context_args 才能生效。
    """
    return env_config["base_url"]

@pytest.fixture(scope="session")
def urls() -> dict:
    """
    加载 configs/url_config.yaml，返回全部相对路径映射。

    用法（在测试中注入）：
        def test_xxx(page, urls):
            page.goto(urls["login"])
    """
    return load_url_config()



