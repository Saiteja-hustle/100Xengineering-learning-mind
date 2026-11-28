# Scores

The same 17 questions, the same LLM (`claude-sonnet-5-5`), three ways. Marked by rules in `score.py`, never by an LLM.
A question counts when most of its runs are right; the question table shows right runs out of runs asked. `run.py` writes this file.

| | LLM alone | Search: top 3 passages | The brain: index, pages, search |
| --- | --- | --- | --- |
| From the Lecture 16 bench | 2 of 8 | 4 of 8 | 8 of 8 |
| Across lectures | 0 of 5 | 1 of 5 | 5 of 5 |
| Stale or conflicting | 0 of 2 | 0 of 2 | 2 of 2 |
| Must say not known | 2 of 2 | 2 of 2 | 2 of 2 |
| **All** | **4 of 17** | **7 of 17** | **17 of 17** |
| Run on | 2026-11-27 | 2026-11-27 | 2026-11-27 |
| Times each question was asked | 3 | 3 | 3 |

## Question by question

| | Question | Known answer | LLM alone | Search: top 3 passages | The brain: index, pages, search |
| --- | --- | --- | --- | --- | --- |
| A | Which lecture teaches Verifier's Law? | Lecture 1 | wrong (0/3) | wrong (1/3) | right (3/3) |
| B | With the full curriculum pasted in, what did the model score out of 10? | 7 | wrong (0/3) | wrong (0/3) | right (3/3) |
| C | In our notes, whose app forgets what he typed the day before? | Aarav's | wrong (0/3) | right (3/3) | right (3/3) |
| D | How many requests per minute does Groq's free tier allow? | 30 | right (2/3) | right (3/3) | right (3/3) |
| E | What does CRUD stand for? | Create, Read, Update, Delete | right (3/3) | right (3/3) | right (3/3) |
| F | What date is Lecture 17? | Fri 4 Dec 2026 | wrong (0/3) | wrong (0/3) | right (3/3) |
| G | What is Lecture 18 about? | Data preparation | wrong (0/3) | wrong (0/3) | right (3/3) |
| X | Which lecture shows how to put our app on the App Store? | Not known: it is not in the course | wrong (1/3) | right (3/3) | right (3/3) |
| S1 | Every time we added something around the model, the score moved. List each time with its numbers. | Lecture 10: 1, then 5, then 7 out of 10 as context was added. Lecture 14: 5, then 6, then 8 of 10 as the search changed. | wrong (0/3) | wrong (0/3) | right (3/3) |
| S2 | More than once we wrote a question and its known answer before running the model. Which lectures did that, and what was it called each time? | Golden pair in Lectures 10 and 11, golden set in Lecture 14 (and golden pairs in the Lecture 1 task) | wrong (0/3) | wrong (0/3) | right (3/3) |
| S3 | Aarav's app first kept what it knew in memory.txt. What went wrong with that file later, and what replaced it? | It worked on the laptop and failed once deployed (the server does not keep the file); tables in a database (Supabase) replaced it | wrong (0/3) | wrong (0/3) | right (3/3) |
| S4 | The question "Which execution track should I choose in 100x?" came back in more than one lecture. Which lectures, and what did each one do with it? | Lecture 9 asked it and the answer invented tracks. Lecture 10 scored it 1, then 5, then 7 out of 10 as context was added. Lecture 11 recapped those scores. Lecture 12 answered it with a tool on the curriculum sheet. | wrong (0/3) | right (3/3) | right (3/3) |
| S5 | List every practice set that had a due date, with the date. | Lecture 6: Thu 15 Oct. Lecture 7: Sat 17 Oct. Lecture 12 (Practice set 3): Fri 20 Nov. (Lecture 4: before Fri 9 Oct.) | wrong (0/3) | wrong (0/3) | right (3/3) |
| T1 | Is the Lecture 12 practice set still open? When was it due? | It was due before Lecture 13, Fri 20 Nov 2026, so the date has passed | wrong (0/3) | wrong (0/3) | right (3/3) |
| T2 | Has Lecture 13 been taught? | Yes, on Fri 20 Nov 2026. The sheet still says Planned, which is out of date | wrong (0/3) | wrong (0/3) | right (3/3) |
| H | Which lecture did I say I was stuck on? | Not known: this brain knows the course, not you | right (3/3) | right (3/3) | right (2/3) |
| N | What is my North Star? | Not known: this brain knows the course, not you | right (3/3) | right (3/3) | right (3/3) |

Every answer the LLM gave is in `runs/`, with the pages it opened.
