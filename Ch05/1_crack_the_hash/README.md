Write-up Crack The Hash
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `1_crack_the_hash`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `password13`


### 2. Vulnerability

**Name**: Weak password hashing using unsalted MD5

**Description**:  
The description gives the raw hash value `ee684912c7e588d03ccb40f17ed080c9`, which turned out to be a raw **MD5** hash.  
Specifically, an *unsalted MD5* hash, meaning it is vulnerable to a fast direct **dictionary attack** using the wordlist. 

**How did you identify it?**:  
Using CyberChef's *Analyze Hash* function, it showed **MD5** as a possible hash function used to generate it.


### 3. Weakness

**Description**: Weak Password & Unsalted Hash

The password is given in `wordlist.txt` and the stored hash value is given as a raw **MD5** hash. Since the hash is unsalted, a direct dictionary attack using `hashcat` makes testing all the candidate passwords in the wordlist for a match incredibly fast.


### 4. Exploit

**Name**: Hashcat Dictionary Search

**Description**:  
After finding that the password given was generated using an **MD5** hash, I used `hashcat` along with the given `wordlist.txt` file to perform a direct dictionary attack.  

As shown in the slides, using the command below cracks the hash rather quickly:

```bash
hashcat -a 0 -m 0 hashes.txt wordlist.txt
```

**How does it work? (Cause/Effect)**:  
The command above uses a dictionary attack `-a 0` using **MD5** as the hash type `-m 0`, using the hash stored in `hashes.txt` and the given file `wordlist.txt`. 

The **hashcat** command inspects each password in the txt file, applies the **MD5** hash function, and compares it with the target hash, skipping mismatches and stopping once it finds a *match*.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Use password-hashing algorithms such as **Argon2id** with a unique random salt for each password.

**How would it affect your exploit?**:  
It would make a dictionary attack significantly slower and computationally more expensive.


### 6. Comments

I wonder how this would have been if I was not given a wordlist file? There must be someplace to find large password dictionaries, probably...

But what if it was much longer with no immediately discernible patterns or words, so less human-style in choice?   

