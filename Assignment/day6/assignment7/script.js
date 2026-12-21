
// Q3: Select main heading using getElementById()

let heading = document.getElementById("mainHeading");

console.log("Q3 - Main Heading:", heading);


// Q4: Select all course rows using getElementsByClassName()

let courseRows = document.getElementsByClassName("course");

console.log("Q4 - All Course Rows:", courseRows);


// Q5: Select all table rows using getElementsByTagName()

let allRows = document.getElementsByTagName("tr");

console.log("Q5 - All Table Rows:", allRows);


// Q6: Select elements using querySelector()

let heading1 = document.querySelector("#mainHeading");

let firstCourse = document.querySelector(".course");

let table = document.querySelector("table");

console.log("Q6 - Main Heading:", heading1);

console.log("Q6 - First Course Row:", firstCourse);

console.log("Q6 - Course Table:", table);


// Q7: Change main heading using innerText

heading.innerText = "Sunbeam Academic Management System";


// Q8: Modify subheading using innerHTML

let subHeading = document.getElementById("subHeading");

subHeading.innerHTML = "<b>Available Courses at Sunbeam Infotech</b>";
