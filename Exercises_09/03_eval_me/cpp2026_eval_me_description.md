# Challenge

A tiny calculator evaluates the arithmetic expression you type. What else could it be made to evaluate? The flag is a file on the server.

# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_eval_me.tar` to import and then `docker run --rm -p 8099:80 --name cpp2026_eval_me cpp2026_eval_me:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8099/>


## Clean-up
After you are done, you may clean up using `docker rm -f cpp2026_eval_me && docker rmi cpp2026_eval_me:1.0`


## Instructions for Teaching Staff

`docker build -t cpp2026_eval_me:1.0 .` to build the image. (Beware the dot `.` at the end to indicate the folder with the dockerfile)

Optionally, test via `docker run --rm -p 8099:80 cpp2026_eval_me:1.0`

Export via `docker save -o cpp2026_eval_me.tar cpp2026_eval_me:1.0` and distribute file `cpp2026_eval_me.tar`.


---

# Note

Do not access the __webapp__ folder directly.
