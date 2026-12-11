# System Blueprint (_a.k.a._ "Design Doc")

## TNPG:

## project:

## Target ship date: {2026-06-xx}

---

#### roster:

| Name | Email | Primary Role | Secondary Role |
|Dean Langley|deanl19|PM|JS|
|Ehan Khan|mohammadk109|API|HTML/FLASK|
|Caroline Them|carolinet19|DB/SQL|JS|
|Bryan Li|bryanl181|HTML/FLASK|API|

---

# Summary

A song guessing game application.

## Problem Being Solved

Music discovery and trivia games are often locked behind paid subscriptions, complex accounts, or rigid playlists that do not let groups play together casually. For music fans, musicians, or group leaders running an ice-breaker, there is no lightweight web app that combines short audio clips, lyrics, and artist background into a quick guessing loop while tracking personal progress over time.

Our app solves this by pairing Deezer (song clips, titles, and artist photos), LRCLIB (lyrics), and MusicBrainz (artist country info) inside a Flask and SQLite web app. Players can hear a clip, submit a guess (with forgiving text normalization handled server-side), learn details about the artist afterward, and—when logged in via Flask sessions—view past rounds and scores to track improvement.

## Target Users

Music-inclined people who want to test their knowledge of music or play a fun music game with their friends.

Who will use this system?

- Musicians

---

- Regular people that like music

---

- Regular people that like music

---

- Group leaders that want to use this app as an ice-breaker

---

- Anyone music-inclined that wants to play a music guessing game

---

## Why This Project Matters

## Music is one of the fundamental aspects of humanity. Virtually no culture exists that doesn’t have a tradition of music and in many ways music becomes one of the most unifying aspects of human life. It is that sense of unity that we seek to harness. Our app allows its users to play a fun music guessing game in a fun and engaging manner.

# Minimum Viable Product (MVP) Scope

Music is one of the fundamental aspects of humanity. Virtually no culture exists that doesn’t have a tradition of music and in many ways music becomes one of the most unifying aspects of human life. It is that sense of unity that we seek to harness. Our app allows its users to play a fun music guessing game in a fun and engaging manner.

## Core Features (Required for Final Submission)

Features that **must** be completed:

1. Music listening
2. Game elements
3. Information about the artist
4. Log in, and storing of user data

## Stretch Features (Only if MVP is Complete)

1. Allow changing the pool of songs and adding custom songs
2. A basic rhythm game on the js

## Explicit Non-Goals

- No Kanye API
- Spotify clone
- Hosting music

Features intentionally excluded:

- Kanye API
- ***

# Technology Stack

| Layer              | Selected Tool  |
| ------------------ | -------------- |
| Backend Framework  | Flask          |
| Frontend Framework | Jinja and js   |
| Database           | SQLite         |
| Authentication     | Flask sessions |

## Why This Stack Was Chosen

Flask allows us to serve a simple but effective website via python. This is what we are used to and this is what makes the most sense.
Javascript will be used to create animations and other interactive elements.
SQLite is a reliable tool for databases and …

---

# Team Ownership Plan

Each member must own meaningful deliverables.

| Team Member        | Primary Ownership | Secondary Ownership | Specific Deliverables                      |
| ------------------ | ----------------- | ------------------- | ------------------------------------------ |
| Dean Langley       | PM                | JS                  | rthm.js func.js.                           |
| Bryan li           | API               | HTML/flask          | Index.html, style.css, serve.py,           |
| Caroline Tham      | DB/SQl            | Javascript          | Write db.py that handles our db/sql        |
| Mohammad Ehan Khan | HTML/flask        | API                 | API interfacing functions py file (api.py) |

---

# Component map

{Insert your mermaid(or equivalent)-generated diagram here}

# Site map

{Insert your mermaid(or equivalent)-generated diagram here}
eg...

```
Landing Page
   ↓
Login / Register
   ↓
Dashboard
   ├── Feature A
   ├── Feature B
   └── Profile
```

## Key User Stories

### eg0

As a \***\*\_\_\*\***, I want to \***\*\_\_\*\*** so that...

### eg1

As a \***\*\_\_\*\***, I want to \***\*\_\_\*\*** so that...

### eg2

As a \***\*\_\_\*\***, I want to \***\*\_\_\*\*** so that...

# Database Design

| Column             | Primary Ownership | Secondary Ownership | Specific Deliverables                      |
| ------------------ | ----------------- | ------------------- | ------------------------------------------ |
| user_id            | PM                | JS                  | rthm.js func.js.                           |
| Bryan li           | API               | HTML/flask          | Index.html, style.css, serve.py,           |
| Caroline Tham      | DB/SQl            | Javascript          | Write db.py that handles our db/sql        |
| Mohammad Ehan Khan | HTML/flask        | API                 | API interfacing functions py file (api.py) |

# Testing Plan

{Delineate here your plan for testing each component}

# Timeline

## day0 Goals:

## ...

## dayX Goals:

## Internal Deadlines:

{List milestones your team has identified, in the order they must be completed. Set a target completion date for each.}

# Completion Criteria (_a.k.a._ "Definition of 'Done'")

Project is considered complete when all of the following are true:

1.
1.
1.

# Open Questions

{Delineate anything undecided here}

# Appendix

{Any relevant info that is useful but would have interrupted narrative flow above, or cluttered the information portrayed}

# Other

{Put here anything that did not sensibly fit under above headings. This section will inform evolution of SoftDev.}
