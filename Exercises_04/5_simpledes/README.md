Write-up Simpledes
=============================

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `5_simpledes`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `Gigem{MiN0n!}`


### 2. Vulnerability

**Name**: -/-

**Description**: -/-

**How did you identify it?**:  
Larry explicitly gives me the key and the binary ciphertext in the challenge description.

### 3. Weakness

**Description**: -/-

### 4. Exploit

**Name**:  
Reversing Larry's *DES-based Feistel* algorithm.

I searched **DES** algorithm and read about it on Wikipedia. In particular, I found:

> > The key schedule for decryption is similar—the subkeys are in reverse order compared to encryption. Apart from that change, the process is the same as for encryption.

> The Feistel structure ensures that decryption and encryption are very similar processes—the only difference is that the subkeys are applied in the reverse order when decrypting. The rest of the algorithm is identical.

**Description**:  
I implemented a Python script, `larry_des.py`, to decrypt the ciphertext using Larry's algorithm, adapting the operations to operate in reverse. Since Larry's algorithms uses DES-based approach, the decryption process can use the same keys in reverse order.

**How does it work? (Cause/Effect)**:  

I divided the *48-bit ciphertext* into four *12-bit blocks*. For each block, I applied the two *rounds* in **reverse** order, using the key starting index `Key[2i+1-r]`. The script expands the left half, performs *XOR* with the corresponding key bits, uses the given *S-boxes*, and recovers the previous halves through *XOR*.

After reversing both rounds, the resulting blocks can be concatenated to produce the binary stream `010011010110100101001110001100000110111000100001`.  

I split this into 8-bit chunks and converted it into ASCII, obtaining `MiN0n!`, which I then submitted to Larry in the requested format. 

### 5. Countermeasures

**Name and briefly describe one Countermeasure**: -/-

**How would it affect your exploit?**: -/-


### 6. Comments

Larry provided a simplified *DES-based algorithm* using 12-bit blocks, two rounds, XOR operations and S-boxes.
After reading about **DES**, I found that **Feistel** decryption can be performed by reversing the order of the round keys. 

Knowing this, I adapted the given algorithm to expand the *left half* instead of the *right half* and *reverse* the Feistel operation.
