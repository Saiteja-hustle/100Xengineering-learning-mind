---
title: Lecture Notes: Building RAG apps
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/notes
file: c8/module-2/lecture-14-building-rag-apps/notes.html
lecture: 14
about: Lecture notes · Lecture 14 · 21 November 2026 · Code track
taken: 2026-11-27
site_commit: 4fd0f0d
words: 2748
---

# Find the passage, one line at a time.

We counted the tokens, searched by shared words, made rare words count more, then searched by meaning, and scored every change on ten questions.

In [Lecture 13](https://100x-curriculum.vercel.app/c8/module-2/lecture-13-retrieval-augmented-generation/notes) we derived RAG on the whiteboard: retrieve, augment, generate. Today you wrote the retrieve step in Python, one line at a time, in the RAG Lab. We did levels 1 to 4 together. Levels 5 to 9 are yours.

## 01 The pile and the ten questions

The data is our own notes, Lectures 1 to 12, cut into 183 passages (the chunks from Lecture 13). Lecture 1 alone is 16 of them. The LLM is GPT-OSS 120B on Groq, and it has never read our notes. So for every question, your code has to find the passage that holds the answer and send it along with the question.

> Sketch: A question, Which lecture teaches Verifier's Law, goes to your search, one line of Python. Your search reads the 183 passages and picks the best 3. Those 3 go to the LLM, GPT-OSS 120B, which writes the answer.
>
> Caption: The LLM answers only from what reaches it. The part you write is the search in the middle.

How were the notes cut? A question from the chat. By paragraph: each notes paragraph was written to make sense on its own, so one paragraph can travel without the rest. Cutting by paragraph or by sentence is a common way to make chunks.

There are ten questions, A to J, and for each one we know which passage holds the answer. A is the question from Lecture 13: "Which lecture teaches Verifier's Law?" Its answer sits in one of Lecture 1's 16 passages.

Every level runs the same four steps. You guess. You change one marked line of Python. You see how many of the ten your code finds. Then you answer, aloud, a question that companies have asked in AI engineer interviews.

## 02 Paste all 183, and count

The first guess:

> "You paste all 183 passages of our notes with one question. What comes back?"

The right answer, a wrong answer, or a refusal? Most of the room said a refusal. Right: Groq turns the request down. To see why, count the tokens. The chat asked: do we need a for loop? Yes.

```
def total_tokens(passages):
    total = 0
    for p in passages:
        total = total + p["tokens"]
    return total
```

The notes come to 28,801 tokens. The context window of GPT-OSS 120B is about 128,000 tokens, so they fit. The window is not what stopped it. A free Groq key takes 8,000 tokens a minute, and one question with all 183 passages asks for 28,801.

> Sketch: One bar is the context window, about 128,000 tokens. Our notes, 28,801 tokens, fill a small part of it. A dashed line near the start marks 8,000 tokens a minute, all a free Groq key takes. The notes run well past that line.
>
> Caption: The notes fit the window four times over. They do not fit the key.

So the limit you hit first is how much one question may spend. That is its **token budget**. A paid key raises it, but every question still pays for every token you send.

> You do not reach for RAG only when the window is full. The budget decides.

Asked at Cursor and at Moonshot AI (the company behind the Kimi LLM): "Context windows hold a million tokens now. Why build RAG?" Most answers in the chat said cost and speed. True, but anyone can look that up. Say what you hit: "My notes were 28,801 tokens and fit in the window, but my free key allows 8,000 a minute. So I send the few passages that matter." An answer from something you built is one you can show.

So you send a few passages. Which few?

## 03 Count the shared words

How do you know which passage answers "Which lecture teaches Verifier's Law?" Most of the chat said: search for the keywords. Then the next question: "verifier" is in many passages, so which one wins? One answer from the chat: the one where the words come up most.

Start simpler and test it. Give each passage a score: how many different words it shares with the question. Send the top 3.

```
def score_shared(question, passage):
    q = set(words(question))           # the words in the question
    p = set(words(passage["text"]))    # the words in the passage
    return len(q & p)                  # how many words are in both
```

It found 5 of the 10: A, E, F, G and I. It missed B ("Why is the model making things up?") and J ("What does CRUD stand for?"). Shared words work when people type the words your notes use. Most people do not.

The ten questions with known answers are your **golden set**: ten golden pairs, the idea from [Lecture 10](https://100x-curriculum.vercel.app/c8/module-2/lecture-10-tool-calling-and-mcp/notes#s06). Count how often the right passage lands in the top 3, over the whole set: that is **recall at 3**. Here it is 5 of 10, or 50%. The 3 is how many passages you keep, called **top-k**. You pick k to fit your budget.

> Know the right answers first. Then count how often your search finds them.

Asked at Google and at Meta: "How do you know your retrieval works?" The strong answers in the chat named the number. "I keep a small set of questions where I know which passage holds the answer. After every change I count how often that passage lands in the top 3. Counting shared words found 5 of 10. That is where I started."

Why did B fail?

## 04 Make rare words count more

Look at B: "Why is the model making things up?" It has no rare word in it. "Model" turns up all over the notes. So many passages share its words, and none of them is the answer.

Should every shared word count the same? "lecture" is in 47 of the 183 passages. "law" is in 2. A match on "law" tells you far more. So give each shared word a weight that grows as the word gets rarer.

```
def score_rare(question, passage):
    q = set(words(question))
    p = set(words(passage["text"]))
    total = 0
    for w in q & p:
        total += math.log(N / seen_in(w))   # was: total += 1
    return total
```

`seen_in(w)` is how many passages contain the word, and N is 183. "law" weighs log(183 / 2), about 4.5. "lecture" weighs log(183 / 47), about 1.4. The log keeps the weights small as the pile grows.

> Sketch: Two bars out of 183 passages. The word lecture is in 47 of them, so it weighs about 1.4. The word law is in only 2, so it weighs about 4.5.
>
> Caption: The fewer passages a word is in, the more a match on it is worth.

The guess: 6, 8 or 10 of the 10? It found 6. J moved from place 41 to the top 3. B is still at place 27. This is the core of **BM25** (best match 25), the keyword search behind many search engines, and you wrote it in one line.

Asked at Microsoft, Perplexity and Glean: "When is keyword search the right choice?" From the chat: when the question has the exact term. Say it fully: a name, a code, an error message. It needs no extra model, and you can explain every score. It fails when people use other words: "making things up" was at place 27.

You could see why some questions worked and the rest did not, because you know these notes. On data you do not know, you cannot choose how to search it. The golden set comes first.

> Know your data before you choose how to search it.

B, C, D and H share no rare word with their answer. How do you search by what a question means?

## 05 Teach a machine what words mean

The question to the room: how does an LLM understand words? To a machine, "cat" and "dog" carry no meaning. It works only with numbers. So how can numbers hold meaning? The whiteboard started with houses.

Plot houses by size and price. Houses of about 1,000 square feet bunch together at about the same price. A new 1,000 square foot house in the same city lands in that bunch, so you can guess its price. Two numbers place each house, and houses that are alike land close together.

> Sketch: Left: houses plotted by size and price. Most houses of about 1,000 square feet bunch together, and a new house lands inside the bunch. Right: texts plotted by meaning on axes the machine picks. Making things up lands close to hallucination. Tool call is far away.
>
> Caption: Same trick on both sides: numbers place each thing, and things that are alike land close.

Do the same with text. Give each text numbers that place it, so texts with the same meaning land close together. "Making things up" lands near "hallucination", with no word in common, and far from "tool call". Two numbers are not enough to hold meaning, so the machine uses hundreds. The machine also picks what each number measures, and does it better than we could by hand.

The list of numbers that places a text is its **embedding**. The program that makes it is an **embedding model**. Ranking passages by how close their embeddings sit to the question's is search by meaning.

Which embedding model do you use?

## 06 Pick the smallest model that works

A model's size is counted in parameters: the numbers it learned in training (see [course chapter 4](https://100x-curriculum.vercel.app/c8/module-2/first-principles/04-what-is-learning/)). The question to the room: a 1 billion, a 20 billion and a 200 billion parameter model all find the right passages. Which do you pick? The smallest. It does the same job faster and for less.

Hugging Face lists embedding models by task and by downloads. Some are trained on one field: one model on the list has read biomedical papers, so it places medical words well. Claude can write the four lines that call one. Claude cannot tell you which one fits your data. Your golden set can.

1. Start with the smallest model.
2. Run the questions your keyword search missed (here B, C, D and H).
3. If it finds their passages, keep it. If not, try the next size up.

We used gte-small: 33 million parameters, about 70 MB, small enough to run on a laptop or in a browser. GPT-OSS 120B has 120 billion. gte-small turns every passage into 384 numbers.

```
pip install sentence-transformers

from sentence_transformers import SentenceTransformer
model = SentenceTransformer("thenlper/gte-small")
numbers = model.encode("Why is the model making things up?", normalize_embeddings=True)
print(len(numbers))   # 384
```

For B, its three closest passages were Lecture 10's "Why models hallucinate" (a closeness of 0.869, where 1 is the most) and two from Lecture 12. The first one holds the answer. You can judge that only because you know the notes.

**Does gte-small send our data to Hugging Face?**

No. It downloads once, about 70 MB, and runs on your own machine. Your text never leaves it.

## 07 Score by meaning

The guess for this level was about F, "What goes wrong when two people save at the same moment?" By its words it was at place 1. By meaning: still at place 1, in the top 3, or outside it?

First write the score. Two texts, two lists of 384 numbers. Multiply them pair by pair, then add up the 384 products.

```
def closeness(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total
```

The bigger the total, the closer the two meanings. gte-small scales every list so its overall size is 1 (that is `normalize_embeddings=True`). For lists scaled like that, this sum is the **cosine similarity**: how closely two embeddings point the same way.

It found 8 of 10. B, C, D and H are found now. But F fell to place 10, outside the top 3, and J ("What does CRUD stand for?") fell to place 6. Both had been found by rare words.

> Sketch: The ten questions A to J, three rows. Shared words found A, E, F, G and I: 5 of 10. Rare words found those and J: 6 of 10. Meaning found A, B, C, D, E, G, H and I: 8 of 10, but lost F and J.
>
> Caption: Each search found a different set. Coral: the two that meaning lost and words had found.

> Words find the exact term. Meaning finds other words for the same idea. Neither finds everything.

**Why cosine, and not the straight-line distance between the two points?**

A question from the chat. You can use either. gte-small scales every list to size 1, so both put the passages in the same order here. Cosine is the common default, not a law: on some data another measure does better.

Tools that search millions of embeddings run this same sum. Do you need one?

## 08 Do you need a vector database?

Asked at Cohere, and in many design meetings: "Do you need a vector database?" A **vector database** is one built to find the closest embeddings among millions, fast. Two answers in the chat said yes. The better answer: it depends, and you cannot say until you know the data and its golden set.

It is two decisions. First, do you need embeddings at all? Keyword search found 5 of 10 here. If your users type the exact words, that may be enough. Second, where do the numbers live? 183 passages, each 384 numbers at 4 bytes a number, is about 281 KB. A plain file holds that, and sorting it takes no time. That is what the lab does.

At 100 million passages the same numbers come to about 154 GB. Now you need a database that can find the closest ones without reading every row. Start with the Postgres you already have. Its pgvector add-on stores and searches these numbers, and Supabase (from [Lecture 8](https://100x-curriculum.vercel.app/c8/module-2/lecture-08-end-to-end-mvp/notes)) includes it. Move to a dedicated vector database only when a real limit says so: a file too big, a search too slow.

> The embedding is the numbers. A vector database is only where you keep them.

**Words from this lecture**

- **Token budget**: The most tokens one question may send. A free Groq key takes 8,000 a minute, so one question can never send more.
- **Golden set**: Golden pairs: questions where you already know which passage holds the answer.
- **Recall at 3**: How often the right passage lands in the top 3, over the golden set.
- **Top-k**: How many passages you keep and send. Here k is 3.
- **BM25**: Keyword search where rare shared words count more than common ones.
- **Embedding**: A list of numbers that places a text, so texts that mean the same land close.
- **Embedding model**: The program that turns text into an embedding. Ours is gte-small: 384 numbers.
- **Cosine similarity**: Multiply two embeddings pair by pair and add up: the bigger, the closer the meaning.
- **Vector database**: A database built to find the closest embeddings among millions, fast.

Keep this

Count the tokens first: the budget, not the window, decides how much you send. Then find the few passages that matter, by shared words, by rare words or by meaning, and score every change on a golden set. Each search found a different set of the ten (5, 6, then 8), and a file holds the numbers until it gets too big.

## 09 Finish levels 5 to 9

Do levels 5 to 9 of the RAG Lab before the office hour on Tuesday 24 November. Level 5 joins the two ranked lists into one. Words found 6 and meaning found 8: will both together find 9, 10, or stay at 8? Write your guess down before you run it.

Every level adds one function to the same file, rag.py. Download it at the end and run it on your laptop with your own Groq key, the one from the [Tool Bench](https://100x-curriculum.vercel.app/c8/module-2/lecture-11-tool-calling-and-mcp/bench).

[Open the RAG Lab](https://100x-curriculum.vercel.app/c8/module-2/lecture-14-building-rag-apps/lab)

You can outsource your thinking, but you cannot outsource your understanding.Next: the office hour on Tuesday 24 November goes through levels 5 to 9.
