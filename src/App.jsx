import { useState } from "react";
import Header from "./components/Header";
import CourseList from "./components/CourseList";
import "./App.css";

function App() {
  const [showCourses, setShowCourses] = useState(true);

  return (
    <div className="container">
      <Header />

      <button
        className="toggle-button"
        onClick={() => setShowCourses(!showCourses)}
      >
        {showCourses ? "Hide Courses" : "Show Courses"}
      </button>

      {showCourses && <CourseList />}
    </div>
  );
}

export default App;