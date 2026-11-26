---
title: Lecture Notes: What Is an Interface
page: https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes
file: c8/module-2/lecture-02-what-is-an-interface/notes.html
lecture: 2
about: Post-read notes · Lecture 2
taken: 2026-11-27
site_commit: 4fd0f0d
words: 3054
---

# The first interface

An interface derived from a game the room lost twice, then tested on a phone call, a letter, a meme and ChatGPT. Read sections 03 to 05 slowly: everything after applies one idea. Come back to section 11 before the API lecture.

Fri 25 Sep 2026Instructor: Siddhant GoswamiBoth tracks

## 01 One principle, three kinds of verification

> Sketch: Three bins. Checkable by a rule: deterministic, code and no-code, weeks 1 to 4. Checkable by judgment a stranger can apply: probabilistic, handed to an LLM. Not verifiable: specific knowledge, a human stays in the loop, weeks 8 to 12. Below: input, process, output.
>
> Caption: Last week's game, sorted. Everything derives from input, process, output.

- **A rule.** Same input, same output. Build it with what already exists: code and no-code tools. Weeks 1 to 4.
- **Judgment.** No rule, but you can extract the judgment and hand it to a stranger who then judges as well as you. That judgment can now go to an LLM.
- **Not at all.** What Naval calls [specific knowledge](https://nav.al/specific-knowledge): what you do better than anyone and cannot pass on. A human stays in the loop, weeks 8 to 12.

## 02 The summit map: two mountains, four bridges

> Sketch: A summit route over two mountains, deterministic and probabilistic, then locked agents. Four flags: Assignment 1 at base camp, the hackathon after deterministic, Assignment 2 after probabilistic, the final capstone after agents. You are the input, the North Star is the output, 12 weeks is the process.
>
> Caption: The four bridges are the only mandatory parts.

The same principle, applied to the cohort, on the 100x roadmap. Base camp is week 0; [Assignment 1](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/assignment-1) is the first bridge.

| Stage | What happens there | Bridge out |
| --- | --- | --- |
| Deterministic | Orientation, interfaces, your first UI, APIs, database, launch. An end-to-end system deployed by about 17 October. | The hackathon |
| Probabilistic | Models, tool calling, MCP, retrieval, then fine-tuning and data preparation. | Assignment 2 |
| Agents (locked) | Opens only for those who finish Assignments 1, 2 and the hackathon. About 6 lectures, then 4 weeks of capstone. | Final capstone |

From Lecture 3 the tracks split: code in Python with Siddhant, no-code with Rahul. Same destination, different vehicle. Hackathons bring the biggest transformation and the biggest drop-off. Expect both.

## 03 Round one: a hundred programmers, one machine, no smiley

> Sketch: Many people on the left send messages through one Zoom chat to Siddhant acting as a machine at a whiteboard. The whiteboard stays empty: no smiley. Rules: one action per message, in order, no guessing.
>
> Caption: Two minutes. An old-fashioned machine: no AI, no guessing.

Siddhant became a machine for two minutes. The goal: get him to draw a smiley on his whiteboard. Pasting an emoji or an image did not count.

- **Input.** Instructions only from the Zoom chat.
- **Execution.** One action per message, in the exact order messages arrive. Two people sending different actions: both run, in sequence.
- **No guessing.** An unclear, incorrect or unknown instruction produces nothing.

More than 100 people failed. The room's diagnosis: no coordination, instructions not detailed enough, no one leading. Siddhant added the one nobody offered: no one asked the machine which language it understands.

> When a deterministic machine fails, the fault is almost always on our side: an instruction we did not articulate, or a team that did not coordinate. Debugging is mostly finding which.

## 04 Round two: a common language, still no smiley

> Sketch: Round two had a command list. Three failures: go to 0, but where is 0,0; pick a pen, which is English, not a command; and a hundred voices at once, no coordination.
>
> Caption: Far more specific than round one, and it still failed.

- **An underspecified command.** "Go to 0". The command took X and Y, with 0,0 at a corner Siddhant had chosen. Nobody asked where; someone could have probed with small coordinates until the cursor reached the toolbar.
- **Commands the machine never had.** "Pick a pen" is English. "Circle R" is not a command either: "circle 5" draws a circle of radius 5. Three messages saying "circle" draw three identical circles.
- **Too many programmers.** One machine taking orders from a hundred people does not finish the task.

## 05 Two systems, and the bridge between them

> Sketch: Two boxes, the room of humans and the machine. Between them a bridge made of two planks: a common language, and a protocol, the rules both sides follow. Together they are the interface, and the channel runs both ways.
>
> Caption: Language plus protocol. The most important definition for the rest of the cohort.

The game, redrawn as two boxes. Two things were missing between them: a **common language**, which round two supplied, and a set of rules. The subtle failure: the rules covered only the machine.

The winning version: pick one point of contact. Everyone else sends suggestions to that person, and only they write in the chat. Go to 0,0; nothing happens; adjust; reach the toolbar; click; draw. The agreed rules are a **protocol**. Language plus protocol opens a channel that runs both ways. That bridge is an **interface**.

> An interface is the boundary, bridge, or point of interaction where two separate systems, components, or entities meet and communicate.

## 06 The phone call: the wire is not the interface

> Sketch: One person in Germany speaking German, one in India speaking Hindi, joined by a phone wire with every part working. No communication happens. The hardware is part of the interface, not the whole of it.
>
> Caption: Every part the room named is still there.

The room answered with parts: phone line, cable, network, signal, speaker, microphone. Fix the language (both speak German) and there are still rules: one says hello, the other replies, each works out why the other called. The hardware is needed. It is part of the interface, not the whole of it.

## 07 The letter: find the two systems first

> Sketch: A sender and a receiver, joined by the postal service. Inside the postal service: envelope, address, stamp, fee, delivery. The address alone is not the interface; the postal service is.
>
> Caption: The two systems are not in the picture. Name them first.

Answers: envelope, letter, address, stamp, PIN code, even a pigeon. The method: name the two systems before anything else. A letter goes from a sender to a receiver: two people, with pen and paper instead of a phone. Common language: say Hindi. Rules: envelope, address, post office, stamp, fee, wait. Every answer typed in chat is in there, as a component.

The one system doing all of it is the postal service. It sets the rules and runs the delivery. The postal service can be called an interface; the address never can.

## 08 The meme as an interface

> Sketch: A two-panel template: rejecting a 50-page document, approving one meme that explains it in 5 seconds. Shared context is the common language; the fixed panels are the rules.
>
> Caption: Two images: the I, Robot scene, and the Drake template.

In the I, Robot scene Will Smith asks a robot why it is so often biased and wrong; it answers, because you built and trained me. The Drake template rejects a 50-page document and approves one meme. The answer is **meme**.

- **Common language:** shared context. You laugh hardest if you have seen the scene.
- **Rules:** the template's fixed panels. Accusation, mirror, realization; or rejection, approval.
- **Why it spreads.** Richard Dawkins coined the word in *The Selfish Gene*: a unit of culture passed by imitation. It activates context the audience already has, so one image replaces an essay. Siddhant's claim: one of the highest-bandwidth cognitive interfaces ever invented.

## 09 ChatGPT: the screen is the first interface

> Sketch: A human, the ChatGPT screen, and an LLM running on a machine. The prompt goes in, the reply comes out. The screen is the graphical user interface, the UI. In the game, the Zoom chat was the UI.
>
> Caption: Systems, input and output first. Then the interface can be named.

Answers ranged from natural language to "the entire screen". Method first: the two systems are a human and an LLM (software that must run on a machine). Input: the prompt. Output: the reply. Common language: English. Rules: recall the game, where one tool, the Zoom chat, received input and passed it across.

Software calls its customers users (software and drugs are the only two industries that do). The interface between a user and a machine, made of graphics you click, type into and touch, is a **graphical user interface**, now simply the **user interface** (UI). In ChatGPT, the whole screen is. This is the first interface.

## 10 Behind the screen: the Inspect tool

> Sketch: Chrome's Network tab after typing hey and pressing send: a burst of entries, JavaScript, a conversation request naming the model, data coming back, frame.html, CSS files, and images after a refresh.
>
> Caption: Right click, Inspect, Network, clear, send.

Most people think the screen is all of ChatGPT. It is only the part that talks to you. You do not need to read the Network tab yet. The point: pressing send makes your machine send information on your behalf, at several levels: you to machine, machine to browser, browser to internet provider, and on to ChatGPT.

> If you cannot identify the systems behind an existing app, you cannot build one like it.

## 11 The boxes: where the UI actually sits

> Sketch: A stack, left to right: the machine, a MacBook; through the operating system to the browser, Chrome; to the UI, ChatGPT's screen; then over the internet to the company's machine at OpenAI. The UI is the last of three layers you pass through.
>
> Caption: Start from the minimum conditions to open ChatGPT at all. That fixes the order.

| Box | What it is | Example | Interface into it |
| --- | --- | --- | --- |
| 1 | The machine | MacBook Pro, iPhone, Android phone, any laptop | The **operating system**: macOS, iOS, Android |
| 2 | The browser: an application, not the UI | Chrome, Safari, Firefox | Command lines between machine and browser |
| 3 | The UI | ChatGPT's screen | The graphical user interface |
| 4 | The company's machine | OpenAI's machine, serving ChatGPT and the model | Section 12 |

A user never touches the UI directly. A keystroke becomes an electrical signal; the operating system lets you use the hardware; the machine opens the browser; the browser fetches the app; only then is there a UI. This applies to every app on the internet.

## 12 The second machine, and the second interface

> Sketch: Your MacBook with macOS, and OpenAI's machine with Linux on NVIDIA hardware. chatgpt.com is converted to an IP address, the address on the envelope. Different OS, different hardware: the bridge between them is the API.
>
> Caption: Two machines that may share nothing.

Typing chatgpt.com starts a trip. Your internet provider confirms a connection, then the name becomes an **IP address**: numbers, the most precise language machines share. It is the address on the envelope, and it leads to another machine, owned by OpenAI, listening for requests. The full routing: [how DNS works](https://howdns.works/).

Siddhant's is a MacBook Pro; OpenAI's might run Linux on NVIDIA hardware. Neither understands the other. The room named the bridge: the **API**, Application Programming Interface, the machine-to-machine interface.

## 13 HTML, HTTP, and the rules the room never wrote

> Sketch: Binary at the bottom, the one language every machine shares; Python, C++, Java and JavaScript above it. For the web: HTML is the common language, HTTP is the protocol. A request goes out, a response comes back, and every request stands on its own.
>
> Caption: Tim Berners-Lee, CERN: a global hypertext system.

Every machine, from laptops to AirPods, shares one language: **binary**. High-level languages sit on top and map down to it. Before the internet, every machine had its own language, so someone had to agree on a common one.

For the web that was Tim Berners-Lee at CERN. He built **HTML** (Hypertext Markup Language) as the common language for structuring pages, and **HTTP** (Hypertext Transfer Protocol) as the rules for moving them. Hypertext links to another page; linking every page to every other became the world wide web.

In the Network tab, the first entry after a refresh is a request (URL, method, status code) and a response, originally always an HTML page. One rule is built in: every request stands on its own, so the receiver needs no backstory. That is the protocol the room never wrote: what to send, who sends it, in what form, and how the response is read.

## 14 One abstraction, many APIs

> Sketch: API is the broad term. Over the internet: HTTP API. Saving files to storage: a file API such as FTP. Even your keyboard and your operating system.
>
> Caption: The kind depends on the environment.

Any two machines communicating need an API. Over the internet it is an **HTTP API**; you build your first one soon. The definition, applied six times:

| Two systems | Common language | Rules | The interface |
| --- | --- | --- | --- |
| The room and Siddhant as machine | The round two commands | One action per message, in order; nothing for the humans | The Zoom chat, as UI |
| Two people on a phone | German | Hello, wait, reply, state the reason | Language, etiquette and hardware together; never the wire alone |
| Sender and receiver of a letter | Hindi | Envelope, address, stamp, fee, delivery | The postal service |
| A meme maker and an audience | Shared context | The template's fixed panels | The meme |
| A human and an LLM | English and about 94 others | Type, click, send, read | The GUI: the whole screen |
| Your MacBook and OpenAI's machine | Binary, then HTML | HTTP | Web UI and HTTP API |

## 15 From the Q&A

> Sketch: Siddhant's first app was built for Android. Most users turned out to be on iOS: different OS, different hardware, so the interface had to be built differently.
>
> Caption: Layers below the UI decide what the UI can do.

- **Do layers 1 and 2 matter if I only build the UI?** (Neha Agrawal) Sometimes not; often yes. For deeper hardware control, they decide what your UI can and cannot do.
- **Is the common language the interface?** (Swasti) No. Establishing it is step one of building one.
- **Where do binary and Python come in?** (Saiteja) Binary is the one language a macOS and a Linux machine are guaranteed to share. Assembly maps a handful of commands to zeros and ones, like the round two list; each language above abstracts further, up to English.
- **Do I need HTML and CSS for the code track?** (Mohit) No. Python throughout, with libraries that translate it into HTML, CSS and JavaScript. The one exception is SQL, in the database lecture.
- **How do I find 10 people for my manual MVP?** (Hardik) Finding them is the exercise. If you cannot find 5 to 10 people for whom the problem is painful, pick a different observation.
- **My hypothesis keeps changing.** Good. If it is not changing, you are not learning. Log each change and its cause; the log is part of a good Assignment 1.

## 16 What to do next

1. **Replay round two properly.** Using only the command list, write the full ordered sequence one point of contact would have sent to draw the smiley. Every message must be a valid command.
2. **Inspect one app you use daily.** Inspect, Network, clear, do one action, screenshot. Name three kinds of file that came back.
3. **Draw the boxes for that app.** Machine, operating system, browser, UI, the company's machine. Label the interface between each pair; leave a question mark where you do not know yet.
4. **Code track: finish the [Big Binary Python](https://courses.bigbinaryacademy.com/learn-python/) exercise.** The one prerequisite for Lecture 3.
5. **Keep [Assignment 1](https://100x-curriculum.vercel.app/c8/module-2/what-to-build/assignment-1) moving** (due Fri 9 Oct), and log every change to your observation and hypothesis, with what caused it.

**Words from this lecture**

- **Specific knowledge**: What you do better than anyone and cannot hand to a stranger as a rule or a judgment.
- **Common language**: A vocabulary both systems understand. Step one of an interface, not the interface.
- **Protocol**: The rules both sides follow: who speaks, in what order, in what form.
- **Interface**: The boundary, bridge, or point of interaction where two separate systems meet and communicate.
- **GUI, UI**: The interface between a user and a machine, made of graphics you click, type into and touch.
- **Operating system**: The interface that lets a human use a machine's hardware.
- **IP address**: The numeric address of a machine on the internet; the envelope's address for websites.
- **API**: The interface between two machines. HTTP API when the medium is the internet.
- **HTML**: The common language for structuring web pages.
- **HTTP**: The protocol for requests and responses between machines on the web.
- **Binary**: Zeros and ones: the only language every machine shares.
- **Meme**: A unit of culture spread by imitation: shared context plus a template's fixed rules.

Keep this

An interface is not a wire, a language, or a screen. It is whatever lets two systems that do not understand each other meet and communicate, and you build one from two things: a common language, and a set of rules both sides follow. The UI is the first interface you meet: between a human and a machine. Behind it sit more systems (hardware, operating system, browser), every pair joined by its own interface.
