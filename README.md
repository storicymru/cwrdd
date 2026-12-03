# Cwrdd

Cwrdd (Welsh for "meet") is Stori Cymru's own scheduling app – the booking pages at https://cwrdd.stori.cymru. It is the open-source scheduler
[Cal.diy](https://github.com/calcom/cal.diy) (MIT licence) with our name, logo and house rules applied.

This repository holds only **our changes and the build recipe** – not Cal.diy itself.

| File | What it is |
|---|---|
| `patches/stori-branding.patch` | The source changes: our logos, 24-hour times only (no 12h/24h switch), and the name settings |
| `brand/` | Logo and icon files copied into the app |
| `apply-branding.sh` | Applies the patch and copies the brand files into a Cal.diy checkout |
| `CAL_REF` | The Cal.diy commit we build from |
| `.github/workflows/build.yml` | Builds the finished image on GitHub and stores it in this repository's packages |

**To make a new build:** push a tag named `build-<date>` (for example `build-2026-11-26`); GitHub builds the image and
stores it as `ghcr.io/storicymru/cwrdd:<date>`. To move to a newer Cal.diy, put its commit in the `CAL_REF` file first.
If the patch no longer fits, the build stops at "Apply Stori Cymru branding" and the patch needs updating.

**Email images** (`brand/mail/`) are served publicly from Stori Share (https://share.stori.cymru/brand/cwrdd-mail-*.png),
because Cwrdd itself is office-only and mail apps can't load images from it. If you change one, copy it to
`/share/Container/stori-share/public/brand/` on the NAS as well. The serif title font in link previews is Noto Serif
Display (SIL Open Font Licence).

The running copy lives on the NAS (`/share/Container/meet`). No passwords or keys are kept here.

## Settings on the NAS

- `STORI_HOST_INVITE_EVENT_TYPES` in `/share/Container/meet/.env`: event type ids (comma-separated) whose bookings go to another calendar (e.g. Stori Cymru-Creative) but should also be put in the host's own calendar. Studio Photography (9) is listed; Studio Hire (12) is not, so hires only fill the studio calendar.
- Link-preview cards use Basic Sans, the brand typeface. The font files are not in this public repo: they sit on the NAS in `/share/Container/meet/fonts/` and are mounted into the app's `public/fonts/`. Without them the cards fall back to Inter. Caddy only serves them to the office network.
- `STORI_OPTIONAL_INVITES` in the same `.env`: `<event type id>:<email>` pairs, comma-separated. Each booking of that event type also invites that person as an optional guest on the calendar entry (for example Iago's partner on Iago meetings).
