Write-up Log Viewer
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `07_log_viewer`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{traversal_all_the_way_up}`


### 2. Vulnerability

**Name**: Path Traversal & Arbitrary File Read

**Description**: The server allows users to *break out* of the intended `logs/` directory by modifying the URL `file` parameter. 

**How did you identify it?**: Inspecting the *Network* revealed a *GET* request that hinted at the use of *PHP* on the backend. Navigating to any of the three pre-provided logs brought me to the `?file=` endpoint as in the previous exercise, so I tried a similar approach by navigating to `http://127.0.0.1:8108/?file=index.php`, providing the following hint:


```text
🚧 index.php lives outside the logs/ folder, so you can't reach it from here. But why stop at logs/? Keep climbing with ../ ⛑
```  

Following the hint, I climbed out of the current directory (`logs/`) by changing the endpoint to `../index.php`. This showed me the *PHP source code*, as well as confirmation on the path traversal vulnerability.  


### 3. Weakness
Describe the underlying weakness, i.e., why the vulerability exists.

**Description**: The server concatenates the user-controlled `file` parameter onto the `logs/` directory and reads the resulting path using *PHP's* `file_get_contents()`, without validating if the requested filename is within the application's intended scope. This allows users to use `../` to access files outside of `logs/`.


### 4. Exploit

**Name**: Path Traversal & Arbitrary File Read

**Description**: Navigating to `http://127.0.0.1:8108/` shows a **Log Viewer** along three example logs. After identifying *PHP* as the backend language and successfully accessing the *PHP source code*, I found the following hint:

```php
<?php // SOLUTION: the ?file= parameter is concatenated onto "logs/" and read with no path check -> path traversal. Climb out of logs/ to a world-readable system file: ?file=../../../../../../etc/passwd . The flag is planted there as a fake account.
$logs = array('access.log', 'error.log', 'app.log');
$file = isset($_GET['file']) ? $_GET['file'] : '';
?>
```

**How does it work? (Cause/Effect)**: Using `?file=../index.php` leads to *PHP* constructing `logs/../index.php`, which is then resolved by the filesystem to `index.php`. In other words, using `../` allowed me to move to the parent directory of `logs/` allowing me to read `index.php`. 

The *PHP source code* confirmed the vulnerability and suggested repeating `../` to reach `/etc/passwd`.

Navigating to the address `http://127.0.0.1:8108/?file=../../../../../../etc/passwd` displays the contents of the `passwd` file, with the last entry `spritz` containing the flag.


### 5. Countermeasures
Name one possible counter measure and briefly describe how it works and how it would affect your exploit.

**Name and briefly describe one Countermeasure**: Use an allowlist of permitted filenames. The `file` parameter should only accept the predefined log files (`access.log, error.log, app.log`), mapped to their corresponding files within the `logs/` directory.

**How would it affect your exploit?**: Requests containing filenames outside the allowlist, such as `../index.php` or `../../../../../../etc/passwd`, would be rejected. This would prevent attackers from escaping the `logs/` directory and reading unauthorized files.


### 6. Comments

-/-