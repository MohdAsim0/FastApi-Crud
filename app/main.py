from random import randrange
from typing import Optional
from fastapi import FastAPI, status
from pydantic import BaseModel
import psycopg2

app = FastAPI()

# Connect to an existing database
with psycopg2.connect("dbname=bookstore user=postgres password=asimkhan") as conn:

    # Open a cursor to perform database operations
    with conn.cursor() as cur:

        # Execute a command: this creates a new table
        cur.execute("""
            CREATE TABLE test (
                id serial PRIMARY KEY,
                num integer,
                data text)
            """)

        # Pass data to fill a query placeholders and let Psycopg perform
        # the correct conversion (no SQL injections!)
        cur.execute(
            "INSERT INTO test (num, data) VALUES (%s, %s)",
            (100, "abc'def"))

        # Query the database and obtain data as Python objects.
        cur.execute("SELECT * FROM test")
        print(cur.fetchone())
        # will print (1, 100, "abc'def")

        # You can use `cur.executemany()` to perform an operation in batch
        cur.executemany(
            "INSERT INTO test (num) values (%s)",
            [(33,), (66,), (99,)])

        # You can use `cur.fetchmany()`, `cur.fetchall()` to return a list
        # of several records, or even iterate on the cursor
        cur.execute("SELECT id, num FROM test order by num")
        for record in cur:
            print(record)

        # Make the changes to the database persistent
        conn.commit()


class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None


posts_storage = [
    {
        "id": 1,
        "title": "Beautiful Sunset at the Beach",
        "content": "Amazing sunset captured during my vacation in Goa. The colors were absolutely breathtaking!",
        "published": True,
        "rating": 5
    },
    {
        "id": 2,
        "title": "My New Recipe: Pasta Carbonara",
        "content": "Traditional Italian pasta carbonara recipe with a twist. Perfect for dinner parties.",
        "published": True,
        "rating": 4
    },
    {
        "id": 3,
        "title": "Weekend Mountain Trek",
        "content": "Incredible experience trekking through the Western Ghats. Challenging but rewarding hike.",
        "published": False,
        "rating": None
    },
    {
        "id": 4,
        "title": "Street Art in the City",
        "content": "Discovered some amazing street art murals in the old city area. Each piece tells a story.",
        "published": True,
        "rating": 3
    },
    {
        "id": 5,
        "title": "Morning Coffee Routine",
        "content": "My daily coffee ritual that helps me start the day right. Simple but effective.",
        "published": True,
        "rating": None
    }
]


@app.get("/", status_code=status.HTTP_200_OK)
async def entry_point():
    return [{"data": "welcome to my learning 14-08-2025"},  {"data": "kya bakaiti hai"}]


@app.post('/posts', status_code=status.HTTP_201_CREATED)
def create_posts(post: Post):
    post_dict = post.model_dump()
    post_dict['id'] = randrange(0, 10000)
    posts_storage.append(post_dict)
    return {"post": post_dict}


@app.get('/posts')
def get_posts():
    return posts_storage


@app.put("/posts/{id}")
async def update_post(id: int, post: Post):
    return {}
