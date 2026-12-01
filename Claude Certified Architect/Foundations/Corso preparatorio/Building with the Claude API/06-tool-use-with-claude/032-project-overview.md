# Project overview

[← Indice del corso](../README.md)

**Sezione:** Tool use with Claude · **Lezione 32 di 85**

[Lezione originale](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api/287751) · Fonte acquisita il 29 novembre 2026.

## Scheda del corso

We're going to build a practical project that teaches Claude how to set reminders for future dates. This might sound simple at first, but it reveals several interesting challenges that we'll solve using custom tools.

![](../../_assets/image/b5888e0d87af9c8744e6.png)

The goal is straightforward: we want to be able to tell Claude "Set a reminder for my doctor's appointment. It's a week from Thursday" and have Claude respond with "OK, I will remind you." But to make this work, we need to address some limitations in how Claude handles time and reminders.

## Why This Is Challenging

While Claude knows the current date, there are three specific problems we need to solve:

- **Limited time awareness:** Claude might know the current date, but not the exact time
- **Date calculation issues:** Claude doesn't always handle time-based addition well, especially when looking many days into the future
- **No reminder capability:** Claude doesn't know how to set a reminder - it has no built-in mechanism for this

Each of these limitations represents a gap between what Claude can do naturally and what we need for our reminder system. Tools are how we bridge these gaps.

## Tools We Need

![](../../_assets/image/b4556f6800dce7059bbe.png)

We'll create three separate tools to handle each challenge:

- **Get the current date time:** Claude needs to know the current date and time precisely
- **Add duration to date time:** Claude isn't perfect with date time addition, so we'll give it a reliable tool for this
- **Set a reminder:** We need a way to actually set a reminder in the system

We'll implement these tools one at a time, starting with the simplest one. This approach lets us understand how tool calling works before building more complex functionality. By the end, Claude will be able to handle natural language requests like "remind me in a week" by combining these tools to calculate the exact time and set the reminder.

This project demonstrates a key principle of working with AI: when the model has limitations, we extend its capabilities through tools rather than trying to work around those limitations in our prompts.

## Contenuto parlato del video

Testo ricavato dalla traccia inglese dei sottotitoli; i tempi indicano la posizione nel video. [Sottotitoli originali SRT](../../_assets/caption/80aef74ef2a5872712ff.srt). Il testo non descrive elementi esclusivamente visivi e può contenere errori dei sottotitoli.

**00:00** — To learn more about tools, we are going to set ourselves a little goal. This is going to be a small project that we implement inside of a Jupyter notebook. We are going to try to teach Claude how to set reminders that occur at some point in time in the future. This is going to require us to implement several different tools. And right now, we're just going to focus on one tool at a time, but just know that we're going to eventually have to deal with multiple tools. So I want to eventually be able to send a message to Claude of something like, set a reminder for my doctor's appointment, it's a week from Thursday. And I want Claude to respond to something like, okay, I will remind you at that point in time. When

**00:36** — you first look at this task, you might think it seems really easy, but it turns out that there are actually several different challenges that we're going to need to tackle, and we're going to solve all of them through the use of tools. So in particular, Claude does know the current date. In other words, if you open up a prompt right now, you could ask it what the current date is and it will give you an exactly correct answer. However, Claude doesn't always know the exact time of day. So if we were to ask Claude to do something like set a reminder for 24 hours from now and expecting it to be exactly 24 hours, Claude doesn't really know what 24 hours from now actually is because it doesn't

**01:14** — know the current time. Secondly, Claude does not always perfectly handle time-based addition. So if I were to ask it, what is 379 days from January 13, 1973? Claude will very often give you the correct answer, but sometimes it will get that addition incorrect. And finally, Claude just doesn't know what it means to set a reminder, as no concept of it. It does know conceptually what setting a reminder is, but there's no mechanism inside of Claude whatsoever for setting reminders in the future. To solve each of these issues, we are going to make a dedicated tool.

**01:49** — So we have three issues right here. We are going to make three separate tools, one at a time. Here's what each tool is going to do. We're going to have a very simple tool that we're going to get started with. It's going to help us understand what tool calling is all about. Its only job is to get the current date time. So that means the current date plus the time. The second tool we will make will add a duration to a date time. So this will allow us to say something like take the current date and add 20 days to it and what would the resulting day be. And then finally, we will make a reminder setting tool as well.

[← Precedente](031-introducing-tool-use.md) · [Successiva →](033-tool-functions.md)
