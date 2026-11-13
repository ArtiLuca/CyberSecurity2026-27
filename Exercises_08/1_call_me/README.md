Write-up Call Me
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `01_call_me`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`

Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{console_is_your_friend}`


### 2. Vulnerability

-/-


### 3. Weakness

-/-


### 4. Exploit

**Name**: Console Function call

**Description**: Navigating to the given address displays the text:

```text
Welcome!
There is nothing on this page. No buttons, no forms. Move along.
```

Inspecting in *Developer Tools -> Network* I found a document `127.0.0.1` containing within its *HTML Response body* a JavaScript function named `get_flag()` which is defined inside a *script* element in the HTML response body:

```html
<body>
  <h1>Welcome!</h1>
  <p>There is nothing on this page. No buttons, no forms. Move along.</p>
  <p id="out"></p>

  <script>
    // TODO: hook this up to a button before launch
    function get_flag() {
      fetch("/api/flag", { method: "POST" })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          document.getElementById("out").innerHTML = data.flag;
        });
    }
  </script>
</body>
```

The *HTML body* already defines an empty paragraph on which to display the flag. However, the function `get_flag()` is never called, so the paragraph remains empty and shows as being blank on the webpage. 

I opened *Developer Tools -> Console* and entered `get_flag()`, which displayed the flag on the page.

**How does it work? (Cause/Effect)**: Calling `get_flag()` sends a *POST* request to `/api/flag`, retrieves the JSON response, and inserts `data.flag` into the previously empty paragraph (`id="out"`).

### 5. Countermeasures

-/-


### 6. Comments

Initially, I thought about directly editing the HTML, but the changes would not persist when reloading the pages. Then I thought about the Lecture slides and how we can call functions (defined by us or already defined) directly in the *Console*. Before the sudden *aha* moment of the *Console*, I had thought about adding a button in the HTML code myself.

Looking back at the slides, I found that I can create a button by first adding it to the HTML body, and then connecting (*hooking up*) it inside the existing script (like the TODO). 

For example, modifying the existing *HTML body* as shown below, where I only show the relevant changes:

```html
<body>  

  <!-- add a button for displaying flag  -->
  <button id="flagbutton">Get flag!</button>
  
  <script>
    // select button from DOM by its unique id
    var b = document.getElementById("flagbutton");
    // attach event listener to button that fetches flag when clicked
    b.addEventListener("click", get_flag);
  
  function get_flag() {
      // ...
    }
  </script>
</body>
```

However, this was only useful for my own review. The easiest way is to simply call `get_flag()` directly in the console. 





