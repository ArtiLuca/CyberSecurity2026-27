Write-up Ready XOR Not
=============================

Organisational
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `3_ready_xor_not`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`

Write-up
--------

### 1. Flag

**Flag**: `Alpacaman`


### 2. Vulnerability

**Name**: Repeated XOR key  

**Description**:  
The XOR key `e4Bn` is used repeatedly to encrypt both the known message and the flag.  

**How did you identify it?**:  
Since the description gives the original data as well as its encrypted version, I can **XOR** their bytes to find the repeated *key stream* `e4Bne4Bne4Bne4`.


### 3. Weakness

**Description**: XOR Properties & Repeated Key Stream used for different messages

Since **XOR** is reversible, I can recover the key stream by *XORing* the original data and its encrypted version. Since the same secret key is reused, I can use the recovered key stream to also decrypt the encrypted flag.



### 4. Exploit

**Name**: Known-plaintext XOR attack

**Description**:  
I implemented a Python script `ready_xor_not_script.py` to recover the **XOR key** using the plaintext and the encrypted data, and then use it to decrypt the flag.

**How does it work? (Cause/Effect)**:  
I first decoded the encrypted data and flag from *Base64* into bytes and then also converted the given plaintext into *UTF-8* bytes.

Since **XOR** is reversible, I recovered the key stream by *XORing* the original data (plaintext) with its encrypted representation.
This gave me the bytes `e4Bne4Bne4Bne4`, revealing the 4-byte *key* `e4Bn`. I then *XORed* the encrypted flag with this key, using the *modulo operator* to wrap around its length. This gave me `FLAG=Alpacaman`


### 5. Countermeasures
**Name and briefly describe one Countermeasure**:  
Avoid re-using the same *XOR key stream* for different messages. 

**How would it affect your exploit?**:  
I could still recover the key stream used to encrypt the known message, but I couldn't reuse it to decrypt the flag


### 6. Comments

The exercise name hinted at the use of **XOR**. Also, since both the original and encrypted data were provided, I thought about using XOR's *reversibility* property to recover the key.  
Once I recovered the *key stream*, I noticed that it consisted of the same 4-byte key, `e4Bn`, being repeated.  
The final flag `Alpacaman` also fits the hint about combining two names or animals for the final flag: in this case *Alpaca* and *man* (which in my head is a single animal...)

