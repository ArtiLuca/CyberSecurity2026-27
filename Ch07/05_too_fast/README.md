# Write-up Too Fast

## Organisational

**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `05_too_fast`

**Permission granted**: `Yes`

## Write-up

### 1. Flag

**Flag**: `SPRITZ:{fas_10_your_seatbelt}`

### 2. Vulnerability

**Name**: Flag Exposed Despite Timed Redirect

**Description**: The application briefly displays the flag before redirecting to `/too_slow`, but the sensitive data is still delivered to the browser.

**How did you identify it?**:

Clicking *Get your flag* seemed to open the flag page for an instant before redirecting. In *Developer Tools -> Network*, I noticed two requests: `/flag` and `/too_slow`.

This made me suspect that the flag was still available in the earlier HTTP response.

### 3. Weakness

**Description**: The application relies on a JavaScript redirect to hide the flag. However, redirecting the browser doesn't prevent someone from inspecting information already received.

### 4. Exploit

**Name**: HTTP Response Inspection with Network Logs

**Description**:

I enabled **Keep log** in *Developer Tools -> Network* so the `/flag` request wouldn't disappear after the redirect.

Inspecting its HTML response body, I found the flag along with this JavaScript:

```html
<script>
    setTimeout(() => {
        window.location.href = "/too_slow";
    }, 250);
</script>
```

This explains why I was redirected so quickly, after approximately 250 ms.

**How does it work? (Cause/Effect)**:

Even though the browser redirects to `/too_slow`, the response containing the flag has already been delivered. Keeping the Network log allowed me to inspect that response afterward.

### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Perform access checks on the server before sending sensitive information.

**How would it affect your exploit?**: The flag wouldn't be delivered to an unauthorized user, so inspecting the HTTP response wouldn't reveal it.

### 6. Comments

To confirm the redirect, I also experimented with the Timer breakpoints under *Developer Tools -> Sources*. The debugger paused JavaScript execution, allowing me to see the flag page before being redirected.

I thought about editing the JavaScript timer directly, but didn't test that since I had already recovered the flag.
