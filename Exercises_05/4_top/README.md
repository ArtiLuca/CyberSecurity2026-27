Write-up Top
=============================

Organisational
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `4_top`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `34C3_otp_top_pto_pot_tpo_opt_wh0_car3s`


### 2. Vulnerability

**Name**: Exposed PRNG Seed 

**Description**:  
The encryption algorithm uses a *timestamp* as the *seed* for a **PRNG**. In particular, this same timestamp is appended to the encrypted message after being *XORed* with the constant byte `0x88`. 

**How did you identify it?**:  
Inspecting the Python script `top.py`:

```py
cur_time = str(time.time()).encode('ASCII')
random.seed(cur_time)
```

and the encryption operation

```py
c = [m ^ k for (m,k ) in zip(msg + cur_time, key + [0x88]*len(cur_time))]
```

revealed that the timestamp used to generate the key made up the *ending bytes* of the ciphertext, so I could recover it.


### 3. Weakness

**Description**: Deterministic PRNG and Exposed Seed

Since a **PRNG** generates the same sequence when used with the same *seed*, I can recover the timestamp used originally by reversing the *XOR* operation with the constant byte `0x88`. I can then re-use it as the *seed* in the **PRNG** to reproduce the *pseudorandom key stream* used for encryption.

### 4. Exploit

**Name**: PRNG Seed Recovery and XOR Decryption

**Description**:  
I implemented a Python script `top_script.py` to recover the timestamp from the `top_secret` file, reconstruct the encryption key using the **PRNG**, and finally decrypting the original message through **XOR**

**How does it work? (Cause/Effect)**:  
I first read the encrypted file `top_secret` in binary mode (`rb`) and obtained **75 bytes**. From the provided Python script`top.py`, I noticed that the ciphertext consists of two parts:

1. The original message *XORed* with the generated key
2. The timestamp *XORed* with the constant byte `0x88`

Since the timestamp doesnt necessarily have a fixed-length, I first determine its length dynamically by iterating over the ciphertext in reverse, *XORing* each byte with `0x88` and checking whether the result corresponds to a valid timestamp value (`0-9` or `.`), upadating a length counter if it is and breaking from the loop if not.

Once I find the length of the timestamp, I split the ciphertext into `encrypted_message` and `encrypted_timestamp`.

I then *XOR* each byte of `encrypted_timestamp` with the byte `0x88` to obtain the original timestamp, and then set is as the *seed* for the **PRNG**.

```py
random.seed(curr_time)
```

I can then reproduce the same sequence of pseudo-random numbers using `random.randrange(256)` for each byte of the encrypted message, recovering the key.

I then recover the original plaintext by *XORing* the recovered key with the encrypted message, which yields:

```text
Here is your flag: 34C3_otp_top_pto_pot_tpo_opt_wh0_car3s
```

### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Avoid including the *PRNG seed* in the encrypted output, since this allows an attacker to recover it.



**How would it affect your exploit?**:  
Without directly recovering the seed from the ciphertext, I could no longer reproduce the original key stream using the same method.


### 6. Comments

This challenge took longer than expected, and I tried not to use hints. 

To not flood the Comment section, a more detailed version of my original notes/process can be found in `original_notes.md` (mostly notes just for myself, but uploaded them anyways)


