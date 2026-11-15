# Challenge

A _very_ secure login.

# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_login_check.tar` to import and then the `docker run --rm -p 8093:80 --name cpp2026_login_check cpp2026_login_check:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8093/>


## Clean-up
After you are done, you may clean up using `docker rm -f cpp2026_login_check && docker rmi cpp2026_login_check:1.0`


## Instructions for Teaching Staff

`docker build -t cpp2026_login_check:1.0 .` to build the image. (Beware the dot `.` at the end to indicate the folder with the dockerfile)

Optionally, test via `docker run --rm -p 8093:80 cpp2026_login_check:1.0`

Export via `docker save -o cpp2026_login_check.tar cpp2026_login_check:1.0` and distribute file `cpp2026_login_check.tar`.


---

# Note

Do not access the __webapp__ folder directly.
