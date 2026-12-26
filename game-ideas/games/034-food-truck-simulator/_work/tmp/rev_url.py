import json, sys
from urllib.parse import quote
b = {"appid": int(sys.argv[1]), "filter": 0, "languages": ["all"], "day_range": 0, "review_type": 0,
     "purchase_type": 1, "num_per_page": 1, "cursor": "*"}
print("https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/?input_json=" + quote(json.dumps(b, separators=(",", ":")), safe=""))
