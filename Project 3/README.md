# AI Tech Stack Recommender System

This project recommends technology careers based on the skills entered by the user. It uses **TF-IDF** and **Cosine Similarity** to compare the user's skills with different job roles and returns the top career matches.

The program runs in the terminal and guides the user through a short survey before generating recommendations.

---

## Features

- User enters their technical skills
- Requires at least 3 skills
- Uses TF-IDF to convert text into numerical features
- Uses Cosine Similarity to compare the user's profile with job roles
- Displays the top 3 matching careers
- Shows matching skills and skills that can be learned next

---

## Dataset

The project uses a CSV file that contains different technology careers along with their required skills and descriptions.

Example job roles include:

- Data Scientist
- Machine Learning Engineer
- DevOps Engineer
- Cloud Architect
- Backend Developer
- Frontend Developer
- Cybersecurity Analyst

---

## How the Program Works

### 1. User Input

The program asks the user to enter at least three skills.

Example:

```text
Enter skill #1: Python
Enter skill #2: SQL
Enter skill #3: Machine Learning
Enter skill #4: done
```

### 2. Create the User Profile

The entered skills are combined into a single text profile.

### 3. Convert Text into Features

TF-IDF is used to convert both the user's skills and the job descriptions into vectors.

### 4. Compare with Job Roles

Cosine Similarity is calculated between the user's profile and every job role.

A higher similarity score means the job is a better match.

### 5. Show Recommendations

The jobs are sorted by similarity score and the top three matches are displayed.

---

## Project Files

```text
Project 3/
│
├── raw_skills.csv
├── recommender.py
├── test_recommender.py
└── README.md
```

---

## Requirements

Install the required libraries:

```bash
pip install pandas numpy scikit-learn
```

---

## Running the Program

Run the recommender using:

```bash
python recommender.py
```

Follow the prompts and enter your skills.

---

## Example Output

```text
Enter skill #1: Python
Enter skill #2: Cloud Computing
Enter skill #3: Automation
Enter skill #4: done

Top Career Matches

1. DevOps Engineer
   Match Score: 49.1%

   Matching Skills:
   - Python
   - Cloud Computing
   - Automation

   Skills to Learn:
   - Docker
   - Kubernetes
   - Terraform

2. Cloud Architect
   Match Score: 35.4%

3. Machine Learning Engineer
   Match Score: 31.8%
```

---

## Running the Tests

Run the test file using:

```bash
python test_recommender.py
```

If everything is working correctly, you should see:

```text
Ran 4 tests

OK
```

---

## Concepts Used

- Content-Based Recommendation
- TF-IDF
- Cosine Similarity
- Text Processing
- Pandas
- NumPy
- Scikit-learn

---

## Future Improvements

Some ideas for improving this project are:

- Add more career options
- Improve the recommendation algorithm
- Build a web interface
- Save user history
- Recommend online learning resources

---

## Author

Created as a practice project to learn recommendation systems, TF-IDF, and cosine similarity using Python.