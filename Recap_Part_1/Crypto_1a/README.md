Write-up The Double Agent (Crypto 1a)
=============================

Organizational (no points)
--------------

**Your Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Challenge Name**: `The Double Agent (Crypto 1a)`  
**Today's secret**: N/A


Write-up
--------

### 1. Flag

**Flag**: `spritz{no_pain_no_gain}`


### 2. Vulnerability

**Primary Vulnerability**: `XOR encryption using short repeated key`

**Secondary Vulnerabilities (if any)**: -/-

**Description**: The encrypted message uses a *XOR encryption* with a short repeated key, composed by a limited sample of characters (low *entropy*). Since *XOR* is **reversible**, I can take advantage of this and reverse the encryption by implementing a *brute-force* approach. 

**How did you identify it?**: The description gave me several clues: 

 - The *bitwise operation* using a *algorithmic approach with repeating key* made me thing of *XOR*
 - The intercepted message *"Simplicity is genius. Why use many when few do trick? Letters from the alphabet - that's my style."* made me think that a *brute-force* approach was feasible, given the key length and composition restraints.
 - It also tells me that the *plaintext* will cotain the text `spritz{` somewhere within


### 3. Weakness

**Description**: The underlying weakness stems from the fact that the *XOR encryption* uses a repeated key with low entropy and short length. Since the key is composed only using the letters of the alphabet, considering both uppercase and lowercase letters gives a key space of `52^n`. If the key length `n` is very short, this makes a *brute-force* attack very fast, also facilitated by the fact that we are given a *known plaintext string*, allowing for faster verification on whether the decrytion process was successful or not.


### 4. Exploit

**Name**: Brute Force XOR

**Description**: Since CyberChef is allowed, I used its dedicated **XOR Brute Force** tool using the `encrypted_message` file directly as the input. Setting a sufficiently large sample size (ex: `1000`) and giving the known *crib* (`spritz{`) allows performing all possible key combinations for key lengths, from `1,2,3, ...`. Using a *key length of 2* worked, displaying the original key used for the encryption along with the recovered plaintext.

**How does it work? (Cause/Effect)**: The CyberChef tool performs a *brute-force* approach and tests all possible keys for a given length. Since *XOR* has the property `ciphertext = plaintext ^ key`, being also *reversible* allows testing `ciphertext ^ key = plaintext`. It does so for each possible combination and checks if the decrypted *plaintext* contains the known crib `spritz{`. 

Since the key length is relatively short, it does this operation quite fast, displaying the original key used in *hex* as `444d` (which in ASCII is `DM`) followed by the *plaintext* (I only show the initial part):

```text
Key = 444d: CLASSIFIED TRANSMISSION - ENCRYPTED CHANNEL DELTA-MIKEOPERATION: SHADOW MIRRORAGENT: THE CHAMELEONSTATUS: DEEP COVER - ACTIVETo my handler,The infiltration is complete. I've gained their full confidence - they trust me completely now. Playing both sides of this game has never been easier.I've accessed their secure systems. The intelligence you requested is ready for extraction. 

...(omitted)
```

Within this decrypted *plaintext* I found the flag, enclosed in the hinted format `spritz{...}`.

**Counter measures/Difficulties**: Since CyberChef was allowed, this made this *brute-force* approach much easier. Otherwise, I would have had to implement a Python script myself for testing all possible combinations for incremental key-lengths.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: The encryption should use a more secure and modern algorithm such as *AES-256* instead of a *XOR* with a short repeated key, as well as using a securely generate `256-bit` key (more *entropy*)

**How would it affect your exploit?**: This would make the reversal of the encryption much harder, since the *brute-force* approach would now have to test a massive number of possibilities, `2^{256}` with *AES-256*, which with current technology is not feasible.


### 6. Comments

Inspecting the encrypted file with `file` displayed `encrypted_message: PDP-11 executable not stripped - version 30`, seemingly on purpose to throw me off maybe...?

Using `cat` to view the encrypted message showed the contents as raw bytes with weird formatting, so I decided to simply use that as input in CyberChef.

Initially, I tested most common occurrences using this small script:

```py
from collections import Counter

with open("encrypted_message", "rb") as file:
    encrypted_msg = file.read()

for byte, count in Counter(encrypted_msg).most_common():
    print(f"{bytes([byte])} (int {byte}): {count}")
```

This showed that the two most common bytes within the *ciphertext* corresponded to the characters `d` and `!`:

```text
b'd' (int 100): 84
b'!' (int 33): 80
```

(...had to look at my ASCII table)

---

***--- Addendum---***  
**Note:** This part was not in my official exercise simulation and was only meant as practice in implementing a corresponding Python script.

If no Internet access was allowed, I would have had to implement my own script to implement the same process done by CyberChef. 
Knowing the key is composed only using letters of the alphabet, this means it could be made up by any of the `26+26 = 52` uppercase/lowercase letters:

`letters = abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ`.

In particular, the file seems to contain *raw bytes*, therefore Python adds the character `b` since it represents a *bytes literal*. Also, I know that the text `spritz{` appears in the *plaintext*, so I can store this as `crib = b'spritz{` in the script.

The first script I tried was assuming that the key was made up by a single letter, which meant testing 52 possiblities.  
Assuming the binary file was read and stored in *ciphertext*, I tried each single letter in `letters` and built a list `decrypted` by appending the result of *XORing* each byte in *ciphertext* with the single-letter key. 

For each constructed list, I then checked if the `crib` was present in the recovered *plaintext*. If it was and the *plaintext* was coherent enough, it means very likely I found the key, and if not, I moved on to the next key. The single-letter key did not yield any results, therefore I tried implementing the same script for a key made up of two letters in `letters`, deciding to implement a variable-length script if the two-length key also yielded no results. 

However, the script testing two-length keys worked, displaying the same key `DM` found by CyberChef, followed by the same recovered *plaintext* (and flag).

The script can be found in `brute_force_xor.py` and works off the same principle, using *XORs self-inverse property* and the known *plaintext* string to **reverse** the encryption and find the original *key* and recover the *plaintext*. 






