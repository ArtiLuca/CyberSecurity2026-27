# Library Catalog

## Context

Welcome to the University Library's new digital catalog system! Our librarians have been working hard to digitize our entire collection, making it easier for students and faculty to find the books they need.

The library's search feature allows anybody to quickly look up books by searching through titles, authors, and categories. Behind the scenes, the system uses a database with a `books` table that stores all our catalog information including columns for `title`, `author`, `isbn`, `year`, and `category`, allowing for super fast keyword search.

The system was built by a student intern last summer who was really enthusiastic about getting the search functionality working quickly. In the public documentation of the nnew system, the intern mentioned that the database also contains a `users` table with `username` and `password` columns to manage administrative access to the system. Because the current librarians rarely ever use that feature, the option to login was removed from the web page, but maybe the data is still there...?

Interestingly, you heared one of the new cybersecurity students mentioning that they looked into the source code of the web page and that they only found **a reference to some todo notes file**, probably some leftovers from the development phase. They also said that they haven't had any time to look at the backend just yet.

The librarians noticed that sometimes, when users search for book titles with special characters (e.g., quotes or dashes), the system behaves a bit odd, occasionally showing errors. The head librarian brushed it off, saying "students spend way too much time in front of their computers anyway."

If you're the curious type who likes to understand how systems really work, feel free to explore the search functionality thoroughly. Sometimes the most interesting information is found in unexpected places...



## Rules
IN THIS CHALLENGE YOU CANNOT LOOK AT THE webapp FOLDER!

In order to get the points of this challenge, you need to provide a
detailed description of the procedure that you used to get the flag.
Otherwise we account for the flag as read by the web application folder itself.

## Deployment

Load image:
`docker load -i ./cpp2026_library-catalog.tar`

Run container:
`docker run --rm -p 8091:5000 cpp2026_library-catalog:1.0`

Cleanup:
After you are done, you may clean up using `docker rm -f cpp2026_library-catalog && docker rmi cpp2026_library-catalog:1.0`

### Old

```bash
# Build the container
docker build --network=host -t cpp/librarycatalog .

# Start the container (first time)
docker run -d -p "127.0.0.1:8080:5000" --name "librarycatalog" "cpp/librarycatalog"

# Start the container (after first run)
docker start librarycatalog

# Stop the container
docker stop librarycatalog

# Remove the container
docker rm librarycatalog
```
