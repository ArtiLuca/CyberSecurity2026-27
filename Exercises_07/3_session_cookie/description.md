# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_session_cookie.tar` to import and then the `docker run --rm -p 8093:80 cpp2026_session_cookie:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8093/>


## Clean-up
After you are done, you may clean up using `docker rm -f cpp2026_session_cookie && docker rmi cpp2026_session_cookie:1.0`


## Instructions for Teaching Staff

`docker build -t cpp2026_session_cookie:1.0 ` to build the image. (Beware the dot `.` at the end to indicate the folder with the dockerfile)

Optionally, test via`docker run --rm -p 8093:80 cpp2026_session_cookie:1.0`

Export via `docker save -o cpp2026_session_cookie.tar cpp2026_session_cookie:1.0` and distribute file `cpp2026_session_cookie.tar`.


---

# OLD

docker build -t cpp/docker-base-hello-world .
docker run -d -p "127.0.0.1:8093:80" --name "docker-base-hello-world" "cpp/docker-base-hello-world"
docker stop docker-base-hello-world
docker rmi docker-base-hello-world



# Note

Do not access the __webapp__ folder directly.