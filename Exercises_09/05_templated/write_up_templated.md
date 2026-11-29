Write-up Templated
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `05_templated`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{curly_braces_run_my_code}`


### 2. Vulnerability

**Name**: Server-Side Template Injection (SSTI)

**Description**: The server is running on *Python/Flask*, which uses the *Jinja2* template engine by default. The vulnerability occurs when user-controlled input is incorporated directly into a *template string*, allowing **Jinja2 expressions** enclosed in `{{...}}` to be evaluated on the server.

These expressions can potentially access *Python* objects and methods, allowing an attacker to execute commands outside the application's intended functionality.

**How did you identify it?**: When running the Docker container, the terminal identified *Flask*, while the HTTP response header showed *Server: Werkzeug/3.1.9 Python/3.11.18*. Since *Flask* commonly uses *Jinja2*, I investigated possible *template injection* vulnerabilities.

The webpage displays the text **Hello, stranger!** and accepts a name through the `?name=` parameter. While `?name=Luca` displayed **Hello, Luca!**, supplying `?name={{7*7}}` produced **Hello, 49!**. This confirmed that the server was evaluating user-controlled *Jinja2* expressions instead of treating them as ordinary text.


### 3. Weakness

**Description**: The application appears to insert the user-controlled `name` parameter directly into a *Jinja2 template string* instead of passing it safely as a variable. As a result, the template engine treats injected expressions as part of the template itself, allowing an attacker to access server-side objects and potentially execute commands or read files.


### 4. Exploit

**Name**: Server-Side Template Injection (SSTI)

**Description**: The challenge states:

```text
A greeter page says hello to whatever name you pass in the URL. It might run a bit more than just 'hello'. The flag is a file on the server.
```

After identifying **SSTI** as the likely vulnerability, I researched *Jinja2* exploitation techniques.

I found an example in this [Medium](https://medium.com/@sameerimr384/picoctf-2025-ssti-server-side-template-injection-challenge-writeup-62c78ac03185) article, in which the Jinja2 `cycler` object was used to access Python's `os` module through its internal attributes.

Using the example, I adapted it to list all files in the server's root directory by changing the address to:  
`http://127.0.0.1:8101/?name={{ cycler.__init__.__globals__.os.popen('ls /').read() }}`

This listed the contents of the server from its root directory, including a file named `flag.txt`. I then read its contents using:  
`http://127.0.0.1:8101/?name={{ cycler.__init__.__globals__.os.popen('cat /flag.txt').read() }}`  
This revealed the flag.

**How does it work? (Cause/Effect)**: The application evaluates the URL's `name` parameter as part of a *Jinja2 template*.  
The injected expression uses the `cycler` object, specifically its `__init__` attribute refers to a Python function, and `__globals__` provides access to that function's global namespace, which contains the imported `os` module. The `os.popen()` function executes a shell command on the server, while `read()` retrieves its output.  

By first executing `ls /`, I was able to list the files in the root directory, to then use the command `cat /flag.txt` to actually read the flag file's contents.

### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Separate user input from template code. Instead of concatenating the URL's `name` parameter directly into a *Jinja2* template string, pass it as a variable to an existing template. This ensures that user input is treated as data rather than as an expression to evaluate.

**How would it affect your exploit?**: The injected `{{ ... }}` expression would be displayed as ordinary text instead of being executed by *Jinja2*. This means attackers could no longer access *Python* objects, execute shell commands, or read `/flag.txt` through the `name` parameter.


### 6. Comments

-/-
