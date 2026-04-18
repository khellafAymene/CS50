#   Black Crow
#### Video Demo:  <https://www.youtube.com/watch?v=AyQcSbKmqts&ab_channel=BlackCrow>
#### Description: Final Project yourkid Website

##  Frontend:
* HTML
* CSS
##  Backend:
* Python (Flask)
##  Database:
* SQLite3 

## Technical Description
The study website for following up on children's results consists of 6 HTML pages, 5 CSS files, and a SQLite3 database. These front-end components interact with the Python (Flask) back-end.
The styles folder contains the image assets used throughout the site.


* dashboard.html:
This code represents a web page designed for an application aimed at managing information related to children in school. The page includes the following elements:
Header: Contains the application logo and the user account section displaying the user's name and profile image.
Main Content: Features links to sub-pages related to the user's children, such as:
"My School Children"
"My Children's Results"
"Exam Date"
"My Children's Absences"
Each link is accompanied by an illustrative image, making navigation between different pages easy.

* Exam_date.html:
This template extends a dashboard layout and displays exam dates for children. It sets the page title to "Exam date" and dynamically generates images for each child based on their academic level. The images are contained within a div with the class elements2, ensuring a consistent design.

* login.html:
This HTML code creates a simple login page for "Your kid," featuring a form with fields for username and password, and a "Login" button. It uses POST to submit the credentials to the /login endpoint.

* My_children_s_absences.html:
This template displays a table of children's absences, with columns for first name, last name, day, time, and reason. It dynamically populates the table using a loop to show absence records from the absences list. The page title is set to "My children's absences."

* My_children_s_results.html:
This template displays children's results, showing each child's name and their scores in three subjects. The page title is "My children's results," and it uses a loop to present the information for each child clearly.

* My_school_children.html:
This template shows a table of children's details, including ID, first name, last name, birthday, educational institution, and academic level. The page title is "My children's absences," and it dynamically populates the table with data for each child.



### Backend Structure
For the database named yourkid.db, I chose SQLite3 to create an efficient system for managing children's school-related information. The schema is divided into several tables, each serving a distinct purpose. The "parents" table stores essential user information, including names, phone numbers, usernames (primary key), and password hashes, ensuring secure authentication and a personalized experience. The "children" table maintains details such as ID (primary key), names, birthdays, educational institutions, and academic levels, linking each child to their respective parent through a foreign key. This structure allows for organized management of each child's data.

The "absences" table records absence entries, including absence IDs (primary key), dates, times, reasons for absence, and child IDs, enabling easy tracking of attendance. The "results" table captures academic performance with result IDs (primary key), scores in three subjects, and child IDs to facilitate reporting on children's educational progress. This well-structured database schema provides a solid foundation for managing parent and child profiles, absences, and academic results, ultimately creating a reliable system for tracking educational information.

In app.py, I built a web application using Python and the Flask framework, focused on core functionalities like user authentication, and viewing children's results and absences. The application allows for  login, ensuring that only authorized users can access their children's information. 

The helpers.py file includes a function called login_required, which acts as a decorator in the Flask application. Its primary purpose is to restrict access to specific routes, ensuring users are logged in before they can view protected pages. In app.py, this decorator is applied above any route function that requires user authentication. If a user attempts to access a protected route without being logged in, they are automatically redirected to the login page, enhancing the security of the application.