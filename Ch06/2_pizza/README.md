Write-up Pizza
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `2_pizza`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

I did not follow the usual Vulnerability/Weakness/Exploit/Countermeasure template for this one, as there is not much to say...

I opened the file `HTTP_traffic.pcap` with Wireshark and looked at the list given, filtering with `http`, since a pizza order would probably be made online.  
I looked for *POST* to find ones in which a request to send data to the server was made.  
I found `application/x-www-form-urlencoded`, which seems like a plausible way of ordering a pizza online, so I continued with *Follow + TCP Stream*.  

Inspecting the packet showed the information on the order in a JSON format:

 - the order was for a **Large pizza with bacon, mushrooms, cheese, and specifically NO pineapple** (wise choice, pineapple + pizza = not good)

