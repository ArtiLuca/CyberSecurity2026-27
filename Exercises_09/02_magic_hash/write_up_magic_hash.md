Write-up Magic Hash
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `02_magic_hash`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{0e_hashes_are_magically_equal}`


### 2. Vulnerability

**Name**: Type-Juggling & Magic Hash Authentication Bypass

**Description**: The underlying vulnerability is the use of *Magic Hashes* for bypassing authentication. Different passwords result in successful logins because their *MD5 hashes* are treated as equal during a *loose comparison*. 

**How did you identify it?**: Inspecting the *Network* revealed a *GET* request, and within its *response header* I found the following:

```
X-Powered-By: PHP/8.2.35
Set-Cookie: auth_hash=0e462097431906509019562988736854; path=/

``` 

This confirmed the use of *PHP* (along with the version) and also showed a cookie with a *password hash string* that aligns with the format of a *magic hash*. Both of these hinted at a **type-juggling** as the likely underlying vulnerability, which I then confirmed in the exploit section.


### 3. Weakness

**Description**: The *PHP* language uses a *loose comparison operator* `==`, which interprets numeric-looking strings as numbers. In the *MD5 hashes*, this means that the initial `0e` followed by all digits is interpreted as the numeric `0` (i.e., *0 x 10^46209... == 0*). This means that two different hashes can incorrectly compare as equal when implicitly casted by PHP's interpreter.


### 4. Exploit

**Name**: Magic Hashes Authentication Bypass

**Description**: The challenge description hinted the following:


```text
An admin login checks the hash of a password. You do not know the admin's password... but the language used might compare hashes in a surprising way.
```

Navigating to the address `http://127.0.0.1:8098/` shows an **Admin login** requesting a password.

The string stored as the value from the cookie (Section 2) corresponds to a **magic hash** (as seen in the lectures). Specifically, an **MD5 magic hash**. 

The slides show the corresponding string `240610708` for the exact *MD5 hash* stored in the cookie `0e462097431906509019562988736854`, as well as other examples.

Using the examples from the slides, I tried logging in with two passwords that use an *MD5 hash*: `240610708` and `QNKCDZO`. Both of these successfully logged me in.


**How does it work? (Cause/Effect)**: The *MD5 hash* of the first password exactly matches the value found in the cookie, so the successful login makes sense. However, the second password has a different *MD5 hash*, yet it still successfully logs me in.

I used the command `printf '%s' 'QNKCDZO' | md5sum` in the shell to find the hash for the second successful password used. 

Its *MD5 hash* corresponded to `0e830400451993494058024219903391`.  

Clearly, these two hashes differ. However, *PHP's loose comparison* (`==`) interprets both numeric-looking strings as zero (`0e...` interpreted as scientific notation). Therefore, the comparison evaluates as `0 == 0`, returning `true` and allowing authentication.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Using the *strong identity operator* `===` instead of `==` for checking the password hashes during login.

**How would it affect your exploit?**: The comparison would no longer implicitly convert the hash strings into numeric values, meaning two different *MD5 hashes* would not be considered equal.


### 6. Comments

-/-




