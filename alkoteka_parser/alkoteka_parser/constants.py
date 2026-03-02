# constants.py

CITY_UUID = '4a70f9e0-46ae-11e7-83ff-00155d026416'

ALLOWED_DOMAINS = ["alkoteka.com"]

START_URLS = [
    'https://alkoteka.com/catalog/vino',
    'https://alkoteka.com/catalog/slaboalkogolnye-napitki-2',
    'https://alkoteka.com/catalog/krepkiy-alkogol',
]

# ============================================
# Cookies для разных типов запросов
# ============================================

# Cookies для запросов к категориям (из вашего рабочего скрипта)
CATEGORY_COOKIES = {
    '_ym_uid': '177236117998544937',
    '_ym_d': '1772361179',
    '_ym_isad': '2',
    'alkoteka_age_confirm': 'true',
    'alkoteka_geo': 'true',
    'alkoteka_cookies': 'true',
    '_ym_visorc': 'w',
    'alkoteka_locality': '%7B%22uuid%22%3A%224a70f9e0-46ae-11e7-83ff-00155d026416%22%2C%22name%22%3A%22%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D0%B4%D0%B0%D1%80%22%2C%22slug%22%3A%22krasnodar%22%2C%22longitude%22%3A%2238.975996%22%2C%22latitude%22%3A%2245.040216%22%2C%22accented%22%3Atrue%7D',
    'XSRF-TOKEN': 'eyJpdiI6IlcrRnVpb1dKdW5VdXdPVkVXb0djT2c9PSIsInZhbHVlIjoiMlVBWDZuS0hRMUxjdnppWEx1RnpwWVZUSmUwdlNOdWFNK2tHNXBSa0V6MzkzSElCNERPUHdFTlBWUkxjQnpFUzhyL2xhZndmVkM0c2FwZnVzQXgyZm9SRHIvcW90VWRNcTQ3OWU2Q2JHOVVLK21qVHBCTEV3aFliVWo0T1pMSGoiLCJtYWMiOiJhMzljZmYwMTlmZmJmOWUyZDNjZGRhMmQ3NzkwNGUzOTlmNjA4YjFlMTkyZDc5OTc0MTMwNTZhYzQ5NTk2OGNkIiwidGFnIjoiIn0%3D',
    'sid': 'eyJpdiI6IklRRXRMb2N0T2RtOUl6SE1ZSU9iZlE9PSIsInZhbHVlIjoiSFh1MnFjUTZZYnVVOXYzb0N0dVEwQVJ5WERkNUJucGxwL3ZYd1hoR1Z1bFVuSVI3UW1SUUg0U28zamxQMnNkVVNyVmxaeWsrb2hsWm9OOXplSWtmYUYrRnB4djJrcHRidHcxd2tuUmhDZXF4RG5wc2s1dlpCbU52S0lRdzdkOVQiLCJtYWMiOiIwZjZmMzQzMTVhY2VmOTljMDk2NDJmMGNlOTE4ZDYyOWViNWQ4N2M5YTY3ZjU5ODM0MGMzNjYyMDZiYmMyMTRkIiwidGFnIjoiIn0%3D',
}

# Cookies для запросов к детальной информации о товарах (из 3.py)
PRODUCT_COOKIES = {
    '_ym_uid': '177236117998544937',
    '_ym_d': '1772361179',
    '_ym_isad': '2',
    'alkoteka_age_confirm': 'true',
    'alkoteka_geo': 'true',
    'alkoteka_cookies': 'true',
    'alkoteka_locality': '%7B%22uuid%22%3A%224a70f9e0-46ae-11e7-83ff-00155d026416%22%2C%22name%22%3A%22%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D0%B4%D0%B0%D1%80%22%2C%22slug%22%3A%22krasnodar%22%2C%22longitude%22%3A%2238.975996%22%2C%22latitude%22%3A%2245.040216%22%2C%22accented%22%3Atrue%7D',
    'XSRF-TOKEN': 'eyJpdiI6IjI3M2F4STAvYlJGTHNUSS8wY1lMaEE9PSIsInZhbHVlIjoieHZBelNqQXBONjEzWU84dGhYQTBSUDlnYUdsOWNxVGlNNWdFY2x4bkI0dmwwTXJGTHFNcVlYeWg1eTV6c3dVUWd2NWpUNjVFVjgxblgzWVFlZFBLNlBCakNDNXlKWWc5ZXdYTW9ZL2lDS25zclJhUTRuV1M0T2tkRU94bWVOamgiLCJtYWMiOiI3M2M2OWIwMThiZGQ4OTQzY2FmZGNmM2Q0NDIyOTUxNzhhYzRmZWRhYmI2YmRjOWZkNGIzMjc3MjYwY2FkYjcyIiwidGFnIjoiIn0%3D',
    'sid': 'eyJpdiI6IklWNmh1WVlGNVNxNmhVRERteFNSUHc9PSIsInZhbHVlIjoiM0E1VzJRRWVwZUZFeVc0enNHeG1lWGNMUnB2Rkx1YTdEOU85SDdMRXlEUkJoYkxPRHptK2dDaVRCM2IxNGhHUXQybysySFVRcWd5dkdpc0FtZkd4bXY4QldWUzJ1OXZ5MmN0ZlpJOXhKa21PRno2Rk5TYWcrWmV3NDRNcFdTVkgiLCJtYWMiOiJmOWIzNTk1MWQ2ODM4MThlNzFmMzg2MDA5YTFkMDVjN2I3YjU5NzIxNTIzZTU1MzVkNDRmYjYyYWFkMDYwYzg2IiwidGFnIjoiIn0%3D',
}

# ============================================
# Headers для разных типов запросов
# ============================================

# Базовые headers общие для всех запросов
BASE_HEADERS = {
    'accept': '*/*',
    'accept-language': 'ru,en;q=0.9',
    'priority': 'u=1, i',
    'sec-ch-ua': '"Chromium";v="142", "YaBrowser";v="25.12", "Not_A Brand";v="99", "Yowser";v="2.5"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 YaBrowser/25.12.0.0 Safari/537.36',
}

# Headers для запросов к категориям
CATEGORY_HEADERS = {
    **BASE_HEADERS,
    'referer': 'https://alkoteka.com/catalog/krepkiy-alkogol',
}

# Headers для запросов к детальной информации о товарах (из 3.py)
PRODUCT_HEADERS = {
    **BASE_HEADERS,
    'referer': 'https://alkoteka.com/product/rom-1/spayteyl-blek-dzhindzher_32919',
}

# Для обратной совместимости (если где-то используется)
COOKIES = CATEGORY_COOKIES
HEADERS = CATEGORY_HEADERS