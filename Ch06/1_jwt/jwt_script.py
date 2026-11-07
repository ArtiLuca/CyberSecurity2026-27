import base64
import json

# input info
full_jwt = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJuYW1lIjoibWFydGluIiwiYWRtaW4iOnRydWUsImV4cGlyYXRpb24iOjE1MTYyMzkwMjIsImZsYWciOiJTUFJJVFp7QSBncm91cCBvZiBjcm93cyBpcyBjYWxsZWQgYSBNdXJkZXJ9In0.8PCT2Y1hJxf-Ag3FVVLXl4kaYqPDBbJAr0oXjY-zmbU'
jwt_header = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
jwt_payload = 'eyJuYW1lIjoibWFydGluIiwiYWRtaW4iOnRydWUsImV4cGlyYXRpb24iOjE1MTYyMzkwMjIsImZsYWciOiJTUFJJVFp7QSBncm91cCBvZiBjcm93cyBpcyBjYWxsZWQgYSBNdXJkZXJ9In0'
jwt_signature = '8PCT2Y1hJxf-Ag3FVVLXl4kaYqPDBbJAr0oXjY-zmbU'

# payload has length of 143, so I must add padding to make length divisible by 4
# before decoding from Base64Url
while len(jwt_payload) % 4 != 0:
    jwt_payload += '='

# decode from Base64Url (found this from base64 doc)
payload_bytes = base64.urlsafe_b64decode(jwt_payload)

# decode to UTF-8
payload_string = payload_bytes.decode('utf-8')

# create JSON dictionary
payload_dictionary = json.loads(payload_string)

# print "nice-looking" JSON to shell (with indentation)
print(json.dumps(payload_dictionary, indent=4))

# after seeing 'flag' is relevant info needed
# ...only print flag from the JSON dictionary
print("\n=== FLAG ===")
print(f"Flag: {payload_dictionary['flag']}")

