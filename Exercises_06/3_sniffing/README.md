Write-up Sniffing
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `3_sniffing`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `flag{help-me-obiwan}`

**Potential attacker IP**: `192.168.0.13`  
**Successful access**: `22 February 2018, 23:08:36 GMT` (server response time)

### 2. Vulnerability

**Name**: Credentials exposed through unencrypted HTTP Basic Authentication

**Description**:  
The server uses HTTP Basic authentication over an unencrypted connection, allowing anyone inspecting the network traffic to recover the transmitted credentials.

**How did you identify it?**:  
I filtered the packets using Wireshark's `http` filter, revealing a suspicious server response: `HTTP/1.1 401 Unauthorized  (text/html)`.  
Following the *TCP Stream* revealed the *Authorization: Basic* header used by the attacker.

### 3. Weakness

**Description**:  
*HTTP Basic Authentication* uses *Base64* encoding to represent the login credentials.  
Since **encoding** is not **encryption**, anyone that can inspect the unencrypted HTTP traffic can decode the username and password.


### 4. Exploit

**Name**: HTTP Basic Credential Extraction

**Description**:  
I followed the **TCP Stream** containing the HTTP authentication exchange and decoded the Basic HTTP Credentials found.

**How does it work? (Cause/Effect)**:  
This revealed the *Authorization* used by the attacker: `Authorization: Basic YmFzaE5pbmphOmZsYWd7aGVscC1tZS1vYml3YW59`  
I then decoded the *Base64* value in shell using `echo 'YmFzaE5pbmphOmZsYWd7aGVscC1tZS1vYml3YW59' | base64 -d` revealing the username and password of the attacker:

`bashNinja:flag{help-me-obiwan}`  

The fact that the same **TCP Stream** contains the server's response `HTTP/1.1 200 OK`, followed by the message *Welcome young jedi*, further confirms that the server accepted the credentials.

### 5. Countermeasures

**Name and briefly describe one Countermeasure**:  
Using **HTTPS/TLS** to encrypt HTTP communication, including the authentication headers.

**How would it affect your exploit?**:  
An attacker capturing network traffic can no longer directly reand and decode the authentification credentials.


### 6. Comments

I later discovered that Wireshark has the filter `http.authbasic` that directly displays packets containing HTTP Basic authentification information.