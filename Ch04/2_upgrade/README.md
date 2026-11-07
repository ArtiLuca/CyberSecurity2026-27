Write-up Upgrade
=============================

Organisational 
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `2_upgrade`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`

Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{theforceisstrongwiththisone}`


### 2. Vulnerability

**Name**:  
Weak Encryption - Vigenère cipher

**Description**:  
The message was encrypted using **Vigenère**, which uses a repeating key to apply different **Caesar** shifts to each letter. 

**How did you identify it?**:  
The clue *"caesar is everything. But he took it to the next level"* suggested **Vigenère** as an extension of **Caesar** cipher. I also noticed that `vh` appears twice in the ciphertext, exactly 18 positions apart. Using **Kasiski elimination** as seen in the slides, this suggested possible key lengths that are divisors of 18, including 6, which is the length of `caesar`.


### 3. Weakness

**Description**:  
Vigenère uses the same shifts in sequence using a single key, so finding the key leads to the solution. In this case, the key was also hinted at directly in the description.


### 4. Exploit

**Name**:  
Vigenère decryption using the key **caesar**.

**Description**:  
Taking the clue *"caesar is everything"* literally, I tested `caesar` as the key. 

I implemented the decryption in `upgrade_script.py`, repeating the key over the ciphertext:

```text
vhixoieemksktorywzvhxzijqni
caesarcaesarcaesarcaesarcae
```

**How does it work? (Cause/Effect)**:  
Using `i % len(key)` to wrap around the key's length, the script converts each ciphertext and key character into numerical values using `ord`, keeping in mind that everything is lowercase.

I then applied the decryption formula from the slides $P = (C - k) \mod 26$, where $P$ is the decrypted value, $C$ is the encrypted value and $k$ is the shift determined by the key.  

The result is converted back into a character using `chr`, and all characters are joined to obtain the plaintext/final flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Use a stronger, more modern encryption. For example **AES** or even **ChaCha20**.

**How would it affect your exploit?**:  
It would not work anymore, as decrypting it would then require a secret key. ChaCha20 I think is a stream cipher, so the approach would differ slightly (possibly through implementing XOR logic would be my best guess).

### 6. Comments
Initially, I tried to determine the key length through **cryptanalysis** rather than relying on the clue.

From the repeated `vh` sequence, I considered key lengths of 2, 3, 6 and 9. I experimented with a Python script that separated the ciphertext into columns and calculated their *similarities* to compare the possible lengths and then brute-force tests. However, the ciphertext contains only 27 characters, making this statistical approach rather unreliable.  

After spending quite some time trying to recover the key this way, I reconsidered the clue and realized that `caesar` was the key, which I confirmed (out of frustration) directly using CyberChef. I then wrote the decryption in Python.