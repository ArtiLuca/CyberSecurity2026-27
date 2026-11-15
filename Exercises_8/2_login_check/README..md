# Write-up Login Check

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `02_login_check`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{never_trust_the_client}`



### 2. Vulnerability

**Name**: Client-Side Authentication with an Exposed Hardcoded Password

**Description**: The application checks the password directly in the browser, using a hardcoded *Base64-encoded* value that anyone can inspect and decode.

**How did you identify it?**: Inspecting the page's source code using *CTRL+U*, I found two JavaScript functions, `checkPassword()` and `showFlag()`, as well as two hardcoded variables, `SECRET` and `LOCKED`.

Looking at `checkPassword()`, I noticed that the user's input is encoded into *Base64* using `btoa()` and compared with `SECRET`.



### 3. Weakness

**Description**: Since the password validation happens on the *client-side*, the user can inspect both the verification process and the encoded password. *Base64* is **not encryption**, so the original password can easily be recovered.



### 4. Exploit

**Name**: Decoding the Hardcoded Password

**Description**: In the source code, I found the hardcoded variable `var SECRET = "bGV0bWVpbl80Mg=="`. The password is checked using:

```js
if (btoa(input) === SECRET) {
    showFlag(input);
}
```

I decoded `SECRET` in the shell using `echo 'bGV0bWVpbl80Mg==' | base64 -d`, which revealed the password `letmein_42`. Using this as the password for the login revealed the flag.

**How does it work? (Cause/Effect)**: The application compares the *Base64-encoded* user input with `SECRET`. By decoding `SECRET`, I recovered the expected password, making the comparison true and triggering `showFlag()`.



### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Perform password verification on the server-side, keeping the password and protected flag inaccessible to unauthenticated clients.

**How would it affect your exploit?**: Inspecting the webpage's source code would no longer reveal the expected password, preventing me from recovering it through Base64 decoding.



### 6. Comments

I initially looked at the XOR encryption performed by `showFlag()`, but then realized I didn't need to reverse it myself.

After looking up `btoa()` and `atob()` (*Base64* **encoding** and **decoding**), I realized that simply decoding `SECRET` would give me the password. The existing `showFlag()` function would handle the XOR operation and display the flag.