Write-up Pretty Secure
=============================

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `4_pretty_secure`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{wtf_thats_heavy}`


### 2. Vulnerability

**Name**:  
Easily guessable encryption passphrase.

**Description**:  
The encrypted file uses AES-256, but the passphrase can be obtained by following the hint and finding the cipher's original name.

**How did you identify it?**:  
Using the `file` command showed that `flag.file.enc` contains PGP symmetric key encrypted data using **AES-256**. The description suggested searching for the cipher's original name, which I found to be **Rijndael** through Wikipedia.

> The Advanced Encryption Standard (AES), also known by its original name Rijndael ...

### 3. Weakness

**Description**:  
Even a strong encryption algorithm such as AES-256 cannot protect the message if its passphrase is easily guessed or revealed through a hint.

### 4. Exploit

**Name**:  
Hint-based passphrase recovery and GPG decryption.

**Description**:  
I attempted to decrypt the file using `gpg --decrypt flag.file.enc`, as seen in the slides, but received the following error:

```text
gpg: GnuPG's home directory (/home/valiuk/.gnupg) doesn't exist
```

I fixed this by creating the missing directory and setting the correct permissions:

```bash
mkdir -p ~/.gnupg
chmod 700 ~/.gnupg
```

**How does it work? (Cause/Effect)**:  
Creating the directory and setting rwx permissions allowed GPG to proceed with decryption and ask for a passphrase.

Since the hint suggested finding the original name of AES, I searched for it and found **Rijndael**. Using this as the passphrase allowed GPG to decrypt the file and reveal the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: -/-

**How would it affect your exploit?**: -/-


### 6. Comments
I initially tested *rijndael* as the passphrase, which did not work. On the second attempt, using *Rijndael* with an uppercase R, decryption succeeded revealing the flag as well as an interesting fact on the IBM 3380:

```text
Did you know... The first 1GB hard drive weighed 250 kilograms and cost 0,000. SPRITZ{wtf_thats_heavy}
```

That is indeed heavy.