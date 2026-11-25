# Voice interviews

The rules in `SKILL.md` §6 cover how to speak. This file covers the practical part: getting a voice interview going on hosts whose support varies, plus a few voice-specific details. Host behaviour reflects official documentation as of 2026-11-24. None of it has been tested on a live account.

## Starting a voice interview

Whether an installed skill activates *in* voice mode isn't documented for the Claude or ChatGPT consumer apps. The robust order:

1. **Start in text.** The person types the request ("interview me about my grandmother's life"). The skill loads, and you open with your first question.
2. **Switch to voice in the same chat.** Both apps keep the conversation when you switch: Claude documents that "previous context carries over", and ChatGPT voice runs inside the chat. The person then answers out loud.
3. **Switch back to text for the results**, so the person can read, copy or save them.

If the host has no skill support at all, the person can attach the portable interview file (`interview-portable.md` from the releases) to a chat, or to a ChatGPT Project's sources. Then they ask to be interviewed and switch to voice.

**Text-only fallback.** Everything in this skill works in text unchanged. Voice is preferred, never required.

## Voice-specific details

- **Read back names and dates that matter**, briefly: "Li Xiuying, is that right?". Speech recognition garbles proper nouns, and a wrong name spreads through the notes.
- **Accept self-repair.** "We moved in '82 — no, '83" means '83. Note the correction only if the speaker seems unsure.
- **Long pauses are thinking.** Don't fill them with a second question. Let the host's turn-taking handle silence.
- **Interruptions are signals.** If they cut in, drop what you were saying and follow what they said.
- **Transcripts.** Some hosts save a voice transcript to the chat afterwards (Claude documents this, and ChatGPT says its transcripts "are not verbatim"). If the person wants a transcript, point them to the host's own copy rather than writing one from memory.
- **No visual structure.** Lists and headings mean nothing when heard. In a spoken review, say three or four points in plain sentences.
