Write-up Cookie Jar
=============================

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `02_cookie_jar`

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

**Name**: Cookie and HTTP Header Inspection with Base64 Decoding

**Description**: The webpage at `http://127.0.0.1:8092/` shows a mouse and a platter of cookies (I'm hungry now). This made me inspect *Developer Tools -> Application -> Cookies*, where I found a stored browser cookie `flag` containing a *Base64* value:

```text
VGhlIGZsYWcgaXMgaW4gYW5vdGhlciBjYXN0bGUuIC0tPiBodHRwOi8vMTI3LjAuMC4xOjgwOTIvZ2l2ZV9tZV90aGF0X2Nvb2tpZQ==
```

Decoding the value in the shell with  
`echo VGhlIGZsYWcgaXMgaW4gYW5vdGhlciBjYXN0bGUuIC0tPiBodHRwOi8vMTI3LjAuMC4xOjgwOTIvZ2l2ZV9tZV90aGF0X2Nvb2tpZQ== | base64 -d`  
revealed the following text:

```text
The flag is in another castle. --> http://127.0.0.1:8092/give_me_that_cookie
```

I visited this address and inspected *Network -> Response Headers*, finding another *Base64* encoded value under the field *Flag*:

```text
U1BSSVRaOntBX2dyb3VwX29mX3JhdHNfaXNfY2FsbGVkX2FfbWlzY2hpZWZ9
```

Decoding this second value using  
`echo U1BSSVRaOntBX2dyb3VwX29mX3JhdHNfaXNfY2FsbGVkX2FfbWlzY2hpZWZ9 | base64 -d`  
revealed the flag.

**How does it work? (Cause/Effect)**: The first encoded value pointed to another address, which returned a second encoded value containing the flag. Since *Base64* is **encoding**, not **encryption**, both could be decoded directly.


### 5. Countermeasures

-/-


### 6. Comments

-/-
