Write-up Pets Wiki
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `06_pets_wiki`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{reading_the_source_code}`


### 2. Vulnerability

**Name**: Arbitrary Local File Read

**Description**: Users can manipulate the URL `file` parameter in order to read local files outside of the application's intended scope.  

**How did you identify it?**: Navigating to the address `http://127.0.0.1:8107/` and inspecting the *Network* tab, I found the following in the response header of a *GET* request:

```text
Server: Apache/2.4.69 (Debian)
X-Powered-By: PHP/8.2.35
```

This hinted at *PHP* being used in the backend. The webpage shows four links, which all brought me to the same endpoint `?file=..`. In particular, clicking on a hyperlink would also display the text content of the file on the webpage, making me think that the `file` parameter was being used to read the local files stored on the server. For example, clicking the **cat** entry redirected me to `http://127.0.0.1:8107/?file=cat` and also displayed the following text on the webpage:

```text
cat

The domestic cat (Felis catus) is a small, typically furry, carnivorous mammal. Cats are known for purring, napping 16 hours a day, and ignoring you on command.
```

In particular, the initial *cat* seemed to be the name of the file, since navigating, for example, to the endpoint `?file=/////` would show the `/////` as the title but with no text below it. This suggested that the parameter might be used to locate files on the server, although the displayed title alone did not prove that a file was actually read.


### 3. Weakness

**Description**: The `?file=` parameter is read with `file_get_contents()` and printed, with no path check. Also, the application does not restrict filenames to the intended pet articles, allowing *arbitrary local files*, including `index.php`, to be read.


### 4. Exploit

**Name**: Local File Read

**Description**: The challenge states:

```text
A tiny pet encyclopedia loads each article by file name. Can you get it to show you something other than an animal? The flag is somewhere you can read if you ask for the right file.
```

The webpage shows a **Pet Wiki** with four examples given. After realising how the `file` parameter was being used to read local files, I ran a random test by using the endpoint `?file=flag`. This did not work, but it did reveal a very useful hint:

```text
👀 No flag file here — but good instinct, you're on the right track. The flag is hiding in plain sight on this very page.
```

Inspecting the source code with *CTRL+U* did not reveal much; however, I then remembered that *PHP* was being used by the server in the backend. I decided to try and read the file `index.php` to see if anything was actually "hidden in plain sight".

**How does it work? (Cause/Effect)**: Normally, requesting `/index.php` causes the server to execute the *PHP* code and return the generated HTML. However, the application's `?file=` parameter uses `file_get_contents()` to read the specified file as text rather than execute it. Therefore, requesting `?file=index.php` revealed the *PHP source code*, including the comment containing the flag.

### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Use an allowlist of permitted filenames. The `file` parameter should only accept predefined article names ( *cat, dog, hamster, crocodile* ) mapped to their corresponding files, rather than arbitrary filenames supplied by users.

**How would it affect your exploit?**: The application would reject `?file=index.php` because `index.php` is not in the allowlist, preventing the attacker from reading the application's source code and obtaining the flag

### 6. Comments

Navigating to the address `http://127.0.0.1:8107/?file=index.php` displayed the following (only showing relevant portion):

```php
<?php // SOLUTION: the ?file= parameter is read with file_get_contents() and printed, with no path check -> arbitrary local file read. The flag is hard-coded in this file's own source, so read the source with ?file=index.php .
// FLAG: SPRITZ{reading_the_source_code}
$articles = array('cat', 'dog', 'hamster', 'crocodile');
$file = isset($_GET['file']) ? $_GET['file'] : '';
?>
```
