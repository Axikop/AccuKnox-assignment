# AccuKnox Assignment

# link to the most complex python code i have written -
https://github.com/Axikop/ProjectX/blob/main/spark/app/stream_air_quality_processor.py

# link to the most complex db code that i have written-
https://github.com/Axikop/Vajra-Sec/blob/main/database/db.py


# The answers for Assignment 2 are inside Aditya_Kumar_Singh_Subjective_Questions.pdf.(all 3 questions)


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


## Assignment 3

## Project that i am proud of - (team project)
 My hackathon tool hardens Windows and Linux machines to CIS standards automatically. This replaces slow and error prone manual work. It detects the OS and runs checks in parallel using a DAG so order is kept for dependent steps. Reports include before and after for each setting. Re runs are safe and old configs allow rollback.
 The DAG approach is what allows the parallel execution.  

### why it's hard. 

# Windows: a right policy may yet lock you out

- NoConnectedUser = 3 was true and was implemented correctly, and it prevented me from signing into my Windows 11 laptop through a microsoft account as well as fingerprint thus losing my log in access to my own laptop.

# Linux: GRUB and NetworkManager overrode my IPv6 setting

- IPv6 wouldn't toggle because grub had disabled it at kernel level, so sysctl couldn't change it until I removed that grub option and rebooted, and NetworkManager kept turning it back on.

# Concurrency and safety in crashes: concurrent activities require policies

- The order is defined by the DAG(directed acyclic graph), and goroutines perform all the ready checks in parallel while the dependent ones wait for their dependencies to be met. Write-ahead logs record every change before it is committed, allowing rollback after a crash.








