import requests as rq
import numpy as np
response = rq.get('https://api.githup.com')
print(response.status_code)