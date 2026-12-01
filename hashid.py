from hashids import Hashids

hashids = Hashids(salt="streamlet.live/v/?yourmom.com-!#*$##EhgsdTH", min_length=12)

iddb = 1
enid = hashids.encode(iddb)
denid = hashids.decode(enid)[0]

print(f"Encrypted: {enid}\nLink: streamlet.live/v/?{enid}&fullscreen=true\nDecrypted: {denid}")