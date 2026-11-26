---
title: 1.7 Check yourself · How does sand do maths?
page: https://100x-curriculum.vercel.app/c8/module-2/first-principles/01-sand-to-screen/check-yourself
file: c8/module-2/first-principles/01-sand-to-screen/check-yourself.html
about: Chapter 1 · sand to bits Lesson 7 of 7 · 2 min
taken: 2026-11-27
site_commit: 4fd0f0d
words: 283
---

# Check yourself

Answer each one in your head, then open it.

**Why does it matter that a transistor is opened by electricity?**

Because its output is also electricity, so one transistor can open the next. That is what lets them form circuits.

**With switches worth 4, 2 and 1, which number is 101? How many numbers can three switches show?**

4 + 1 = 5. Three switches show eight numbers, 0 to 7.

**Two switches in a row let current through only when both are on. Which digit of an addition is that?**

The carry digit.

**How does a loop of two transistors keep a 1 after the input is removed?**

Each one's output holds the other one's gate open, so the loop keeps itself on.

**Words you now own**

- **Transistor**: A gate on a wire, opened and shut by electricity.
- **Bit**: One 1 or 0. A chip holds it in a loop of two transistors.
- **Byte**: Eight bits in a row: a number from 0 to 255.
- **Binary**: Writing numbers with only 1 (on) and 0 (off).
- **Adder**: A small circuit of switches whose output is the sum of its inputs.
- **Processor**: The chip's calculator: many adders packed together.
- **Program**: A list of instructions stored as ones and zeros.
- **Clock**: The tick on which the chip does its next instruction.

## In your build

[Lecture 2](https://100x-curriculum.vercel.app/c8/module-2/lecture-02-what-is-an-interface/notes#s11) drew the boxes behind every app, and box 1 was the machine. This chapter opened box 1. Every row your app saves and every token a model sends back is these switches, flipped in the right order. The next seven chapters stack layers on top of them.
