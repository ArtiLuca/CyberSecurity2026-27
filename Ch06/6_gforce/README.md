Write-up gforce
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `6_gforce`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `INSA{c1807a0b6d7713274d7bf3c6477562ac47570e452f77b7d202b81e149172d6a7}`

I did not follow the usual Vulnerability/Weakness/Exploit/Countermeasure template for this one as there is not too much to say...

The description hints at the flag format being INSA{...} and that the attacker would be `0xdeadbeef` before finishing the work. 

At first I thought this was a hint towards *hex* values, but I also thought of being *dead meat* (meaning caught red-handed).  
I searched online for other meanings. Apparently, it has a specific meaning in CS about a program crashing or ending abruptly.

I opened the file `exfil.pcap` in Wireshark and followed any packet's **TCP Stream** in order to view the entire conversation between the server and the attacker.

 - Viewing the entire conversation in UTF-8 showed everything as encrypted except for the very last part of the conversation (when it abruptly ended/crashed).
 - I found the *Base64* encoded message: `SU5TQXtjMTgwN2EwYjZkNzcxMzI3NGQ3YmYzYzY0Nzc1NjJhYzQ3NTcwZTQ1MmY3N2I3ZDIwMmI4MWUxNDkxNzJkNmE3fQ==`

Decoding this in the shell with `echo SU5TQXtjMTgwN2EwYjZkNzcxMzI3NGQ3YmYzYzY0Nzc1NjJhYzQ3NTcwZTQ1MmY3N2I3ZDIwMmI4MWUxNDkxNzJkNmE3fQ== | base64 -d` gave me the flag: `INSA{c1807a0b6d7713274d7bf3c6477562ac47570e452f77b7d202b81e149172d6a7}`.
