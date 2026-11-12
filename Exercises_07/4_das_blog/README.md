Write-up Das Blog
=============================

Organisational
--------------

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `04_das_blog`

**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `flag{C00ki3s_c4n_b33_ch4ng3d_?}`

### 2. Vulnerability

**Name**: Exposed Tester Credentials and Editable Admin Permissions

**Description**: The **Das Blog** login page exposes credentials for a test account. After logging in, users can also modify their **permissions** through a browser cookie.

**How did you identify it?**: I inspected *Developer Tools -> Network -> Response* and found the document `login.php`. Within its *Response* HTML I found the login credentials for a tester account.

After logging in with the exposed credentials, I checked *Application -> Cookies* and noticed a cookie named `permissions`, with a value currently set to `user`.


### 3. Weakness

**Description**: The server relies on the editable `permissions` cookie for authorisation. Also, the tester credentials were left in the HTML response body for anyone to find.


### 4. Exploit

**Name**: Login Using Exposed Credentials and Cookie Modification

**Description**: Inspecting the *Response HTML* of the document `login.php`, shows what looked like a comment left by the developer:

```html
<!-- Development test account: user: JohnsTestUser, pass: AT3stAccountForT3sting -->
```

I tried logging in with these credentials and got:

```text
You are now logged in as JohnsTestUser with permissions user.
```

I then returned to *Application -> Cookies*. The `permissions` cookie was set to `user`, so I changed it to `admin` and then navigated back to the initial login page.

Since I modified the `permissions` cookie, this now granted me access to **Das Blog** as admin, displaying the flag.

**How does it work? (Cause/Effect)**: The exposed credentials allowed me to log in as a normal user. Since the server trusts the permissions stored in the browser cookie, changing `permissions=user` to `permissions=admin` was enough to gain admin privileges.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Check permissions using trusted server-side information and remove exposed development credentials.

**How would it affect your exploit?**: Modifying the cookie would no longer grant admin privileges, and the exposed account could no longer be used to log in.


### 6. Comments

**Note**: The instructions indicated port `8092`, which didn't work. Port `8094` brought me to the initial **Das Blog** login page.

This reminded me of Lecture 6, where we discussed users writing down passwords or leaving default credentials on devices.
