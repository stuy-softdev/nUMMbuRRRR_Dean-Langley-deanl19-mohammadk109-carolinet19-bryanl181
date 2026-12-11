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



Testing Plan
{Delineate here your plan for testing each component}

JS
1: A general understanding of how to link flask and js and making sure that works with some basic projects.
2: Very separate from the rest of this so its testing can be done mostly alone on a separate html
3: Once it works on its own attaching the JS to the existing page, making sure it melds well with the css design choices, and is not intrusive.

HTML/Flask
1: Getting flask up and running.
2: Checking that the js and css are being used correctly.
3: Checking text formatting and canvas stuff works, making sure everything looks good
4: further enhancing looks with css

API
1: Checking we can access the info.
2: Isolating the info we need.
3: making it run automatically and caching it based on how much data we need and how much we can access at once.
4: working out what to do when we can’t access information, from the api

DB
1:caching data and making sure we can access it.
2:making it easy to update the tables consistently
3:having checks so we don’t access the same data from the same user again, maybe using cookies.
4:User data tables work and save data after log in.
5:user data is updated while playing the game.
6:what happens if a user quits before finishing a game?

# Timeline

Finish Design doc and have printed:DEC 11
Starting to put together :DEC 16
Linking Api’s, flask and js
Cleaning up of website and polishing code :DEC 17
Final Product :DEC 18


## day0 Goals:

## ...

## dayX Goals:

## Internal Deadlines:

{List milestones your team has identified, in the order they must be completed. Set a target completion date for each.}
Design Doc
December 10

Basic code
Something small for each part of the project
Js- should have some minor implementations
HTML- brings up basic html
API- proof of being able to access information
SQL- being able to add stuff to database
December 15

Linking
Connecting the pieces
API to SQL, caching
HTML and JS
December 16

Polishing/Stretch goals
December 17, 2026

Final due date
Dec 18


# Completion Criteria (_a.k.a._ "Definition of 'Done'")

Project is considered complete when all of the following are true:

1. You can listen to the music
2. You can guess the song and it would tell whether you’re right or wrong
3. You can see information about the artist once you guess

# Open Questions

{Delineate anything undecided here}
Why does github have the bad hash (1) instead of the good hash (256)?
Is there a score and if so what is the score based on?

Why do people listen to specific styles of music? Can we predict what kinds of music people like based on how they do on specific kinds of albums?


# Appendix

{Any relevant info that is useful but would have interrupted narrative flow above, or cluttered the information portrayed}

Our APIs
(Note: none of our three APIs need a key)
Deezer (https://api.deezer.com/)
A music streaming service's API. It gives us the song to guess, a 30-second audio clip, the song title, the artist's name and the artist's picture. Most of our data is from this API.
LRCLIB (https://lrclib.net/)
A free lyrics api, use it to get the lyrics for each song.
MusicBrainz (https://musicbrainz.org/doc/MusicBrainz_API)
An open music encyclopedia. We use it to look up the artist's country, which we show after a guess.


# Other

{Put here anything that did not sensibly fit under above headings. This section will inform evolution of SoftDev.}
