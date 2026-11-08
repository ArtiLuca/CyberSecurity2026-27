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

**Name**: Exposed User Credentials & Granting Admin Permissions via Editing a Cookie

**Description**: The login credentials for a development tester account were left for anyone to find in the HTML of the login page.

Other than the exposed credentials, the application relies on information stored in a browser cookie to determine the user's permissions. Since users can edit cookies, this means they could potentially grant themselves admin privileges.

**How did you identify it?**: Navigating to the given address brought me to a page prompting me to *login*, which contained a link directing me to the **Das Blog Login Page**.

Inspecting *Developer Tools -> Network -> Response* for `login.php`, I found a little HTML comment exposing tester account credentials (apparently a footnote left by the programmer...?).

After logging in as the tester account, I found a cookie named `permissions`, set to user, which made me suspect I could modify it to obtain admin privileges.


### 3. Weakness

**Description**: The server relies on the browser cookie for authorisation, instead of relying on trusted information stored on its end.

Since users can edit cookies, blindly trusting the privileges/permissions within them allows anyone to access the page with admin privileges.

Also, the *HTML response body* contained login credentials accessible to anyone inspecting the code.


### 4. Exploit

**Name**: Login using Tester Credentials and Modify Administrative Privileges

**Description**: I inspected the HTML response body of `login.php` and found a comment left over (probably by mistake) containing the **username** and **password** for a development tester account:

```text
<!-- Development test account: user: JohnsTestUser, pass: AT3stAccountForT3sting -->
```

I logged in using these credentials, which was successful, showing the message:

```text
You are now logged in as JohnsTestUser with permissions user.
```

After logging in, I checked *Developer Tools -> Application -> Cookies* and found the cookie `permissions`, set to `user`.

I edited this to `admin`, saved the change, and reloaded the page. This granted me access to **Das Blog** with admin privileges, displaying the flag.

**How does it work? (Cause/Effect)**: The exposed credentials allowed me to log in as a tester account with limited permissions.

However, since the server trusts the value stored in the browser cookie, changing `permissions=user` to `permissions=admin` was enough to trick the server into granting administrative access, even though the account originally only had user permissions.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Have the server check authorization using trusted information stored on its end.

**How would it affect your exploit?**: Modifying `permissions=user` to `permissions=admin` would no longer grant admin privileges since the server would find a mismatch in the trusted information it has.

Also, probably removing the login credentials for the development testers would be wise... 


### 6. Comments

**Note**: I don't know if it was intended, but navigating to port `8092` did not work, but navigating to `8094` brought me to **Das Blog**.

This reminded me of what was said in Lecture 6 about how:

> Users tend to write down passwords (e.g., post-it near the protected device; device with pre-configured passwords)
