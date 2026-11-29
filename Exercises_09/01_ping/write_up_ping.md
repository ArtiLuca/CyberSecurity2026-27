Write-up Ping
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `01_ping`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{a_semicolon_is_all_it_takes}`



### 2. Vulnerability

**Name**: OS Command Injection

**Description**: The application allows users to input additional shell commands through the *IP address* input field.

**How did you identify it?**: Inspecting the *Network* I found a *GET* request and noticed in the *Response header* that the server used *Apache/2.4.69 (Debian)*, which hinted at Linux. After seeing this, I tried appending shell commands in the input field and noticed that the appended shell commands were being executed in addition to the `ping` command, confirming the use of Debian/Linux on the server side.


### 3. Weakness

**Description**: The application passes user-controlled input directly to an OS shell without sanitizing special characters like `;`.
 

### 4. Exploit

**Name**: Shell Command Injection

**Description**: Navigating to the address `http://127.0.0.1:8097/` displays a form for *pinging* a host using a Linux-based server.  

After testing the placeholder IP address of `8.8.8.8`, I remembered the lecture slides about **Command Injection** and tried using `;` to execute additional commands.  
Using the command `127.0.0.1 ; ls /` listed all the folders and files in the server's root directory, including a file named `flag.txt`. 

I tried simply reading this with `127.0.0.1 ; cat flag.txt`, but that did not work, so I decided to check what the current working directory was using the command `127.0.0.1 ; pwd`. This revealed the path */var/www/html*, which explains why my previous `cat` command did not work. 

Using the **absolute path** of the file with the command `127.0.0.1 ; cat /flag.txt` worked, revealing the flag.

**How does it work? (Cause/Effect)**: The application allows users to `ping` a host through a server running on Linux. 

By appending special characters such as `;` I can have the server execute additional shell commands independently of the `ping` and, therefore, inspect files in the server's root directory that would not otherwise be directly accessible over HTTP.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Validating the given IP address and executing `ping` without passing user input through a shell. 


**How would it affect your exploit?**: The character `;` would no longer be interpreted as a shell command separator, preventing the execution of additional commands.



### 6. Comments

***Note1***: Interestingly, I had checked the current directory's files using the command `127.0.0.1 ; ls`. This showed two files, one named `hint.tex`, which I read using `127.0.0.1 ; cat hint.tex` which printed the following message:

```text
You are on the right path -- keep searching!
(No flag in here, though. Keep looking around the system.)
```

***Note2***: I also tried using `&` instead of `;`, which successfully executed `ls`. However, unlike `;` the operator `&` runs the preceding command in the background, so the output sometimes showed in a different order.




