Write-up Validate Me
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `04_validate_me`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{client_side_validation_is_not_security}`



### 2. Vulnerability

**Name**: Bypassing Client-Side Validation using Modified HTTP POST Request 

**Description**: The webpage restricts logging in using certain values for *username* and *level of access*. However, these restrictions can be bypassed by sending a *POST request* directly to the server. 

**How did you identify it?**: I inspected the webpage's source code using *CTRL+U* and found the following function:

```js
function validate(user, level) {
      if (user === "admin") return "You cannot be admin!";
      if (level > 9000) return "Access level too high (max 9000)!";
      return null;
    }
```

This hinted at the username being `admin` and access level being greater than `9000` but I had to bypass this validation process somehow.



### 3. Weakness

**Description**: The validation process restricts these values in the browser using JavaScript, which can be bypassed by users. The server, however, does not enforce these same restrictions when receiving a modified *POST request* directly.



### 4. Exploit

**Name**: Edit and Resend HTTP Post Request

**Description**: Navigating to the address `http://127.0.0.1:8095/` displays a login form titled **Request access**, asking for a **username** and **Access level**. I first tried as test values the username `luca` and access level `101`. Clicking the *Send* button showed:

```text
Access denied for luca (level 101)
```

Inspecting *Developer Tools -> Network*, I found a *POST* request to `/submit` with status *403 Forbidden*, with the following *Request Payload*

```text
user=luca&level=101
```

I used **Edit and Resend** and then edited the request's body to the hypothesised username and access level:

```text
user=admin&level=9101
```

After sending this *modified POST request*, the server returned the status *200 OK*. Inspecting the *HTTP response* revealed the flag.


**How does it work? (Cause/Effect)**: The `validate()` function prevents these values from being submitted through the normal login form. However, by directly **modifying** the *POST request*, I can **bypass** this validation and send the values directly to `/submit`, which accepts them and returns the flag.



### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Performing validation and authorization checks on the server's side, rather than relying on the client-side.

**How would it affect your exploit?**: The server would reject the modified *POST* request because the supplied username and access level would fail its server-side validation checks.



### 6. Comments

I had also tested an alternative method using *Developer Tools -> Console*.

When looking at the source code, I noticed that the login form sends the values using `fetch()`. I tried calling it directly in the *Console* using the values used before:

```js
fetch("/submit", {
        method: "POST",
        body: new URLSearchParams({ user: "admin", level: 9101 })
      })
        .then(function (r) { return r.text(); })
        .then(function (t) { console.log(t); });
```

This call also revealed the flag, confirming that I could also bypass `validate()` by making the request directly, without using the form.

**Note**: I noticed that Firefox's **Edit and Resend** option was not available (or at least not immediately visible) in Chrome. It turned out to be rather useful for this particular challenge.
