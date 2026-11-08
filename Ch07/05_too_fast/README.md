Write-up Too Fast
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `05_too_fast`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ:{fas_10_your_seatbelt}`


### 2. Vulnerability

**Name**: Information Exposed through Timer Redirect

**Description**:  
Navigating to the given address shows the text *Get your flag* with a hyperlink in *flag*. Clicking the hyperlink seems to show the page with the flag, but only for a brief instant before redirecting me to the address `http://127.0.0.1:8095/too_slow` with the text **Too slow** and *Maybe you want to try again.*, with *try again* as a hyperlink. 

Clicking on this brings me back to the starting page. So it seems to be going in a loop, always displaying the sensitive data (flag) for an instant before redirecting me. Still, I am visiting the page, even if only for an instant, so the sensitive data is still being delivered at one point.

**How did you identify it?**:  
Since the text says *Too slow*, it seems that the browser redirects me after a short delay for some reason.

I inspected what was happening by going to *Developer Tools -> Network* and found the document `too_slow` along with another document `flag`, which seemed to appear and then quickly disappear just as I was being redirected. 

I enabled the option **Keep log** in the *Network* section to have the document `flag` remain in the log in order to better inspect it.

Inspecting the *HTTP response body* of the `flag` document, I found the culprit of the redirect: a `setTimeout()` script. More importantly, I was now able to view the flag. 


### 3. Weakness

**Description**:  
The sensitive data (flag) is relying on protection through a forced redirect after a short time interval.  
However, since JavaScript runs in the user's browser, simply redirecting the page does not remove the fact that the sensitive data was visited (even if for but an instant). 

In general, access control to the server should not depend on restrictions based on the user. 


### 4. Exploit

**Name**: HTTP Response Inspection & Preserving Network Logs after Redirect

**Description**:  
Enabling the **Keep logs** option in the *Network* section allowed me to capture the data being delivered and inspect the *HTML response body* of the *Response header*, containing the flag.

I also found the culprit of the redirect to be a JavaScript:

```html
<script>
    setTimeout( () => {
        window.location.href = "/too_slow";
    }
    , 250);
</script>
```

**How does it work? (Cause/Effect)**:  
By keeping a log of the network, I can inspect the *HTTP response* containing the sensitive data (flag).

Since the sensitive data was delivered and logged, even if the redirect happens, I can still inspect the captured HTML response body and find the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Having the server display the sensitive information only after performing authorisation checks.

**How would it affect your exploit?**:  
If the server performed authorisation checks, blocking on any unauthorised access, the sensitive information would never be delivered to the user, making the exploit used not work anymore. 


### 6. Comments

The culprit of the redirect was the JavaScript `setTimeout()` script, which also explains why I was being redirected so fast, only after *250ms*. 

To confirm this, I went to *Sources -> Event Listeners breakpoint* and checked the **Timer** box. Specifically, I enabled the **Timer** breakpoints in *Developer Tools*, except for `setTimeout`. 

When I repeated the experiment, the debugger paused JavaScript execution, allowing me to inspect the flag page before the redirect occurred.

I tried one last time and confirmed that the script was the culprit, as now the page freezes on the success (flag page), displaying the flag between two Latin excerpts: 

```html
<p>
    Lorem ipsum ... veritatis.<br>
    SPRITZ:{fas_10_your_seatbelt}<br>
    // more latin
    Lorem ... aliquip.
    </p>
```

I also thought about directly editing the HTML script and the 250ms value, but I did not test this as I had already recovered the flag:

