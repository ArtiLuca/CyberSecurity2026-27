# Docker Commands

## Setup
With docker installed, open your terminal and run `docker load -i cpp2026_too_fast.tar` to import and then the `docker run --rm -p 8095:80 cpp2026_too_fast:1.0` to start the container.

Beware that, to make this work **on Windows, you need to have WSL2 installed**. Docker uses WSL2 for linux-based guests on Windows, if you are using the VM, this should work just fine.

## Connect

Open your web browser and navigate to <http://127.0.0.1:8095/>



# Note

Do not access the __webapp__ folder directly.