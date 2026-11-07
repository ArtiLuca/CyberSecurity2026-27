import base64
import urllib.parse

with open("description.txt", "r", encoding="utf-8") as f:
    message = f.read()

print(f"\nDescription:\n {message}\n") 

# Decode from Base64
message = message.split("ciphertext: ")[-1].strip()
message_bytes = base64.b64decode(message)
message_text = message_bytes.decode("utf-8")

print(f"\nDecoded: {message_text}")

# Apply ROT-13 to all alphabetic characters
shifted_message = []
for c in message_text:

    # if uppercase letter
    if 'A' <= c <= 'Z':
        normalized = ord(c) - 65          # normalize
        shifted = (normalized + 13) % 26  # apply cipher
        char = chr(shifted + 65)          # convert to ASCII
        shifted_message.append(char)      # append to result

    # if lowercase, analogous logic
    elif 'a' <= c <= 'z':
        normalized = ord(c) - 97
        shifted = (normalized + 13) % 26
        char = chr(shifted + 97)
        shifted_message.append(char)

    # if symbol or number, keep intact
    else:
        shifted_message.append(c)

# Join the transformed characters into a string
shifted_text = "".join(shifted_message)

# Decode from URL Encoding
flag = urllib.parse.unquote(shifted_text)

print(f"\nFinal Flag: {flag}")
