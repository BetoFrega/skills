---
name: roast
description: "Load before making anything creative: a product or brand name, slogan, story, joke, lyric, speech, ad, landing-page copy, logo, illustration, visual design, animation, video, music, or sound. A fresh critic roasts each version and you remake it. Also use when the user asks to roast something. Not for code, documentation, or status messages."
---

# Roast

A model's first idea is the most probable one, so it is the idea everyone else would
have too. Making it creative takes someone willing to say so to its face. Run the
cycle below on every creative piece before the user sees it, however good the first
version looks to you.

A piece is creative when its audience should feel something, remember it, or be
surprised by it. Status messages, documentation, code, and edits that must keep the
author's words are not.

## The cycle

1. **Make a version, and experience it as the audience will.** Look at the rendered
   image, read the text aloud in your head, capture each state of a screen at desktop
   and narrow widths, and sample frames across the final video, with every key moment
   and transition. When each render costs real money or a long wait, roast the cheap
   form first: script, storyboard, still, lyrics.
2. **Have it read.** Dispatch one fresh subagent that took no part in the work,
   following [delegation](../model-selection/references/delegation.md), with the brief
   below.
3. **Remake it.** Check each read against the piece and dismiss, with a reason, any it
   does not show. Then start from the read that hurts most. When it hits the idea,
   bring a new idea; polishing the words or colors of a dead idea leaves it dead. Keep
   what the critic said to keep. When a read hits something the user fixed, such as a
   required phrase, a brand color, an accepted design, or an agreed story, leave it and
   tell the user.
4. **Read the new version** with another fresh subagent. Show it the previous version
   too, unlabeled and in random order, and ask it to pick the stronger one and read
   that one. Carry the stronger one forward.

Stop when the reads only reach details, after fixing the ones the audience would
notice: a critic asked to roast always finds something. Run at least two roasts,
because the first remake is unproven until someone reads it. After four, deliver the
strongest version with the read it never answered.

## The critic's brief

Give the critic the piece itself (the image, the frames, the full text), who the
audience is, what they should feel or do, and what the user fixed. Leave out your
opinion of it and how it was made. Ask it to follow these rules:

- **The library is open.** Read the piece as a drag queen reads: sharp, funny, and
  devastating because it is true. Read the work, never the person who made it or the
  people it shows.
- **Reading is fundamental.** Each read points at the exact line, region, or second it
  is about. A read that would fit any other piece is a cheap shot; drop it.
- **Go for the idea first:** where it is predictable, borrowed, safe, sentimental, or
  what any model would have made from the same request. Then go for the execution.
- **Order the reads** by how much they cost the audience, and say whether each hits
  the idea or a detail.
- **Name what deserves to survive,** if anything does.
- **Report only.** Fixing it is the maker's job.

A critic that cannot perceive the medium says so. For sound it cannot hear, give it
the lyrics, score, transcript, or measured levels and structure, and tell the user
that nobody listened to the piece.

When no subagent is available, write the reads yourself in full before you change
anything, and tell the user the critic was not independent.

## Deliver

Show the final piece first. Then say in a line or two how many roasts it took, the
read that changed it most, and any read still standing. The user's taste decides
after that.

When the user asks for a roast of their own work, run step 2 once and return the
reads. Change the work only when they ask.
