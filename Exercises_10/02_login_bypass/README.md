Write-up Login Bypass
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `02_login_bypass`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{or_1_equals_1_still_works}`


### 2. Vulnerability

**Name**: SQL Injection (SQLi) & Authentication Bypass

**Description**: The application allows attackers to manipulate the *SQL query* used during authentication by supplying specially constructed input through the login form. This can allow attackers to bypass the password verification and log in as another user.

**How did you identify it?**: Navigating to the address `http://127.0.0.1:8103/` shows an **Member login** page prompting for a username and password.

Since I need to login as admin without the password, I tested various usernames as input. Most of them gave me the *Invalid credentials* error. 

As another test, I tried using as input characters that might interfere with the *SQL query* constructed by the server. In particular, entering `'` as the username showed me the following error: 

```text
SQL error: unrecognized token: "''' AND password=''"
```

After seeing this, I assumed that *SQL* was being used in the login process. Researching online I found that this error is common in *SQLite* when a single quote (`'`) breaks out of a string literal, however I could not independently confirm which database engine the application was using, so *SQLite* was just a hypothesis.


### 3. Weakness

**Description**: The application constructs the authentication *SQL query* by directly taking the user-controlled input and incorporating directly into the *SQL* statement, without using prepared statements with bound parameters.

This means that special characters such as `'` or `--` supplied by the user can be interpreted as part of the *SQL syntax* rather than ordinary text, therefore modifying the query's intended logic.


### 4. Exploit

**Name**: Comment-Based SQL Injection: Aunthetication Bypass

**Description**: After seeing the *SQL syntax error* from section 2, I immagined that the authentication process on the server's backend probably constructed an *SQL query* resembling the examples seed in the lecture slides:

```sql
SELECT * FROM users WHERE username = '$username' AND password = '$password';
```

I first tried using `admin'` as the username, which did not work but gave some more useful information in the error text:

```text
SQL error: unrecognized token: "'admin'' AND password=''"
```

This strongly suggested that user input was affecting *SQL syntax*, since the extra `'` after `'admin'` resulted in unterminated *SQL* code, as if it was now performing something like this in the backend: 

```sql
SELECT * FROM users WHERE username = 'admin'' AND password = '';
```

Since the challenge stated to login as admin **without** knowing the password, I tried using the *SQL comment introducer* `--` to *comment-out* (forcefully ignore) the password related part. Using `admin' --` as the username worked and revealed the flag:

```text
Logged in as admin. Flag: SPRITZ{or_1_equals_1_still_works}
``` 

**How does it work? (Cause/Effect)**: The single quotation mark after `admin` closes the SQL string literal containing the username. The `--` sequence then introduces an SQL comment, causing the remainder of that line tobe ignored.

Under the hypothesis that the application constructs the query using string concatenation, the resulting SQL might resemble:

```sql
SELECT * FROM users WHERE username = 'admin' -- ' AND password = '';
```

The effective query would therefore become:

```sql
SELECT * FROM users WHERE username = 'admin';
```

Since the password condition is now ignored, the database can return the administrator's account without checking the supplied password. This allowed me to bypass authentication and obtain the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: A potential countermeasure could be having the application separate the user-supplied values from the actual SQL structure. As seen in the slides, using prepared statements with bound parameters, for example such as:

```sql
SELECT * FROM users
WHERE username = ?
AND password = ?;
```

The two `?` placeholders would receive the user input values separately from the SQL instructions.

**How would it affect your exploit?**: This means that my username `admin' --` would be compared literally against stored usernames, with the quotation mark and comment characters not altering the SQL query.


### 6. Comments

Interestingly, although the flag mentions the tautology `1 == 1`, I did not seem to need it and only used *comment-based SQL injection* as the exploit.