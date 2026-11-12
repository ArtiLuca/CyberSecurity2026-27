Write-up Remote Multimedia Controller
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `4_remote_multimedia_controller`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `INSA{TCP_s0ck3t_4n4lys1s_c4n_b3_fun!}`

I did not follow the usual Vulnerability/Weakness/Exploit/Countermeasure template for this one as there is not too much to say...

The description hints at a something happening to the multimedia player and it being turned off for a good amount of time as well as having to peel multiple *layers=*, which made me thing of *Base64* encoding.  
Another hint specifies the flag format being `INSA{...}`.

I opened the file `remote-media-controler.pcap` and inspected the list of packets, and noticed that there was a large gap in time (relative to the other timestamps) between the packets 48 and 49:  
 
 packet 48: `48	0.050331	127.0.0.1	127.0.0.1	TCP	152	47086 → 7979 [PSH, ACK] Seq=5 Ack=257 Win=44800 Len=86 TSval=38083 TSecr=38083`  
 packet 49: `49	0.092681	127.0.0.1	127.0.0.1	TCP	66	7979 → 47086 [ACK] Seq=257 Ack=91 Win=43776 Len=0 TSval=38094 TSecr=38083`

I continued by following the **TCP Stream** before the temporal gap (packet 48) and found what appeared to be a *Base64* encoded message:

`Vmxkd1NrNVhVbk5qUlZKU1ltdGFjRlJYZEhOaWJFNVhWR3RPV0dKVmJEWldiR1JyV1ZkS1ZXRXphRnBpVkVaVFYycEtVMU5IUmtobFJYQlRUVmhDTmxZeFdtdGhhelZ5WWtWYWFWSlViRmRVVlZaYVRURmFjbFpyT1ZaV2JXUTJWa1pvYTFkck1YVlVhbHBoVWxack1GUlZaRXRqVmxaMVZHMTRXRkpVUlRCWFdIQkdUbGRHY2s1VmFFOVdNWEJoV1Zkek1XSldaSFJPVm1SclZsZDRXbFJWVm5wUVVUMDk=`

I decoded using shell with `echo <base64 layer> | base64 -d`, which revealed another *Base64* encoded message.  
I continued *peeling off* layers (5 in total) for each successive *Base64* mesaage. 

Decoding the last layer yielded `Good job ! You found the flag: INSA{TCP_s0ck3t_4n4lys1s_c4n_b3_fun!}`, with the flag matching the format given in the initial description.

