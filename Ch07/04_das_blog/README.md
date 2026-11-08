Write-up Das Blog
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `04_das_blog`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`

Write-up
--------

### 1. Flag

**Flag**: `flag{C00ki3s_c4n_b33_ch4ng3d_?}`


### 2. Vulnerability

**Name**: Granting Permissions via Editing Cookie

**Description**:  

**How did you identify it?**: TODO


### 3. Weakness

**Description**:  
The server relies on the browser cookie for authorisation, instead of relying on trusted information stored somewhere on its end.  
Since users can edit cookies, blindly trusting the privileges/permissions within them allows anyone to access the page with admin privileges.

Also, the *HTML body* in the *Response header* contained login credentials accessible to anyone inspecting the code.


### 4. Exploit

**Name**: Login using Tester Credentials and Modify Aministrative Privileges

**Description**: TODO

**How does it work? (Cause/Effect)**: TODO


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Having the server check authorization using trusted information stored on its end.

**How would it affect your exploit?**:  
Modifying `permissions=user` to `permissions=admin` would no longer grant admin privileges since the serve would find a mismatch in the trusted information it has.

Also, probably removing the login credentials for the development testers would be wise... 


### 6. Comments

**NOTE** I don't know if it was intended but navigating to port `8092` did not work, but navigating to `8094` brought me to **Das Blog**.


Inspecting the *Network* in developer tools I found a cookie `PHPSESSID=4dhjfiigb6ru2tve4f0ut8p4tv` for `127.0.0.1`, indicating a possible PHP session being logged/maintained by the server (makes sense, since it is login auth)

I was prompted to *login* which was in hyperlink text. I opened the hyperlink in a new tab and was brought to the **Das Blog Login Page** at address `http://127.0.0.1:8094/login.php`.

Inspecting *Developer Tools -> Network* and inspecting the *Responde Header* of `login.php` I found a little footnote in the HTML above body:

Inspecting the *Response Header* and the HTML body within, I found the text: `<!-- Development test account: user: JohnsTestUser, pass: AT3stAccountForT3sting -->` (apparently a footnote left by the programmer...?)

This reminded me of what was said in Lecture 6 about how *Users tend to write down passwords (e.g. post-it near the protected device; Deviced with pre-configured passwords)*, in this case as a ittle footnote probably for whoever wrote it (and forgot to remove it) making it vulnerable to an attack. 

I logged in using the **username** `JohnsTestUser` and **password** `AT3stAccountForT3sting` and upon logging I got the message:  
*You are now logged in as JohnsTestUser with permissions user*.

I then went back to the initial tab with the *login* and checked the same cookie `login.php` from before and now found that it had a field **permissions** set to `user`. I edited this to `admin` and reloaded the page, which successfully logged me into **Das Blog**, displaying the key: `flag{C00ki3s_c4n_b33_ch4ng3d_?}`
