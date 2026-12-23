# Architecture and Docker layout

Type: grilling
Status: resolved
Blocked by: none

## Question

How is the solution laid out (one ASP.NET API plus one Angular app, or more)? Which Docker services run (API, Angular, PostgreSQL), and how does the frontend reach the API? How is the database schema managed (EF Core migrations run at startup, or by hand)? What does "run it at the club" look like: one laptop with `docker compose up`?

## Answer

Everything is dockerized. The ASP.NET backend is a container that serves the Angular frontend and exposes the API the frontend reads its data from. PostgreSQL runs in its own container. The database schema is managed by Entity Framework migrations.

- Everything runs in Docker.
- One ASP.NET container serves the Angular frontend and the API the frontend reads its data from.
- PostgreSQL runs in its own container.
- The database schema is managed with Entity Framework migrations.

- The club runs it with `docker compose up`, then opens it on localhost.
- Later, the same containers will run on an AWS EC2 instance. That move is out of scope for this map.
