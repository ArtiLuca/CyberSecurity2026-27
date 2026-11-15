Write-up Shy Button
=============================

Organisational 
--------------


**Name**: `Luca Artinian`  
**Student ID**: `2052772`  
**Exercise**: `03_shy_button`

Do we have permission to share and discuss (an anonymized version of) your write-up? (Yes/No)  
**Permission granted**: `Yes`



Write-up
--------

### 1. Flag

**Flag**: `SPRITZ{buttons_are_just_html}`


### 2. Vulnerability

-/-


### 3. Weakness

-/-



### 4. Exploit

**Name**: Skipping the Button & Using Console Directly

**Description**: Navigating to the given address shows the text **Click to get your flag!** and a *Get flag* button. However, hovering over the button shades it out and displays the text *Too slow*.

Inspecting the page's source code with *CTRL+U* I found the following JavaScript function:

```js
// The button is shy: as soon as you approach it (mouse or keyboard), it gives up.
    function shy() {
      btn.disabled = true;
      btn.innerText = "Too slow!";
    }
```

I used *Developer Tools -> Inspector* and tried disabling various **events** related to the button, such as `mouseenter`, `focus` or `click` but all of them seemed to not work. Then I noticed that opening the *event* `click` in *Debugger* and jumping to its *Source* displayed:

```js
btn.addEventListener("click", function () {
      claim(String.fromCharCode(68, 65, 74, 69));
    });
```

I then realized that this is what is called after the button is supposedely clicked, so I can skip the button entirely by simply calling it directly from the *Console*.

**How does it work? (Cause/Effect)**: The `shy()` function disables the button when approached, but the `claim()` function can still be called directly from *Developer Tools -> Console*. Calling `claim(String.fromCharCode(68, 65, 74, 69))` bypassed the button entirely and revealed the flag.

Interestingly, the *ASCII character codes* correspond to `DAJE`, so I could have also probably called the function `claim("DAJE")` to reveal the flag (I did not test this theory).


### 5. Countermeasures

-/-


### 6. Comments

***Note***: I noticed the professor uses Firefox in his slides, so I decided to try it out for this challenge, also because it seems to have some features not immediately apparent in Chrome. For example, the ability to enable/disable a specific event using *Inspector*, which proved to be very useful for this particular exercise.

Maybe Chrome has a way to do this via *Event Listeners* but I have not verified.

