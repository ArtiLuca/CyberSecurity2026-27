Write-up Encrypt Me
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `05_encrypt_me`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{breakpoints_see_everything}`



### 2. Vulnerability

**Name**: Exposed Plaintext on Client-Side

**Description**: Before performing the *AES-GCM* encryption process, the server sends the plaintext to the browser before it is encrypted.

**How did you identify it?**: Navigating to `http://127.0.0.1:8096/` shows a *Secure Vault* with the text 

```text
The flag never touches the screen in plaintext. Only AES-GCM ciphertext is displayed.
```

Under it there is a button *Fetch secret*, which when clicked updates the webpage by showing an encrypted text: 

```text
GBnNGWSfSb+IoZmfmCfGCAulEPxQc9gjWK7NLoQ44OJuBSCmwaVS0edb3bFRlzMpX90+aHjauEzZhcJpya8=
```

I then used *Developer Tools -> Network*, while preserving all request logs, to check what was being sent on the client-side.



### 3. Weakness

**Description**: The *AES-GCM* encrypted text shown on the webpage only acts as a "distraction" of sorts from the underlying vulnerability. The encryption process exposes the sensitive information by passing it through the browser, where it can be inspected by users, since the browser runs completely on the client-side.



### 4. Exploit

**Name**: Network Request Inspection 

**Description**: Using *Developer Tools -> Network* I made sure to keep logs of each request. After clicking *Fetch secret* button and seeing the encrypted message on the webpage, I noticed a *POST* request `secret` with a status of *200 OK*. Inspecting its *Response body* revealed the flag in its JSON response:

```json
{"flag":"SPRITZ{breakpoints_see_everything}","ts":1794603181}
```

**How does it work? (Cause/Effect)**: Clicking *Fetch secret* sends a *POST* request to `/api/secret`, whose JSON response contains the flag in plaintext. The browser then uses JavaScript (`crypto.subtle.encrypt()`) to encrypt the received flag using AES-GCM before displaying the encrypted result on the webpage.

By inspecting the original HTTP response in *Developer Tools -> Network*, I was able to recover the flag directly in the *Response body*, without having to actually decrypt anything.



### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Perform the encryption process entirely on the server side, ensuring that the plaintext is never sent to unauthorized clients


**How would it affect your exploit?**: The HTTP response would no longer expose the plaintext flag, so inspecting the Network logs would not reveal it.



### 6. Comments

***Note 1***: I don't know if I had (by mistake) set up any specific **breakpoints** in earlier exercises, but it seemed strange that I only had to inspect the *Response body* of a logged *Network* request to find the flag.

***Note 2***: I also tested an alternative method for obtaining the flag by using the shell directly with the command `curl`. 

By using *Developer Tools -> Inspector -> 'Fetch secret' Button -> 'click' Event -> Jump to Source*, I found the following `addEventListener` for the `click` event:

```js
fetch("/api/secret", {
            method: "POST",
            headers: {
                "X-Key": "DAJE"
            }
```

I then opened a new shell terminal and used the `curl` command to craft the *HTTP POST request* with the required header found above. 

Executing the command `curl -X POST http://127.0.0.1:8096/api/secret -H "X-Key: DAJE"` revealed the flag from the shell.

