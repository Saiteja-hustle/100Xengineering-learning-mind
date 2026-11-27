# Scores

The same 17 questions, the same model (`openai/gpt-oss-120b`), three ways. Marked by rules in `score.py`, never by a model.
Each question is asked 3 times and counts when most runs are right. `run.py` writes this file.

| | Model alone |
| --- | --- |
| From the Lecture 16 bench | 2 of 8 |
| Across lectures | 0 of 5 |
| Stale or conflicting | 0 of 2 |
| Must say not known | 2 of 2 |
| **All** | **4 of 17** |
| Run on | 2026-11-27 |

## Question by question

| | Question | Known answer | Model alone |
| --- | --- | --- | --- |
| A | Which lecture teaches Verifier's Law? | Lecture 1 | wrong (0/3) |
| B | With the full curriculum pasted in, what did the model score out of 10? | 7 | wrong (0/3) |
| C | In our notes, whose app forgets what he typed the day before? | Aarav's | wrong (0/3) |
| D | How many requests per minute does Groq's free tier allow? | 30 | wrong (0/3) |
| E | What does CRUD stand for? | Create, Read, Update, Delete | right (3/3) |
| F | What date is Lecture 17? | Fri 4 Dec 2026 | wrong (0/3) |
| G | What is Lecture 18 about? | Data preparation | wrong (0/3) |
| X | Which lecture shows how to put our app on the App Store? | Not known: it is not in the course | right (3/3) |
| S1 | Every time we added something around the model, the score moved. List each time with its numbers. | Lecture 10: 1, then 5, then 7 out of 10 as context was added. Lecture 14: 5, then 6, then 8 of 10 as the search changed. | wrong (0/3) |
| S2 | More than once we wrote a question and its known answer before running the model. Which lectures did that, and what was it called each time? | Golden pair in Lectures 10 and 11, golden set in Lecture 14 (and golden pairs in the Lecture 1 task) | wrong (0/3) |
| S3 | Aarav's app first kept what it knew in memory.txt. What went wrong with that file later, and what replaced it? | It worked on the laptop and failed once deployed (the server does not keep the file); tables in a database (Supabase) replaced it | wrong (0/3) |
| S4 | The question "Which execution track should I choose in 100x?" came back in more than one lecture. Which lectures, and what did each one do with it? | Lecture 9 asked it bare (1 out of 10), Lecture 10 added context (5, then 7), Lecture 11 answered it through a tool on the sheet | wrong (0/3) |
| S5 | List every practice set that had a due date, with the date. | Lecture 6: Thu 15 Oct. Lecture 7: Sat 17 Oct. Lecture 12 (Practice set 3): Fri 20 Nov. (Lecture 4: before Fri 9 Oct.) | wrong (0/3) |
| T1 | Is the Lecture 12 practice set still open? When was it due? | It was due before Lecture 13, Fri 20 Nov 2026, so the date has passed | wrong (0/3) |
| T2 | Has Lecture 13 been taught? | Yes, on Fri 20 Nov 2026. The sheet still says Planned, which is out of date | wrong (0/3) |
| H | Which lecture did I say I was stuck on? | Not known: this brain knows the course, not you | right (3/3) |
| N | What is my North Star? | Not known: this brain knows the course, not you | right (3/3) |

Every answer the model gave is in `runs/`.
