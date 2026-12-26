import sys, json
from urllib.parse import quote
appid, typ, per = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
b = {"appid": appid, "filter": 0, "languages": ["english"], "day_range": 0, "review_type": typ, "purchase_type": 1, "num_per_page": per, "cursor": "*"}
print("https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/?input_json=" + quote(json.dumps(b, separators=(",", ":")), safe=""))
