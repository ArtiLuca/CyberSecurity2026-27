Write-up Hello Reflected
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `01_hello_reflected`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{reflected_right_back_at_you}`


### 2. Vulnerability

**Name**: Cross-site Scripting (Reflected XSS)

**Description**: Navigating to the address `http://127.0.0.1:8102/` shows a form **Greeting of the day** and asks me to input my name as user input, so that it can greet me. This user input is then submitted through the `name` URL parameter and **reflected** (returned) directly back to me (the user) in the webpage. 

**How did you identify it?**: The exercise' name `hello_reflected`, as well as the text on the webpage, made me think of the *Reflected XSS* vulnerabilities we saw in the slides. 

Inspecting the source code with *CTRL+U* I found the following:

```html
<div class="greet">Hello, !</div>
    <form method="get">
      <input name="name" placeholder="your name">
      <button type="submit">Greet me</button>
    </form>
```

In particular, the form uses the *GET* method and the `name` parameter to submit user input. I confirmed that the application reflected this input when I changed the endpoint to `http://127.0.0.1:8102/?name=Alice`, which displayed **Hello, Alice!** on the webpage.

This suggested that the reflected input could potentially be used to inject actual *JavaScript* or *HTML* code, which I later confirmed in the exploit section.

### 3. Weakness

**Description**: The application takes user-controlled input and places it directly inside the HTML's `<div>` element without properly escaping special HTML characters. This lets attackers inject text that is interpreted by the browser as HTML code rather than ordinary text, potentially allowing *JavaScript* execution.


### 4. Exploit

**Name**: Reflected Cross-Site Scripting (XSS)

**Description**: I tested my theory on *Reflected XSS* by passing as input something that could be interpreted as code by the web browser. I tested this using as input one of the examples seen in class: `<script>alert(1)</script>`. 

Navigating to `http://127.0.0.1:8102/?name=<script>alert(1)</script>` opened a *JavaScript* alert dialog. The webpage also displayed the text *Nice, your script runs in this page! Flag:* followed by the flag. 

**How does it work? (Cause/Effect)**: The application insers the user-controlled input into the *HTML response* without properly escaping special characters. When the browser sees the injected `<script>` tag, it interprets it as actual HTML and executes the *JavaScript* code inside it.

In this case, the browser executed `alert(1)`, opening an alert dialog. The application also displayed the flag, confirming the exploit for the *Reflected XSS* vulnerability.

### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Use HTML output encoding to escape special characters in user-controlled input before including it in the webpage. This ensures that HTML tags supplied by the user are displayed as ordinary text rather than being interpreted by the browser.

**How would it affect your exploit?**: The injected `<script>alert(1)</script>` would be displayed as text instead of being interpreted as *JavaScript* code, preventing the browser from executing the injected script, and therefore also preventing the *Reflected XSS* exploit.


### 6. Comments

Interestingly, after revealing the flag I also found it in a cookie when inspecting the *Storage* tab.

