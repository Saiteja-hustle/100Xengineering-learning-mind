---
title: Chapter 1: How does sand do maths?
summary: Course chapter 1 (sand to bits, 7 lessons, about 15 min): transistor, bit, byte, binary, adder, processor, program, clock, and Principle 1.
updated: 2026-11-27
written_by: Claude Opus 5.5
approved_by: Siddhant, 2026-11-27
---

# Chapter 1: How does sand do maths?

Chapter 1 of From Sand to Language Models, "sand to bits": 7 lessons, about 15 min. [Course page, The course](../../raw/course/index.md#the-course)

It answers: how does sand do maths? Melt sand, grow a crystal, carve it with light, and it can add. [Course page, The course](../../raw/course/index.md#the-course)

Every row your app saves and every word a model writes back is tiny switches flipping. This chapter builds the switch. [1.1](../../raw/course/01-sand-to-screen/index.md)

## The lessons, in order

- [1.1 Transistors: a switch made of sand](../../raw/course/01-sand-to-screen/index.md): electricity opens a transistor, and what comes out is electricity, so one transistor can open the next. A phone chip holds tens of billions of them.
- [1.2 Ones and zeros](../../raw/course/01-sand-to-screen/ones-and-zeros.md): line up switches worth 1, 2, 4, 8; eight bits make a byte, any number from 0 to 255. A is 65, because we all agreed it would be.
- [1.3 The carry: two switches in a row](../../raw/course/01-sand-to-screen/two-switches-in-a-row.md): current gets through only when both are on, exactly the carry digit. One more small circuit gives the other digit, and together they make an adder.
- [1.4 An adder: switches that do sums](../../raw/course/01-sand-to-screen/be-the-adder.md): in the chip, nobody does the maths; the answer is wherever the current ends up. Subtracting is adding a negative number; multiplying is adding again and again.
- [1.5 Memory: a loop that remembers](../../raw/course/01-sand-to-screen/a-loop-that-remembers.md): two gates in a loop each hold the other open, so the loop keeps a 1 after the input is gone. Billions of these loops are its memory.
- [1.6 Programs and the clock](../../raw/course/01-sand-to-screen/programs-and-the-clock.md): a program is a list of instructions written as ones and zeros; a clock ticks billions of times a second, and on each tick the chip does the next instruction.
- [1.6, Principle 1](../../raw/course/01-sand-to-screen/programs-and-the-clock.md): Atoms make electricity. Electricity flips. Transistors speak in ones and zeros.
- [1.7 Check yourself](../../raw/course/01-sand-to-screen/check-yourself.md): questions on the chapter. It opens box 1, the machine, from the boxes Lecture 2 drew behind every app.

## Words it names

- Transistor: a gate on a wire, opened and shut by electricity. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Bit: one 1 or 0. A chip holds it in a loop of two transistors. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Byte: eight bits in a row: a number from 0 to 255. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Binary: writing numbers with only 1 (on) and 0 (off). [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Adder: a small circuit of switches whose output is the sum of its inputs. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Processor: the chip's calculator: many adders packed together. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Program: a list of instructions stored as ones and zeros. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)
- Clock: the tick on which the chip does its next instruction. [1.7](../../raw/course/01-sand-to-screen/check-yourself.md)

See also: [About the course](about-the-course.md), [Chapter 2](02-how-a-machine-remembers.md), [Lecture 2](../lectures/lecture-02.md)
