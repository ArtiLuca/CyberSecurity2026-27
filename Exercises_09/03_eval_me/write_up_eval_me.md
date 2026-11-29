Write-up Eval Me
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `03_eval_me`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{eval_is_evil_dont_use_it}`


### 2. Vulnerability

**Name**: PHP Code Injection via `eval()`

**Description**: The application allows users to execute arbitrary *PHP code* through the **QuickCalc** input field.

**How did you identify it?**: Navigating to the address `http://127.0.0.1:8099/` shows **QuickCalc**, an expression evaluator.

Inspecting the *Network*, I found a *GET* request and, within its *response headers*, found **PHP/8.2.35** and **Apache/2.4.69 (Debian)**, hinting at *PHP* and *Linux* being used for the evaluation of the expressions. 

I then tried experimenting with a different expression, `; ls -alh`, which showed the following error message as the result:

```text
 Parse error: syntax error, unexpected token ";" in /var/www/html/index.php(21) : eval()'d code on line 1
```

Although it did not work, it gave me useful information: `index.php` confirms **PHP** use, the location of the script is */var/www/html/index.php*, and the function `eval()` is likely involved in evaluating the input.


### 3. Weakness

**Description**: The arithmetic calculator uses the function `eval()` to evaluate the user-input expression, treating the provided string as native *PHP* without checking that the input contains only numbers and a strict set of mathematical operators. This allows attackers to inject *PHP functions* to extract information from the server.



### 4. Exploit

**Name**: PHP Code Injection via `eval()`

**Description**: After seeing the initial response header, I tested `phpinfo()` in the calculator, which displayed information about the PHP environment. After confirming that *PHP* was being used, I did some research online on *PHP's* documentation. 

I also confirmed that Linux was being used by using `system('pwd')` as input. This returned the path */var/www/html*.

**How does it work? (Cause/Effect)**: Using `system('ls -alh /')` as input produced a list as in a Linux shell. Knowing this, I decided to use `system('grep -R "flag"')` as input to recursively search file contents for any instances of the word `flag`. This did not output the flag; however, it did execute successfully. Inspecting the *response body* of the *GET* request showed at the very bottom:

```html
index.php:<?php // SOLUTION: the expr param is passed to eval(), so your input runs as PHP (slide 8). The flag is in an environment variable, not a file: read it with ?expr=getenv('FLAG') , or run ?expr=phpinfo() and search the Environment section (the slide's example). ?expr=system('printenv FLAG') also works.
index.php:    $joke = array('help', 'flag', 'spritz', 'password', 'ls', 'cat');
```

This confirmed that `eval()` was processing the string passed as input, and also directly provided the solution in a comment. Using `getenv('FLAG')` as input caused `eval()` to execute it as raw *PHP code*, returning the `FLAG` environment variable and revealing the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Avoid using `eval()` and instead rely on a dedicated arithmetic expression parser, which evaluates only numbers and a strict list of known math operators rather than executing strings as code.

**How would it affect your exploit?**: The input string would not be interpreted as raw *PHP code*, and injected functions such as `system()` or `getenv()` would be rejected by the stricter parser's validation.

### 6. Comments

***Note1***: Since we did not cover *PHP*, I searched online for PHP's documentation. Sites such as *hacktricks.wiki* and *php.net* were useful. 

***Note2***: I only noticed later on that I could have found the flag at the very beginning after confirming that *PHP* was being used. When I used `phpinfo()`, this showed information on the application, including the actual flag, in the section *ENVIRONMENT* under the field *FLAG* as an *environment variable*.

***Note3***: The `grep` result also revealed a "joke" showing an array with a list of "censored" words (`ls`, `flag`, `password`, etc.), which explains why initially using `ls` as a plain string instead of `system('ls')` showed the error *No flag. I can't help you, sorry.*
