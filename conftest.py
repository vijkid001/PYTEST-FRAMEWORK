#REVISIT KT https://www.youtube.com/watch?v=uuHYFPQ8FJQ&list=PLHT5rv7PEE4N3ol8lBoxHBmzWvVW2UwmC&index=14
import json
import os

import pytest
from datetime import datetime

@pytest.hookimpl(tryfirst=True) #To Run this first, hook method  is like before method after ethod
def pytest_configure(config):
    #pytest.importorskip("pytest")
    #Add timestamp to report file name
    report_dir = "reports"
    now  = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"{report_dir}/reports_{now}.html"

@pytest.fixture(scope='session', autouse=True)
def setup_teardown():
    print ('\nSetting up resources...')
    yield
    print('\n Tearing down resources...')

#TO read the data frm test_data.json
@pytest.fixture(autouse=True)
def load_user_data():
    json_file_path = os.path.join(os.path.dirname(__file__), 'data/test_data.json')
    with open(json_file_path) as json_file:
        data=json.load(json_file)
    return data


