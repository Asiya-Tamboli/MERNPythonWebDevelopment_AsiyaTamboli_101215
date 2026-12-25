import asyncio
import time

print("--------------------Q1-------------------")

import time

def get_courses():
    print("Fetching courses...")
    time.sleep(3)
    return ["Python", "ReactJS", "MySQL"]

print("Application started")
courses = get_courses()
print(courses)
print("Application completed")

print("--------------------Q2-------------------")

import asyncio

async def get_faculty():
    print("Fetching faculty information...")
    await asyncio.sleep(3)
    return ["Amit", "Rahul", "Sneha"]

async def main():
    faculty = await get_faculty()
    print(faculty)

asyncio.run(main())


print("--------------------Q3-------------------")


import asyncio
import time

async def get_courses():
    await asyncio.sleep(3)
    return ["Python", "ReactJS", "MySQL"]

async def get_faculty():
    await asyncio.sleep(2)
    return ["Amit", "Rahul", "Sneha"]

async def get_schedules():
    await asyncio.sleep(4)
    return ["09:00 AM", "11:00 AM", "02:00 PM"]

async def main():
    # Sequential (~9 seconds)
    start = time.time()
    c = await get_courses()
    f = await get_faculty()
    s = await get_schedules()
    print("Sequential:", c, f, s)
    print(f"Sequential time: {time.time() - start:.2f}s")

    start = time.time()
    t1 = asyncio.create_task(get_courses())
    t2 = asyncio.create_task(get_faculty())
    t3 = asyncio.create_task(get_schedules())

    c = await t1
    f = await t2
    s = await t3
    print("Concurrent:", c, f, s)
    print(f"Concurrent time: {time.time() - start:.2f}s")

asyncio.run(main())
