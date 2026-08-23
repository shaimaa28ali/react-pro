from fastapi import FastAPI, HTTPException
from app.models import Course
from app.data import courses

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to the Course Management API"
    }


@app.get("/courses")
def get_courses(
    instructor: str | None = None,
    limit: int | None = None
):
    result = courses

    if instructor:
        result = [
            course
            for course in result
            if course["instructor"].lower() == instructor.lower()
        ]

    if limit:
        result = result[:limit]

    return result


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.post("/courses", status_code=201)
def create_course(course: Course):
    new_id = max([course["id"] for course in courses], default=0) + 1

    new_course = {
        "id": new_id,
        "name": course.name,
        "instructor": course.instructor,
        "hours": course.hours
    }

    courses.append(new_course)

    return new_course


@app.put("/courses/{course_id}")
def update_course(course_id: int, updated_course: Course):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            courses[index] = {
                "id": course_id,
                "name": updated_course.name,
                "instructor": updated_course.instructor,
                "hours": updated_course.hours
            }

            return courses[index]

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            deleted_course = courses.pop(index)

            return {
                "message": "Course deleted successfully",
                "course": deleted_course
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )