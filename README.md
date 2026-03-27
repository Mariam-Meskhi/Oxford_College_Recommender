# Oxford College Recommender
#### Video Demo: <https://youtu.be/NLHgskqRwUs>
#### Description:

My final project for CS50's Introdruction to Programming with Python is Oxford College Recommender, focused on Postgraduate
students. While choosing a college, there are lots of things to consider, and not very concentrated information
about them on the internet. That's why I decided to gather 12 important features that students are high likely to consider
while choosing a college. Through this tool, user can rank their priorities of these 12 features from 1 to 5, and find
which top 3 college suits them the most out of 39.

# Tools used:
SQLite, Python, unit testing, Weighted scoring system

# How it works

When the program starts, the user is greeted, introduced rules and asked to type 'ok' in order to proceed to questions. If anything other that 'ok' is typed by the user, the program exits saying 'Program ended'.

After starting, the program loads all college data from an SQLite database called `colleges.db`. This includes the college
names and their feature values. Feature values vary from 1 to 10. 1 - the worst, 10 - the best (e.g. close_to_centre value of 10 means the college is one of the closest one out of all colleges to the centre). The column headers are also extracted dynamically from the database.

The user is then asked to rank each feature from 1 to 5, where 1 represents least important and 5 represents most important.
Input validation ensures that only valid integers in this range are accepted.

Once all priorities are collected, the program calculates a weighted score for every college. Each feature value is multiplied
by the user's chosen importance, and all results are summed to produce a total score per college.

All colleges are then sorted by score in descending order, and the top three colleges are displayed to the user.

# Testing

Unit tests were written using pytest to verify the core logic of the program. Tests cover:

- Correct calculation of weighted scores
- Proper sorting of colleges
- Ensuring only the top three colleges are returned

These tests help confirm that the recommendation system behaves as expected.

# Design Choices

I chose a command-line interface for simplicity and accessibility. SQLite was used to store college data because it is lightweight
and easy to integrate with Python.

Feature names are not hardcoded and are instead loaded directly from the database, allowing flexibility if features change in
the future.

A weighted scoring system was implemented so users can express personal priorities instead of applying strict filters.

# How to run

First, the user needs to open project.py and run python project.py in command line.

Next, to run test, the user needs to open test_project.py and run pytest test_project.py in command line.

# Sources used

The college feature data used in this project was collected manually from the following sources:

- College age, postgraduate student size, undergraduate student size, and average pint price:
  https://www.uniadmissions.co.uk/application-guides/complete-guide-for-all-oxford-colleges/#BALLIOL

- Distance to city centre (`close_to_centre`):
  Measured as walking distance from each college to Carfax Tower using Google Maps.

- Accommodation cost:
  https://www.scribd.com/document/735212945/College-Disparities-Report



