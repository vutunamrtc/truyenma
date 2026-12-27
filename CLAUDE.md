# Ghost story video workspace

This folder makes Vietnamese ghost-story videos. For any request to write, make, continue or edit a story or video, read
`.agents/skills/ke-chuyen-ma/SKILL.md` and follow it.

- The user is likely a beginner: reply in their language, avoid jargon, and run the commands yourself.
- Scripts are in `.agents/skills/ke-chuyen-ma/scripts/`. Put each story in `du-an/<ten-truyen>/`. Do not edit the skill itself for one story.
- Python: use `~/.ke-chuyen-ma/env/Scripts/python.exe` on Windows, `~/.ke-chuyen-ma/env/bin/python` on Mac.
- If something is missing, run `doctor.py` from the scripts folder. If it still reports missing items, have the user run `CAI-DAT-WINDOWS.bat` (Mac: `bash cai-dat/mac.sh`) and restart this app.
- Voice and rendering run on this computer and take minutes. Use a long timeout or run them in the background.
- Look at the frame sheets before delivering. If you cannot view images, say so and ask the user to check them.
- When done, give the full path of the finished video.
