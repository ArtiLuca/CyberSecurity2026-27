Write-up Photo Album
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `04_photo_album`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`


Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{traversing_directories_like_a_pro}`


### 2. Vulnerability

**Name**: Path Traversal & Arbitrary File Read

**Description**: The image viewer allows users to read files outside the given collection by supplying arbitrary file paths in the `file` URL parameter of the `/view?file=` endpoint. 

**How did you identify it?**: Navigating to the address `http://127.0.0.1:8100/` displays an image viewer **My Photo Album**, with three hyperlinks to viewable images. 

Inspecting *Network*, I found a *GET* request containing in its *response header*: `Server: Werkzeug/3.1.9 Python/3.11.18`, hinting at *Python* being used. 

Since the challenge states that the viewer can read files for me, this made the path `/view` the most likely candidate for finding the flag file. Viewing the provided images always brought me to the same endpoint `/view?file=<filename>.jpg`. This gave me the idea of modifying the endpoint `/view?file=` with other potential filenames directly accessible by the viewer.


### 3. Weakness

**Description**: The application does not restrict the user-controlled `file` URL parameter to the intended image directory. This allows users to supply **absolute file paths** in the URL parameter to read/inspect files outside the intended scope of the application.


### 4. Exploit

**Name**: Arbitrary File Read via Absolute Path

**Description**: I manipulated the `file` URL parameter to test whether the viewer could read files outside its intended image directory.

**How does it work? (Cause/Effect)**: Clicking on the first image redirected me to `http://127.0.0.1:8100/view?file=kitty.jpg`. 

As a test, I tried changing the endpoint to `flag.jpg`, but that did not work. Changing the endpoints to either `spritz.jpg` or `flag.txt`, however, displayed a massive Campari bottle, probably just as a joke (I doubt the flag is `SPRITZ{campari}`...). 

In particular, I noticed that I had used the **relative path** when viewing `http://127.0.0.1:8100/view?file=flag.txt`. Changing this so that it used the **absolute path** instead, `http://127.0.0.1:8100/view?file=/flag.txt`, worked. Inspecting the *Network* revealed a *GET* request with status *200 OK* and within it *response body* I found a suspicious *Base64-encoded* value in the image's source data:

```html
<img alt="/flag.txt" src="data:image/jpeg;base64,U1BSSVRae3RyYXZlcnNpbmdfZGlyZWN0b3JpZXNfbGlrZV9hX3Byb30K">
```

Decoding this directly in the shell using `echo U1BSSVRae3RyYXZlcnNpbmdfZGlyZWN0b3JpZXNfbGlrZV9hX3Byb30K | base64 -d` revealed the flag.


### 5. Countermeasures

**Name and briefly describe one Countermeasure**: Restricting the `file` URL parameter to a strict list of permitted image filenames instead of accepting arbitrary filesystem paths.

**How would it affect your exploit?**: The application would reject `/flag.txt` because it would not be in the list of permitted files that may be read by the image viewer.



### 6. Comments

-/-


