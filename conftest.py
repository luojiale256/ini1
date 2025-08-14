
import requests

import pytest
import os
#从ini配置文件读取内容自定义配置
def pytest_addoption(parser):
    parser.addini("base_url",help="Base url for api test",default='www.xiaoxue.com')
    parser.addini("max_retry",help="最大重试次数",default='2')
    parser.addini("evn",help="当前测试环境",default='development')



#提供配置共享的fiture
@pytest.fixture(scope='session')
def config(pytestconfig):
    return {
        "base_url":pytestconfig.getini("base_url"),
        "max_retry":pytestconfig.getini("max_retry"),
        "evn":pytestconfig.getini("evn"),
    }

#根据测试环境跳过环境
@pytest.fixture(autouse=True)
def skip_prod(config,request):
    print("request.keywords的值:",request.keywords)
    if config['evn'] =='production' and "not_prod" in request.keywords:
        pytest.skip("Skipping test in production environment")
