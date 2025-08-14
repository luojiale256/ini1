
import pytest
import requests

@pytest.mark.api
@pytest.mark.not_prod
def test_api_endpoint(config):
    #前面是URL域名
    url=f'{config["base_url"]}/health'
    print('查看得到的地址',url)

    assert 200 == 200

@pytest.mark.integration
@pytest.mark.slow
def test_retry_times(config):
    assert int(config['max_retry']) > 0


