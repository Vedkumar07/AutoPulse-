import requests

BASE = 'https://vpic.nhtsa.dot.gov/api/vehicles'


def get_all_makes(limit=20):
    url = f"{BASE}/getallmakes?format=json"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json().get('Results', [])
    return data[:limit]


def get_models_for_make_id(make_id):
    url = f"{BASE}/GetModelsForMakeId/{make_id}?format=json"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json().get('Results', [])
    return data


if __name__ == '__main__':
    makes = get_all_makes(5)
    for m in makes:
        print(m)
    models = get_models_for_make_id(makes[0]['Make_ID'])
    print('Sample models:', models[:5])
