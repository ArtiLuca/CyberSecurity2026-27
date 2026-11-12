Write-up Alphabet Soup
=============================

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `3_alphabet_soup`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `doingthisbyhandismorefunthananonlinetool`


### 2. Vulnerability

**Name**:  
Weak monoalphabetic substitution cipher

**Description**:  
The ciphertext uses a fixed letter-to-letter substitution, which can be recovered by identifying repeated patterns and recognizable word structures.

**How did you identify it?**:  
The `K'Q` was a dead giveaway of actually being `i'm` because of the use of the apostrophe. Knowing that the letter `K` mapped to `i`, the solitary `F` must map to the letter `a`. Then guesses such as `W` mapping to `f` lead to guessing `fAaI` as being `flag`, and so on...

### 3. Weakness

**Description**:  
Since the same letters are always substituted by the same other letters, patterns and letter frequencies are preserved. In this case, keeping spaces and punctuation also made it easier to identify common English words through trial and error.

### 4. Exploit

**Name**:  
Repeated trial and error letter substitutions

**Description**:  
Since the text is entirely formed by uppercase letters (as well as the two special characters) this makes testing each letter substitution easier to validate.

**How does it work? (Cause/Effect)**:  
I substituted my guesses as lowercase letters so to help visualize if the substitution was correct and also see what patterns showed up before making my next guess. Using `tr` I could keep track of each substitution as I progressed. 

At the end of the decryption process the last shell command (abbreviated for space) was:

`echo "MKXU IDKMI DM ... " | tr 'KQFWAIDMBGPTUCSVLXJNH' 'imaflgonsdyuervwhcptb'`

This produced the message:

```text
nice going on solving the cryptogram! i wonder if you did this by hand or used your resources. i'm sure now you want a flag so here it is flag doingthisbyhandismorefunthananonlinetool
```

### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Use modern encryption such as AES with a secret key instead of a fixed substitution cipher.

**How would it affect your exploit?**:  
Decryption would require secret key instead of simple letter substitutions.


### 6. Comments
I originally thought of using **Kasiski elimination** and/or frequency analysis using an **IoC**, but after noticing that single apostrophe in `K'Q` I saw that it was actually just a substitution cipher which could be directly solved using shell commands.



