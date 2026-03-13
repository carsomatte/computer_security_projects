#!/usr/bin/python3

import sys
from urllib.parse import quote, urlparse, parse_qs
from pymd5 import md5, padding


##########################

# Example URL parsing code:
#res = urlparse('https://project1.ecen4133.org/test/lengthextension/api?token=41bd1ccd26a75c282922c2b39cc3bb0a&command=Test1')
# res.query returns everything after '?' in the URL:
#assert(res.query == 'token=41bd1ccd26a75c282922c2b39cc3bb0a&command=Test1')

# Example using URL quoting
# This is URL safe: a URL with %00 will be valid and interpreted as \x00
#assert(quote('\x00\x01\x02') == '%00%01%02')

###########################


if __name__ == '__main__':
    if len(sys.argv) < 1:
        print(f"usage: {sys.argv[0]} URL_TO_EXTEND", file=sys.stderr)
        sys.exit(-1)

    # Get url from command line argument (argv)
    url = sys.argv[1]

#################################
# Your length extension code here

# parse URL to get the portion of the URL starting from: command=
start_index = url.find("command=")
if start_index != -1:
    original_message = url[start_index:].encode() # bytes
else:
    raise ValueError("URL doesn't contain 'command='")

# parse URL to grab token
parsed_url = urlparse(url)
query_string = parsed_url.query
params = parse_qs(query_string)
token = params["token"][0]

# length of original hash (key + message)
original_len = 8 + len(original_message)

# find padding needed on original hash (key + message)
original_padding = padding(original_len * 8) # returns bytes

# compute total bits hashed so far (key + message + padding)
bits_hashed = ((original_len + len(original_padding)) * 8)

# set md5 object
h = md5(state=bytes.fromhex(token), count=bits_hashed)

# length extension
ext = b"&command=UnlockSafes" #bytes
h.update(ext)
new_token = h.hexdigest()

# create the forged message (portion of URL starting from: command=)
forged_message = original_message.decode() + quote(original_padding) + ext.decode()

# create forged URL
start_index = url.find("token=")
if start_index != -1:
    partial_url = url[:start_index + len("token=")]
else:
    raise ValueError("URL doesn't contain 'token='")

full_url = partial_url + new_token + "&" + forged_message
print(full_url)