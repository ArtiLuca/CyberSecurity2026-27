Write-up Session Cookie
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `03_session_cookie`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ:{cookies_are_untrusted_user_inputs}`


### 2. Vulnerability

**Name**: Granting Admin Privileges by Editing a Cookie

**Description**:  
Administrative privileges can be given to the user by manipulating information stored in a browser cookie. 

**How did you identify it?**:  
The address shows a welcome message for the user Alice and states that only **admins** are allowed.  
I decided to inspect *Developer Tools -> Application -> Cookies* where I found a cookie named `user_token` with a *Base64*-encoded value:

`eyJ1c2VyIjogIkFsaWNlIiwgImFkbWluIjogZmFsc2V9`.

Decoding this in the shell with `echo eyJ1c2VyIjogIkFsaWNlIiwgImFkbWluIjogZmFsc2V9 | base64 -d` displays the message:

```text
{"user": "Alice", "admin": false}
```


### 3. Weakness

**Description**:  
The server accepts the information stored in the **user token** without verifying the integrity of the client-supplied authorization data, blindly trusting the value stored in the field `admin`.


### 4. Exploit

**Name**: Cookie Modification

**Description**:  
Since users can edit cookies, I can trick the system into granting Alice administrative privileges by simply changing her **admin** field to `true` in the provided **user token**.

I changed it to `{"user": "Alice", "admin": true}`, then encoded it back into *Base64* using the shell with the command:  
`echo -n '{"user": "Alice", "admin": true}' | base64`, yielding the newly *Base64*-encoded value `eyJ1c2VyIjogIkFsaWNlIiwgImFkbWluIjogdHJ1ZX0=`.

I then went back to the **user token** cookie found and edited the value with this new one and reloaded the page, successfully gaining administrative access.

**How does it work? (Cause/Effect)**:  
The application receives the modified cookie containing the modified admin privileges.

The server accepts the modified privileges, successfully logging in as if having admin privileges and displaying the successful login by showing the text:

```text
Welcome to the admin panel.
Here is SPRITZ:{cookies_are_untrusted_user_inputs}
```



### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Instead of blindly trusting the information stored in the cookie, the server could determine the user's privileges through other information stored on its end and then compare.

**How would it affect your exploit?**:  
Changing the browser cookie would not be enough to *trick* the server into granting admin privileges, as it would compare the trusted information on its end with the modified cookie, find a mismatch, and not allow login.


### 6. Comments

The setup used in this exercise (and all others in this set) uses this same routine:  
1. Import into Docker: `docker load -i cpp2026_session_cookie.tar`
2. Start container `docker run --rm -p 8093:80 cpp2026_session_cookie:1.0`
3. Navigate to `<http://127.0.0.1:8093/>`
4. When done, cleanup using `docker rm -f cpp2026_session_cookie && docker rmi cpp2026_session_cookie:1.0` (although maybe redundant, since `--rm` does this already in point 3?)

This reminded me of the **JWT exploit** we had seen in the CH06, where we "tricked" the JSON authorisation mechanism into granting administrative privileges. 

**Note for me**: I noticed while running in the same instance of Chrome in a new tab, the cookie from the earlier challenge was still showing, which initially threw me off.  
Opening a guest tab resolved this issue, but I can probably *flush* cookies or something. Will have to check later on...
