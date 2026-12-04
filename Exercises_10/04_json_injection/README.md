Write-up JSON Injection
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `04_json_injection`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{breaking_out_of_json_strings}`


### 2. Vulnerability

**Name**: JSON Injection

**Description**: The application allows attackers to manipulate the JSON object being constructed by providing specially constructed usernames. This allows attackers to modify the JSON object by adding additional JSON properties or gaining admin privileges.

**How did you identify it?**: The challenge states:

```text
A token service issues a token for the username you give it. It only hands out regular-user tokens... or does it?
```

Navigating to the address `http://127.0.0.1:8104/` displays a **Token service** and says *"Enter a username and we will issue you a signed-looking token. Regular users only, of course."*.

It then asks for the user to input a username in order to get the token. Inspecting the *Network* tab, I found that the server is running on *Werkzeug/3.1.9 Python/3.11.18*.

Given the name of the exercise, as a first test, I decided to use the username `luca`. This provided a *Base64* token `eyJhZG1pbiI6IGZhbHNlLCAidXNlcm5hbWUiOiAibHVjYSJ9`. 

Decoding this directly in the shell using `echo eyJhZG1pbiI6IGZhbHNlLCAidXNlcm5hbWUiOiAibHVjYSJ9 | base64 -d` yielded `{"admin": false, "username": "luca"}`. I confirmed **JSON Injection** as the vulnerability after testing the username `luca", "admin" : true, "note" : "hello` in the exploit section


### 3. Weakness

**Description**: The application takes the user-controlled usernames and uses them directly in the apparent string concatenation logic, without performing any sanitization or escaping special characters. This allows attackers to inject usernames containing special characters such as `"` that can break the final JSON object constructed by adding additional fields, or introduce duplicate values such as the key `admin`. If the application uses Python's `json.loads()`, duplicate properties always take the last occurrence, effectively allowing injected input to *overwrite* values such as  `admin`. 


### 4. Exploit

**Name**: JSON Injection via Duplicate admin Property

**Description**: Looking back to *CH06 EX05*, we had seen how the *JSON in JSON* CryptoHack exercise used string concatenation logic when creating the body. I assumed that similar string concatenation logic was being used by the application for constructing the JSON object.

After seeing the JSON object `{"admin": false, "username": "luca"}` and seeing that the `admin` property was using a boolean value, I tried another test, using `luca", "admin" : "true` as the username. 

This produced the token `eyJhZG1pbiI6IGZhbHNlLCAidXNlcm5hbWUiOiAibHVjYSIsICJhZG1pbiIgOiAidHJ1ZSJ9` which when decoded in the shell using `echo eyJhZG1pbiI6IGZhbHNlLCAidXNlcm5hbWUiOiAibHVjYSIsICJhZG1pbiIgOiAidHJ1ZSJ9 | base64 -d` yielded `{"admin": false, "username": "luca", "admin" : "true"}`.

Now there are two `admin` JSON properties, but with different types. The first one is a boolean value, while the second one added by me is a string.  By adding the starting `"` in `"true`, the apparent string concatenation seems to automatically add a closing `"`, effectively making the second `admin` value a string. 

As another test, I tried changing the username to `luca", "admin" : true` but this resulted in an error message:

```text
Could not build your token (invalid JSON).
```

The error makes sense since the string concatenation is now adding a closing `"` character, producing an unexpected quotation mark after the boolean value, leading to the invalid JSON. To get around this, I looked back at the lecture slides, specifically the way users can insert a new JSON property. In this case, adding a string property after the boolean value can work, since the automatic final '"' character would be used to close this new string instead.

I tried this by using `luca", "admin" : true, "note" : "hello` as the username. This worked and showed the message *Admin token issued!*. 

**How does it work? (Cause/Effect)**: To confirm my theory from before, I decoded the token in the shell from *Base64* and found `{"admin": false, "username": "luca", "admin" : true, "note" : "hello"}`. Even though two `admin` JSON properties exist, one of them has a boolean value set to true. Adding the JSON string property `"note" : "hello"` after the second JSON `admin` property allows the final, automatically added quotation mark to close the string, keeping the resulting JSON valid. 

Recalling *CH06 EX05*, Python's `json.loads()` deals with duplicates by overwriting them and only taking the last occurrence into consideration. Therefore, if the JSON parser used by the application uses this same logic, the second `"admin" : true` overrides the original `"admin" : false` JSON property. This is the most likely reason for the server to have granted me an admin token, revealing the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Using Python's serialization method `json.dumps()` instead of manually constructing JSON through string concatenation. The application should build the object using fixed properties and then serialize it, so that special characters provided by attackers are properly escaped.

For example:

```py
body = json.dumps({
    "admin" : False,
    "username" : username
})
```

**How would it affect your exploit?**: The injected usernames would be treated as a single string instead of extra JSON properties. The quotation marks and other special characters would be escaped, preventing my exploit of using a second `admin` from granting me the admin token.

### 6. Comments

-/-
