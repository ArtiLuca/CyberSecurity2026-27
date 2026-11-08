Write-up Cookie Jar
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `02_cookie_jar`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ:{A_group_of_rats_is_called_a_mischief}`


### 2. Vulnerability

-/-


### 3. Weakness

-/-


### 4. Exploit

**Name**: HTTP Cookie and Response Header Inspection with Base64 Decoding

**Description**:  
The address `http://127.0.0.1:8092/` shows a friendly-looking mouse and a platter of cookies, which made me think of inspecting *Developer Tools -> Application -> Cookies*.

There I found a cookie named `flag` containing a *Base64*-encoded value:

`VGhlIGZsYWcgaXMgaW4gYW5vdGhlciBjYXN0bGUuIC0tPiBodHRwOi8vMTI3LjAuMC4xOjgwOTIvZ2l2ZV9tZV90aGF0X2Nvb2tpZQ==`

I decoded it directly in the shell using the command:  
`echo VGhlIGZsYWcgaXMgaW4gYW5vdGhlciBjYXN0bGUuIC0tPiBodHRwOi8vMTI3LjAuMC4xOjgwOTIvZ2l2ZV9tZV90aGF0X2Nvb2tpZQ== | base64 -d`,  
which revealed the message `The flag is in another castle. --> http://127.0.0.1:8092/give_me_that_cookie.`

Visiting the new address displays a hint about inspecting HTTP headers, so I did this by going into *Developer Tools -> Network*.  
I found a response header named `flag` containing another *Base64*-encoded value:

`U1BSSVRaOntBX2dyb3VwX29mX3JhdHNfaXNfY2FsbGVkX2FfbWlzY2hpZWZ9`

Decoding this in the shell with `echo U1BSSVRaOntBX2dyb3VwX29mX3JhdHNfaXNfY2FsbGVkX2FfbWlzY2hpZWZ9 | base64 -d` produces the flag.

**How does it work? (Cause/Effect)**:  
The first *Base64*-encoded value stored in the browser cookie pointed to another *castle* (address). Visiting this second address caused the server to return an **HTTP response** containing a field named `flag` with another encoded value.

Since *Base64* is merely an **encoding** and not **encryption**, both values can be decoded by anyone.

### 5. Countermeasures

-/-


### 6. Comments

-/-
