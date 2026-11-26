---
title: BillShield brief
page: https://100x-curriculum.vercel.app/c8/module-2/hackathon/billshield
file: c8/module-2/hackathon/billshield.html
taken: 2026-11-27
site_commit: 4fd0f0d
words: 1089
---

[Hackathon](https://100x-curriculum.vercel.app/c8/module-2/hackathon/#problems)/Problem 1 of 3

# BillShield

Turn a bill you don’t trust into one message worth sending.

Ask a classmate for a bill they paid without reading: phone, broadband, electricity, a card statement. Go through it line by line together. Somewhere is a charge they can’t explain. A ₹199 pack they never asked for. A late fee on a bill paid on time. **They noticed. They never wrote in, because writing that message is a chore.**

**Teaches** Where code must decide, because a model can’t be trusted to add.

Input

A bill (photo or PDF) and what they were promised

Process

Read every line, check the maths against the promise

Output

The line that doesn’t add up, and one message to send

You win when**They send the message.**Write your bar before you build, for example: sent with fewer than 20 words changed. If every line checks out, saying so, with the maths, is a real answer.

Test with a classmate

A classmate with a real bill from the last year.

And a stranger

A cohort-mate you have never worked with, or anyone outside the cohort. They have never seen your app and get no help from you.

## Five moves, on this problem

Each one is a lecture from the last four weeks.

**DiscoveryDo it by handGreen by Sun 3 PM**

- Sit with one classmate and their real bill. You are BillShield.
- Mark every line. Do the maths on paper. Write the message yourself.
- Watch what they do with it. Do they send it? What do they change?
- Each bill and promise, with the line and message that solved it, is a golden pair. Collect ten across the cohort.

**Sit with it.** Which line did they care about that you didn’t flag?

Uses [Aarav's discovery](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/aarav-example)[Golden pairs](https://100x-curriculum.vercel.app/c8/building-ui-notes#s05)[Verifier threshold](https://100x-curriculum.vercel.app/c8/building-ui-notes#s06)

**User interfaceNeeds firstGreen by Sun 9 PM**

- Write what it must do, with no tools named: read a bill photo, take the promised price, show the maths, write the message, let them copy it.
- Replay your by-hand session. What did they ask right after reading your message? “Is 18% GST right?” is a follow-up, and a follow-up needs memory.
- That replay picks the interface: form, chat or both. Not your taste.

**Sit with it.** Is every feature on your list traced to something they did or said?

Uses [Search, form or chat](https://100x-curriculum.vercel.app/c8/building-ui-notes#s09)[Two systems, one interface](https://100x-curriculum.vercel.app/c8/building-ui-notes#s08)

**System designDraw the lineGreen by Sun 9 PM**

- Draw the boxes: UI, your server, the LLM, the database. Write whose machine each lives on.
- The bill photo and the prompt go to the LLM as one package. The key stays on your server.
- Split what code decides from what AI decides. Circle the no-go. The line is drawn below.

**Sit with it.** If the model did the maths, how would you ever know it was wrong?

Uses [High-level design](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s07)[Prompt + input = package](https://100x-curriculum.vercel.app/c8/module-2/lecture-05-building-apis/notes#s11)[The key leaves the browser](https://100x-curriculum.vercel.app/c8/module-2/lecture-07-connect-backend-to-the-database/notes#s05)

**DataLock the dataDrawn Sun 9 PM, locked Mon 9 PM**

- Write the questions your app must answer next month. Those decide what is worth storing.
- Every bill is a row, every line on it is a row. History is a row, not a cell.
- The photo goes to file storage. The row keeps its link.

**Sit with it.** What would you be sued for storing? Mask it before it is saved.

Uses [What is worth storing](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s08)[Things, facts, links](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s09)[History is a row](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s11)[Keys and pointers](https://100x-curriculum.vercel.app/c8/module-2/lecture-06-databases-and-domain-modelling/notes#s10)

**User testingWatch them use itTue 9 AM, then Tue 9 PM**

- Your classmate uploads a bill you haven’t seen.
- Your stranger uses it alone. You watch, you don’t help.
- Write down what they did: did they send it, and how many words did they change?
- Write the one surprise: where real bills broke your plan.

**Sit with it.** Did they send it, or did they say they would?

Uses [End-to-end MVP](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/)

## Draw the line

Draw yours on paper. This is where to start, not the answer.

### Code decides

Same input, same answer, every time.

- Totals, taxes and the difference from the promise
- Charges that repeat across months
- Dates: billing period, due date, late fees
- What gets masked before saving

Your callIs a charge wrong, or only unexplained?

### AI decides

Judgment. Can differ run to run.

- Reading the photo into lines
- Each line in plain words
- The message, in their tone
- **No-go**AI states an amount code didn’t compute.

The model will happily add up the bill for you. It will also be confidently wrong by ₹40. **Every number in the message comes from code.**

## What is worth storing

The questions it must answer tomorrow. Draw the tables that answer them.

- Has this charge shown up on my earlier bills?
- Which messages did I send, and about which line?
- What was I promised, and when did it change?

The one link that is your proof`message`→`line_item`

The message points at the line it disputes, with when it was sent and how many words were changed. Without it you can’t show the tool did anything.

- **Rows for facts, files for bytes.** The bill image is a file. Its row holds the link.
- **Store the least.** No account numbers, phone numbers or addresses.

## Watch them use it

What they did, not what they said.

### Counts

- They sent it to the company
- Words changed before sending, counted
- A charge they found that you didn’t

### Doesn’t count

- “This is useful”
- A sample bill from the internet
- A message they’d send “later”

## Traps

- **A bill summariser.** Explaining the bill isn’t the job. The message is.
- **The model doing maths.** Every rupee comes from code.
- **Inventing an error.** “Every line checks out” is an answer.

## Your filled template

Copy it into a doc. Fill it as you go. It is what you submit.

BillShield template

```
BILLSHIELD SUBMISSIONName / track:Live link:Public repo:MOVE 1, BY HANDWhose bill, what kind (masked photo attached):The line I flagged and the maths:The message I wrote / did they send it / what they changed:Golden pairs (link):MOVE 2, NEEDS FIRSTNeed list:The follow-up from the replay, and the interface it picked:MOVE 3, THE LINE[photo of the drawing]Code decides:AI decides:My call on wrong vs unexplained, and its failure mode:MOVE 4, THE DATA[photo of the tables, message -> line link marked]What I chose not to store:MOVE 5, WATCH THEMClassmate: sent? words changed?Stranger: sent? words changed?The surprise:
```
