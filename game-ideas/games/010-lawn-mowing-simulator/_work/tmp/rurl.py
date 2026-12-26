import sys, json
from urllib.parse import quote
app,typ,per,filt=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
b={"appid":app,"filter":filt,"languages":["all"],"day_range":0,"review_type":typ,"purchase_type":1,"num_per_page":per,"cursor":"*"}
print("https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/?input_json="+quote(json.dumps(b,separators=(",",":")),safe=""))
