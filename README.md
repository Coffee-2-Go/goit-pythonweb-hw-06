# Tier 2. Module 6 - Fullstack Web Development with Python

## Topic 6. Homework - Advanced SQLAlchemy and database schema migration capabilities

### Description

Implementation of a database whose schema contains:

- Students table;
- Groups table;
- Teachers table;
- Subjects table with an indication of the teacher who teaches the subject;
- A table where each student has grades for subjects with an indication of when the grade was received;

In this homework, the `postgres` database is used.

### Instructions

Python >=3.14 and Poetry >= 2.3 are required to run the code.

1. Clone The Repo

```bash
git clone https://github.com/Coffee-2-Go/goit-pythonweb-hw-06.git
cd goit-pythonweb-hw-06
```

2. Install Dependencies

```bash
poetry install
```

This creates a Poetry-managed virtual environment and installs dependencies from `poetry.lock`.

3. Configure Environment Variables

Create a local `.env` file from `.env.example` and fill in your own values:

```bash
cp .env.example .env
```

4. Start PostgreSQL

Using Docker Compose:

```bash
docker compose up -d
```

And check that the container is running:

```bash
docker compose ps
```

Or you can run a container with the database directly:

```bash
docker run --name some-postgres -p 5432:5432 --env-file .env -d postgres:17
```

Instead of `some-postgres`, choose your container name. The database name, user, and password are read from `.env`.

5. Run Migrations

```bash
poetry run alembic upgrade head
```

This creates random groups, teachers, subjects, students, and grades using Faker.

And check the current migration head:

```bash
poetry run alembic current
```

6. Populate The Database

```bash
poetry run python -m database.seed
```

7. Execute Queries

```bash
poetry run python -m database.my_select
```

8. Stop the container and remove the Postgres volume

```bash
docker compose down -v
```

### Technical task

#### First step

Implement your **SQLAlchemy** models, for the tables:

- Students table;
- Groups table;
- Teachers table;
- Subjects table with an indication of the teacher who teaches the subject;
- A table where each student has grades in subjects with an indication of when the grade was received;

#### Second step

Use `alembic` to create migrations in the database.

#### Third step

Write a `seed.py` script and fill the resulting database with random data (~30-50 students, 3 groups, 5-8 subjects, 3-5 teachers, up to 20 grades for each student in all subjects). Use the `Faker` package to fill it. When filling, we use the **SQLAlchemy** session mechanism.

#### Fourth step

Make the following selections from the resulting database:

1. Find the 5 students with the highest average score in all subjects.
2. Find the student with the highest average score in a particular subject.
3. Find the average score in groups in a particular subject.
4. Find the average score in the stream (across the entire grade table).
5. Find which courses a particular teacher teaches.
6. Find a list of students in a specific group.
7. Find the grades of students in a specific group in a specific subject.
8. Find the average grade that a specific teacher gives in their subjects.
9. Find a list of courses that a specific student attends.
10. List of courses that a specific teacher teaches to a specific student.

For queries, create a separate file `my_select.py`, which will contain `10` functions from `select_1` to `select_10`. For queries, we use the SQLAlchemy session mechanism.
