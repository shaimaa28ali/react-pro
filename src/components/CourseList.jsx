import CourseCard from "./CourseCard";

const courses = [
  {
    id: 1,
    name: "Artificial Intelligence",
    instructor: "Dr. Ali",
    status: "Active",
  },
  {
    id: 2,
    name: "Machine Learning",
    instructor: "Dr. Sara",
    status: "Active",
  },
  {
    id: 3,
    name: "Web Development",
    instructor: "Dr. Ahmad",
    status: "Completed",
  },
  {
    id: 4,
    name: "Data Science",
    instructor: "Dr. Lina",
    status: "Active",
  },
  {
    id: 5,
    name: "Cloud Computing",
    instructor: "Dr. Omar",
    status: "Active",
  },
  {
    id: 6,
    name: "Cybersecurity",
    instructor: "Dr. Noor",
    status: "Completed",
  },
];

function CourseList() {
  return (
    <div className="course-list">
      {courses.map((course) => (
        <CourseCard
          key={course.id}
          name={course.name}
          instructor={course.instructor}
          status={course.status}
        />
      ))}
    </div>
  );
}

export default CourseList;