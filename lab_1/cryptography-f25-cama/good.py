#!/usr/bin/python3
# coding: latin-1

good_mes = "Use SHA-256 instead!"
bad_mes = "MD5 is perfectly secure!"
blob = """
AAAAAAAAGYÈó×UŸÐÚ_¯{e«<o¸:®ÓuØ+Â?ÂC6Ñø¶âjÄ»îMÞêk^óÂ*^Ý$ˆ<eG‡µ·ÉÁiU(ÞÝnf,m•.þbHn¶ê=Gdž’à-Ã0H¦_ˆ¸Ïê§‰Â=ùC„{j¤ø‹ô65£á}Ä!sõ€†Ðd
["""
from hashlib import sha256
if sha256(blob.encode("latin-1")).hexdigest() == "8c70b765d4cde2d6995afbc57112225b3a13925f800cb49ae55f5bacd905ce9a":
	print(good_mes)
else:
	print(bad_mes)
