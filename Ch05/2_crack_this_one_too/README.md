Write-up Crack This One Too
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `2_crack_this_one_too`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{a_deal_is_a_deal_is_a_deal_is_a_deal_is_a_seal}`


### 2. Vulnerability

**Name**: Unsalted hash & Limited possiblity of letter combinations

**Description**:  
The description gives the raw (*unsalted*) hash generated using **SHA-1** along with the partially complete flag, with exactly four fixed-position characters missing.

Since the hash is unsalted and only four characters are missing, the set of possible combinations is not too large. I can use a **brute-force mask** attack to crack the hash rather quickly.

**How did you identify it?**:  
Using CyberChef's *Analyze Hash* function, which listed **SHA-1** as a candidate hash.


### 3. Weakness

**Description**: Unsalted Hash & Partially complete flag

Since the flag is given with only four characters missing, knowing that a **SHA-1** hash was used makes cracking the hash relatively fast. Most modern GPUs can go through all the possible combinations in less than a second.

### 4. Exploit

**Name**: Brute-Force Mask Attack

**Description**:  
As shown in the slides, I used `haschat` to perform a **brute-force mask** attack (mode `-a 3`) using hash **SHA-1** (`-m 100`) and using placeholder values `?a` for the four missing letters, which tests all possible letter/digit/special character replacements. The command used was:

```bash
hashcat -a 3 -m 100 712b6bed37b035848180f5a1da6e02b52027f924 "SPRITZ{a_deal_is_a_deal_is_a_deal_is_a_deal_is_a_?a?a?a?a}"
```

**How does it work? (Cause/Effect)**:  
This performs a **brute-force mask** attack that tests all possible character-replacement combinations, applying the **SHA-1** hash for each one and checking it against the given hash value. 

Although it is slightly more computationally heavy compared to the dictionary attack in the first exercise, it still works relatively quickly given the message length and relatively small set of combinations to check. In less than 1 second, the operation terminated with the match found, with the missing characters being `seal`.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Avoid disclosing most of the flag while leaving only a few characters unknown.

**How would it affect your exploit?**:  
Without a partially complete plaintext, I could no longer use a simple four-character `hashcat` mask to exhaust the possible combinations quickly.

### 6. Comments 

If I knew the four missing characters were lowercase letters, I could have used `?l` as the placeholder value. Although the difference in computation is negligible, it does reduce the possible combination set size, which is worth noting.

