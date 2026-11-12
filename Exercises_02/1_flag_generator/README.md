Write-up CH2 EX1
=============================

Organisational 
--------------

### 0a. Name

**Name**: `Luca Artinian`

### 0b. Student ID

**Student ID**: `2052772`

### 0c. Exercise

**Exercise**: `CH2 E1`

### 0d. Permission
Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)

**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{Flags_can_be_cryptic_x8664_Win11_Flags_pypass314_docWARN0_virt011}`


### 2. Vulnerability
-/-

### 3. Weakness
-/-

### 4. Exploit
-/-

### 5. Countermeasures
-/-

### 6. Comments
I do not have much experience programming in Python, so I decided to examine the script from this first exercise more closely.
I mainly program in C++, so some of the Python syntax was initially unfamiliar to me. Since we will be using Python, I used this first exercise as an opportunity to understand the script by mapping its structure to concepts I already knew from C++, rather than learning the syntax completely from scratch.

The line `if __name__ == "__main__":` seems to act as `int main()` in C++ would. After successfully prompting the user, the script calls `detect_system()` followed by `print_flag()`.

The call to `detect_system()` acts mainly as a *wrapper*. It calls several smaller functions that detect information about the current system: CPU architecture, OS, Python version, Docker availability, VirtualBox availability, and hardware virtualization support.
 The results are stored and later used by `print_flag()`.  

For my system: 

 - `x8664` as the architecture detected  
 - `Win11` is the operating system 
 - `pypass314` is the Python version, and the fact it passed a minimum version check
 - `docWARN0` indicates no Docker was detected
 - `virt011` indicates info on virtualization using the last three digits as boolean flags. For me, `011` or `False, True, True` means that VirtualBox is not installed, virtualization  is supported and hardware virtualization is enabled.  

This specific exercise did not require such an in-depth write-up, but it acted as a useful learning tool for translating my C++ knowledge into the corresponding or similar Python concepts used. 

*Note for myself*: The main Python-specific syntax that is still relatively new to me is the more compact way strings and sequences are manipulated, for example slicing, `.split()`, `.join()`, `.replace()`, and searching within strings.
 


