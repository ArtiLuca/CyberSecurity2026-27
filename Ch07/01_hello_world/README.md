Write-up Hello World
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `01_hello_world`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

As this seems to be an introductory exercise, I only displayed the flag and briefly took some notes in the Comment section.

### 1. Flag

**Flag**: `SPRITZ{that_was_way_too_easy_for_me}`


### 2. Vulnerability

-/-

### 3. Weakness

-/-

### 4. Exploit

-/-


### 5. Countermeasures

-/-


### 6. Comments

This was mostly a setup/test exercise. Following the instructions, with docker running: 

 - Imported docker with given file: `docker load -i cpp2026_hello_world.tar`
 - Started the container with `docker run --rm -p 8091:80 cpp2026_hello_world:1.0`
 - Opened browser with given address: *http://127.0.0.1:8091/*

Navigating to the provided IP address displayed the flag.