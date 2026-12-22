from enum import unique
from os import name

import pytest
from utils.apis import APIS

import uuid

#hi hello prashanth

@pytest.fixture(scope='module')
def apis():
    return APIS()

def test_getuser_validation(apis):
    response = apis.get('users')
    print(response.json())
    assert response.status_code == 200
    assert len(response.json())>0

def test_create_user_validation(apis,load_user_data):
    #Without Json User data
    # user_data = {
    #     'name' : 'prashant',
    #     'username' : 'QA user',
    #     'email' : 'test@gmail.com',
    #
    #}

    user_data = load_user_data["new_user"]
    unique_email = f"{uuid.uuid4().hex[:8]}@gmail.com"
    print(f"Printing...2_Create_User_Validation_response is :",unique_email)
    user_data['email'] = unique_email



    response = apis.post('users',user_data)
    print(response.json())
    print (f"Printing...2_Create_User_Validation_response status code is",response.status_code)
    assert response.status_code == 201

    print(f"Printing...2_Create_User_Validation_response name  is", response.json()['name'])
    assert response.json()['name'] == 'prashant'
    id = response.json()['id']

    responseget = apis.get('users/10')
    print(responseget.json())
    assert responseget.status_code == 200
    assert responseget.json()['name'] == 'Clementina DuBuque'

def test_update_user_validation(apis):
    user_data = {
        'name' : 'prashantK',
        'username' : 'QA userK',
        'email' : 'test@gmail.comK',
    }
    response = apis.put('users/1',user_data)
    print(response.json())
    assert response.status_code == 200
    assert response.json()['name'] == 'prashantK'

def test_delete_user_validation(apis):
    response = apis.delete('users/1')
    print(response.json())
    assert response.status_code == 200
