Write-up Blindly Signing
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `03_blindly_signing`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

This seems to just be a reminder of a previously done exercise *CH06 EX05*. I copy/pasted the solution I had written for that exercise below for reference:

**Flag**: `crypto{https://owasp.org/www-community/Injection_Theory}` 

I did not follow the usual Vulnerability/Weakness/Exploit/Countermeasure template for this one, as there is not too much to say...

The CryptoHack code contains two functions, `create_session` and `authorise` and also two user-input boxes for a **token** and **username**.

I looked at the code provided and tested various inputs.  
The flaw stems from how `create_session` creates the JSON body, which simply concatenates the strings as:

`body = '{' + '"admin": "' + "False" + '", "username": "' + str(username) + '"}'`

So, if I input `luca` as the username, the session is:  

`{"session":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhZG1pbiI6IkZhbHNlIiwidXNlcm5hbWUiOiJsdWNhIn0.-DAnRvCEcCpum0ZntsZQu99gAitt1v3jrPOOg0S82pw"}`

... where the *Payload* behaves as expected and, when decoded from *Base64Url*, yields: `{"admin":"False","username":"luca"}`.

However, if I pass as username a *JSON-looking* string such as `luca", "admin": "True` the JSON body created becomes: 

`{"admin": "False", "username": "luca", "admin": "True"}`

Since Python's method `loads()` evaluates the string by mapping each key-value pair, the final occurrence of a duplicate key overwrites any previous ones.  
In this case, the key `"admin": "True"` overwrites the hardcoded `"admin:" "False"` in the resulting JSON dictionary.  
In other words, the dictionary passed to `jwt.encode()` is parsed as `{"username": "luca", "admin": "True"}`.  


I can use the entire **JWT** returned in the response for the session as the **token**, which *tricks* the `authorise()` function into granting me administrative rights and logs me in, showing the success message:

```text
{"response":"Welcome admin, here is your flag: crypto{https://owasp.org/www-community/Injection_Theory}"}
```

*Note*: I searched online and found out that using `json.dumps()` can potentially solve this flaw, but I did not look much into it other than that.


