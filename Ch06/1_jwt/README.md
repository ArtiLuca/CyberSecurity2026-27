Write-up JWT
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `1_jwt`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{A group of crows is called a Murder}`


### 2. Vulnerability

**Name**: JWT Payload exposes sensitive information 

**Description**:  
The **JWT** (JSON Web Token) in the exercise is signed but *not encrypted*, meaning it merely encodes its fields in *Base64Url*, allowing me to read them without knowing the signing key.

**How did you identify it?**:  
Looking up **JWT** on Wikipedia, I found out that a **JWT** is made up of three dot-separated (`.`) fields `Header.Payload.Signature` encoded using *Base64Url*. 


### 3. Weakness

**Description**: 
A signed **JWT** protects integrity, not confidentiality. Its *Base64URL-encoded* `Payload` can be decoded without knowing the signing key.


### 4. Exploit

**Name**: Base64Url Decoding 

**Description**:  
I used a script `jwt_script.py` in which I consider only the `Payload` field of the **JWT**, to then decode it from *Base64Url* to a *UTF-8* string, in order to then create a simple *JSON dictionary* to view the stored contents, revealing the flag. 

**How does it work? (Cause/Effect)**:  
Since the encoding used is *Base64Url*, I have to add padding (`=`) to make sure the length is divisible by 4 before decoding into bytes, and then into *UTF-8*.

To inspect the contents of the `Payload`, I created a JSON dictionary for mapping key $\rightarrow$ value, using `payload_dictionary = json.loads(payload_string)`.  
I then inspected the contents by printing to the shell with `print(json.dumps(payload_dictionary, indent=4))`. This revealed the field `flag:` containing the flag. 


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Avoid including sensitive information such as secrets or flags in the **JWT** payload.

**How would it affect your exploit?**:  
Decoding the **JWT** would no longer directly reveal the secret information.


### 6. Comments

This exercise introduced me to using JSON in Python (I've only ever used it in C++/Qt). 

Specifically, the ability to create Python *dictionaries* from JSON data by mapping fields to their values using, for example, `payload_dictionary = json.loads(payload_string)`. 

Also, printing a specific field by accessing its *key* using `payload_dictionary['flag']` and "nice-looking" JSON output in the shell using, for example, `json.dumps(payload_dictionary, indent=4)`  
(with indentation...otherwise, chaos to read).
 
