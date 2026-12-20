# AccuKnox Assignment

# The answers for Assignment 2 are inside Aditya_Kumar_Singh_Subjective_Questions.pdf.



## Setup
```
pip install -r requirements.txt
```

## 1. Books API to SQLite
```
cd 1-books-api
python books.py
```

### Assumptions
- I used the Open Library API because it is free to use and does not require an API key.
- If a book does not have an author or publication year, the author is shown as "Unknown" and the year is displayed as "N/A".
- Duplicate books are ignored while storing records in the SQLite database.


## 2. Data Processing and Visualization
```
cd 2-student-scores 
python scores.py
```

### Assumptions
- The API provides the student records including the student_id and score fields.
- I used GitHub Raw to host my own JSON file containing student test scores and configured its raw URL as the API endpoint in the script.
- When the API request is failed to occur, an error message is presented on the screen instead of shutting down the program.


## 3. CSV Data Import to a Database
```
cd 3-csv-import 
python import_users.py
```

### Assumptions
- I utilized the CSV file as the input file. It is named 'users.csv' and had two column names, “name” and “email”.
- Each valid row of this file had two entries: name and email respectively. Extra spaces from names and emails were removed by using .strip().
- I used SQLite UNIQUE constraint so that the duplicate emails would be ignored by using “INSERT OR IGNORE”.
- All valid user records were saved into a users database called “users.db”. If the CSV is not found, the proper error would show up.






