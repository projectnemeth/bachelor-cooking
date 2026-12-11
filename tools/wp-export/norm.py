import re
def norm(c):
    c=re.sub(r'https?://(?:www\.)?(?:bachelorcooking\.mystagingwebsite\.com|192\.241\.185\.206|bachelorcooking\.us)','https://bachelorcooking.us',c)
    c=re.sub(r'https?://food\.projectnemeth\.com/\d{4}/\d\d/\d\d/([^/"]+)/?','https://bachelorcooking.us/\\1/',c)
    return c
