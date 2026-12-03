# Challenge

A public guestbook. The page admin is known to regularly read all comments and occasionally respond.
Too bad that 8 years ago, he messed with your Minecraft server and deleted everything. Now it is finally time to show him and his half-baked security mechanisms what persistence means. If you only had access to his admin account...

For this challenge, you have special access to:
* Your "attack" server. <http://127.0.0.1:8106/exfil>.
  It is just a simple HTTP server that monitors all incoming HTTP requests on <http://127.0.0.1:8106/exfil> and convenniently lists them for you, when you access the admin panel <http://127.0.0.1:8106/c2>. Nothing fancy.
  (These are yours, not your target.)
* For convenience, you can reset the exercise <http://127.0.0.1:8106/clear>


# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_guestbook.tar` to import and then `docker run --rm -p 8106:80 --name cpp2026_guestbook cpp2026_guestbook:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8106/>


## Clean-up
After you are done, you may clean up using `docker rm -f cpp2026_guestbook && docker rmi cpp2026_guestbook:1.0`


## Instructions for Teaching Staff

`docker build -t cpp2026_guestbook:1.0 .` to build the image. (Beware the dot `.` at the end to indicate the folder with the dockerfile)

Optionally, test via `docker run --rm -p 8106:80 cpp2026_guestbook:1.0`

Export via `docker save -o cpp2026_guestbook.tar cpp2026_guestbook:1.0` and distribute file `cpp2026_guestbook.tar`.


---

# Note

Do not access the __webapp__ folder directly.
