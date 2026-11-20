# Challenge

An admin login checks the hash of a password. You do not know the admin's password... but the language used might compare hashes in a surprising way.

# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_magic_hash.tar` to import and then `docker run --rm -p 8098:80 --name cpp2026_magic_hash cpp2026_magic_hash:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8098/>


## Clean-up
After you are done, you may clean up using `docker rm -f cpp2026_magic_hash && docker rmi cpp2026_magic_hash:1.0`


## Instructions for Teaching Staff

`docker build -t cpp2026_magic_hash:1.0 .` to build the image. (Beware the dot `.` at the end to indicate the folder with the dockerfile)

Optionally, test via `docker run --rm -p 8098:80 cpp2026_magic_hash:1.0`

Export via `docker save -o cpp2026_magic_hash.tar cpp2026_magic_hash:1.0` and distribute file `cpp2026_magic_hash.tar`.


---

# Note

Do not access the __webapp__ folder directly.
