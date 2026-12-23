"""Builds privacy.html and terms.html (Stori Cymru's public policies) from the text below.
Served by Caddy at cwrdd.stori.cymru/privacy and /terms from /share/Container/scpm/https/data/legal on the NAS."""
import html, re
UPDATED = "23 December 2026"
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)
def render(md):
    out, lines, i = [], md.strip().split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("## "): out.append(f"<h2>{inline(l[3:])}</h2>")
        elif l.startswith("- "):
            out.append("<ul>")
            while i < len(lines) and lines[i].startswith("- "): out.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            out.append("</ul>"); continue
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
            out.append("<table>")
            for n, r in enumerate(rows):
                tag = "th" if n == 0 and any(r) else "td"
                if n == 0 and not any(r): continue
                out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in r) + "</tr>")
            out.append("</table>"); continue
        elif l.strip(): out.append(f"<p>{inline(l)}</p>")
        i += 1
    return "\n".join(out)
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Stori Cymru</title>
<meta name="description" content="{desc}">
<link rel="icon" href="https://cwrdd.stori.cymru/favicon.ico">
<style>
@font-face{{font-family:"Basic Sans";src:url("/fonts/BasicSans-Regular.otf") format("opentype");font-weight:400;font-display:swap}}
@font-face{{font-family:"Basic Sans";src:url("/fonts/BasicSans-Bold.otf") format("opentype");font-weight:700;font-display:swap}}
body{{margin:0;background:#efebe5;color:#1e1f21;font:17px/1.6 "Basic Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
.top{{max-width:760px;margin:28px auto 0;padding:0 16px;display:flex;justify-content:space-between;align-items:center;box-sizing:border-box}}
.top img{{width:128px;height:auto}}
.pill{{min-height:36px;display:inline-flex;align-items:center;font-size:14px;text-decoration:none;color:#1e1f21;border:1px solid #e2ddd5;background:#fbf9f6;border-radius:9999px;padding:4px 16px}}
main{{max-width:760px;margin:18px auto 0;background:#fff;border:1px solid #e2ddd5;border-radius:18px;padding:36px 40px;box-sizing:border-box}}
h1{{font-weight:700;font-size:40px;line-height:44px;letter-spacing:-0.01em;margin:0 0 4px}}
h2{{font-weight:700;font-size:23px;line-height:1.3;margin:36px 0 8px}}
.date{{color:#5f6063;margin:0 0 24px;font-size:15px}}
a{{color:#a8242a}}
ul{{padding-left:22px}} li{{margin:6px 0}}
table{{border-collapse:collapse;width:100%;margin:14px 0;font-size:16px}}
th,td{{text-align:left;vertical-align:top;padding:9px 12px;border-bottom:1px solid #e2ddd5}}
th{{background:#fbf9f6;font-weight:700}}
td:first-child{{width:38%}}
footer{{text-align:center;margin:24px 0 44px;font-size:14px;color:#5f6063}}
@media(max-width:640px){{main{{margin:14px 0 0;border-radius:0;border-left:0;border-right:0;padding:28px 16px}}td:first-child{{width:auto}}table{{font-size:15px}}h1{{font-size:32px;line-height:36px}}}}
</style></head><body><div class="top"><a href="/book"><img src="https://share.stori.cymru/brand/logo-red.png" alt="Stori Cymru"></a><a class="pill" href="/book">Book a time</a></div><main>
<h1>{title}</h1><p class="date">Last updated {updated}</p>
{body}
</main><footer>Stori Cymru, North Dock, Llanelli · <a href="/privacy">Privacy Policy</a> · <a href="/terms">Terms of Use</a></footer></body></html>
"""
PRIVACY = """
This policy explains what personal information Stori Cymru collects, why, who sees it, how long we keep it and your rights. It covers everything we run, including our website, our booking pages (Cwrdd), our file-sharing links (Stori Share), our review tool (Adborth) and our digital business card.
## Who we are
Stori Cymru is a bilingual video and photography production company based in Llanelli. We decide how your information is used, so we are the "controller" under UK data protection law.
| | |
| Business name | STORICYMRU CYF, trading as Stori Cymru (company number 12163322, registered in Wales) |
| Address | World Horizons, North Dock, Llanelli, SA15 2LF |
| Contact for privacy questions | [info@stori.cymru](mailto:info@stori.cymru) |
This policy covers:
- **stori.cymru** – our website and its enquiry forms
- **Cwrdd** (cwrdd.stori.cymru) – our booking pages for meetings, shoots and sessions
- **Stori Share** (share.stori.cymru) – links we send you to download files
- **Adborth** – our tool for reviewing and commenting on edits
- **Our digital business card** (card.stori.cymru)
- **Email, phone calls and meetings** with us, and the projects we deliver for you
## What we collect
We collect only what we need to talk to you, plan and deliver your project, and run the business.
| Where | What we collect |
| Enquiry forms on stori.cymru | Your name, organisation, email, phone number and what you tell us about your project |
| Booking a meeting or shoot (Cwrdd) | Your name, email, phone number, the time you choose, where you'd like to meet (including an address if you give one), your notes, and your preferred language |
| Download links (Stori Share) | When a link is opened and files are downloaded, and the internet address (IP address) of the device used, so we can see that files arrived and keep links secure |
| Reviewing edits (Adborth) | Your name, email and the comments you leave on an edit |
| Our digital business card | The details you choose to share with us, such as your name, email, phone number and organisation |
| Email, calls and messages | What you send us, and the date and time. Calls to our office numbers may include voicemails and call recordings |
| Meetings | When you agree, notes, recordings and transcripts of our meetings, used to capture your brief accurately |
| Projects we make with you | Footage, photographs and sound recordings of the people who appear in them, and release forms where needed |
| Proposals, contracts and invoices | Contact and billing details for you or your organisation |
We don't ask for special category information (such as health or religious beliefs). If it comes up in a project, for example in an interview, we handle it with extra care and only with the person's agreement.
## Why we use it
UK data protection law says we need a lawful reason for each use. Ours are below.
| What we use it for | Our lawful reason |
| Replying to enquiries and preparing proposals | Steps you ask for before a contract |
| Booking, confirming and reminding you about meetings and shoots | Steps before a contract, or our contract with you |
| Delivering your project, sharing files and collecting feedback | Our contract with you |
| Invoicing and keeping financial records | Legal obligation (tax and accounting law) |
| Following up on enquiries and keeping in touch with people we've met | Legitimate interests: running and growing our business. You can ask us to stop at any time |
| Recording meetings and calls | Legitimate interests (an accurate record of your brief), and we tell you first |
| Filming and photographing people for a project | Consent from the people who appear, usually through a release form, or our contract with the client |
| Keeping our systems secure and preventing misuse | Legitimate interests |
We don't use your information for automated decisions about you, and we never sell it.
## Who we share it with
We never sell or rent your information. We share it only with services that help us run the business, under contracts that require them to protect it, and with others only where the law requires.
| Service | What it does for us |
| Google Workspace | Email, calendars and documents |
| Zoom and Microsoft Teams | Video meetings you book with us |
| Cloudflare | Our website, domain and online forms |
| PandaDoc | Proposals and contracts you sign |
| Xero | Invoices and accounts |
| Slack | Messages within our team |
| Frame.io | Reviewing edits, for some projects |
| Otter.ai | Meeting notes and transcripts, when used |
We may also share information with our accountant, insurers or legal advisers, with freelancers working on your project (only what they need), and with authorities where the law requires it.
## Where it's stored
Most of what we hold, including bookings, project files, footage and our client records, is kept on our own servers in our Llanelli office, not in a public cloud. Access is limited to our team, protected by passwords and two-step sign-in, and backed up regularly.
Some of the services listed above store information outside the UK, mainly in the European Union and the United States. Where they do, we rely on the safeguards UK law allows, such as the UK's adequacy decisions, the UK–US data bridge, or standard contract clauses.
## How long we keep it
We keep information only as long as we need it, then delete it or make it anonymous.
| Information | How long |
| Enquiries that don't go ahead | Contact details removed 6 months after we close the enquiry |
| Booking records | 1 year after the meeting or shoot |
| Client and project records | 6 years after the project ends, for tax and legal reasons |
| Invoices and accounts | 6 years, as tax law requires |
| Footage and photographs | As agreed in your contract, or until you ask us to delete them |
| Download link records | Until the link expires or is removed |
| Meeting recordings and transcripts | For as long as we need them for your project. You can ask us to delete them at any time |
| Backups | Overwritten in rotation |
## Cookies
Our booking pages, download links and review tool use only the cookies they need to work, for example to remember your time zone or keep you signed in. They don't track you across other websites, and we don't use advertising cookies.
## Your rights
You can ask us to:
- give you a copy of the information we hold about you
- correct anything that's wrong
- delete your information, where we don't need to keep it
- stop or limit how we use it, including for keeping in touch
- give you your information in a form you can take elsewhere
- object to us using it for our legitimate interests
Where we rely on your consent, you can withdraw it at any time. Email [info@stori.cymru](mailto:info@stori.cymru) and we'll reply within one month. It's free.
If you're unhappy with how we've handled your information, please tell us first. You can also complain to the Information Commissioner's Office at [ico.org.uk](https://ico.org.uk) or on 0303 123 1113.
## Other things to know
- **Welsh:** this policy is available in Welsh on request, and you're welcome to contact us in Welsh or English.
- **Children:** our services are for businesses and adults. When we film or photograph under-18s for a project, we get consent from a parent or guardian first.
- **Changes:** we'll update this policy when our services change, and show the date of the latest version at the top.
- **Questions:** email [info@stori.cymru](mailto:info@stori.cymru) or write to Stori Cymru, World Horizons, North Dock, Llanelli, SA15 2LF.
"""
TERMS = """
These terms apply when you use any Stori Cymru website or online service: stori.cymru, our booking pages (Cwrdd), our download links (Stori Share), our review tool (Adborth) and our digital business card. By using them, you agree to these terms.
The work we do for you is covered separately, by the proposal and contract for your project. If anything here conflicts with your contract, your contract wins.
## Who we are
STORICYMRU CYF, trading as Stori Cymru, a company registered in Wales (number 12163322). Registered office: World Horizons, North Dock, Llanelli, SA15 2LF. Email [info@stori.cymru](mailto:info@stori.cymru). You can contact us in Welsh or English.
## Booking with us
- **Confirmation:** a booking is confirmed when you receive our confirmation email and calendar invite. Please give accurate contact details so we can reach you.
- **Changing or cancelling:** use the link in your confirmation email, or contact us. Please give us as much notice as you can.
- **Filming and photography days:** the times, costs and cancellation terms in your proposal or contract apply. Booking a shoot day here holds the date; it doesn't replace those terms.
- **If we need to move a booking:** occasionally illness, weather or equipment problems mean we have to rearrange. We'll tell you as soon as we can and offer another time.
- **Video meetings:** Zoom and Microsoft Teams links are created when you book. Those services have their own terms.
## Download and review links
- **Keep links private.** Anyone with a link can open it, so only share it with people who should see the files. Tell us straight away if a link has gone to the wrong person and we'll switch it off.
- **Links don't last for ever.** We may set an end date or remove a link once a project is finished. Download your files and keep your own copies.
- **Comments on edits** are used to finish your project. Please keep them about the work.
- **Using the files:** what you may do with finished work is set out in your contract, including any music, footage or images licensed from others.
## Fair use
Please don't:
- try to get into parts of our sites or systems you haven't been given access to
- share sign-ins or pass on links meant only for you
- upload or send anything unlawful, harmful or containing viruses
- copy, scrape or overload our sites with automated tools
- make bookings you don't intend to keep, or book in someone else's name without their say-so
We may cancel bookings, switch off links or block access if these terms are broken.
## Our content and your content
- **Ours:** the Stori Cymru name, logo, website, showreels and the design of our tools belong to Stori Cymru. Please don't copy or reuse them without asking.
- **Yours:** anything you send us (footage, logos, scripts, notes) stays yours. You let us use it only to deliver your project and to talk to you about it.
- **Finished films:** once you've paid in full, you can use the photos and films we deliver as set out in your contract. Unless you tell us otherwise, we may say we worked with you and use extracts in our portfolio and marketing.
- Please only send us material you have the right to share.
## Availability and liability
- Our sites and tools are offered as they are. We work to keep them running, but they may sometimes be down for updates or problems outside our control.
- We aren't responsible for losses caused by a site being unavailable, a link expiring, or a third-party service (such as Zoom, Teams or Google) not working.
- Nothing in these terms limits our liability where the law doesn't allow it, such as for death or personal injury caused by negligence, or fraud.
- For paid work, the limits of our liability are set out in your contract.
## Privacy, changes and the law
- **Privacy:** how we use your details is explained in our [Privacy Policy](/privacy).
- **Changes:** we may update these terms. The date at the top shows the latest version, and the version in place when you book applies to that booking.
- **The law:** these terms are governed by the law of England and Wales, and the courts of England and Wales can hear any dispute.
- **Questions:** email [info@stori.cymru](mailto:info@stori.cymru) or call the office.
"""
for name, title, desc, md in [("privacy", "Privacy Policy", "How Stori Cymru collects, uses and looks after personal information.", PRIVACY),
                              ("terms", "Terms of Use", "The terms for using Stori Cymru's websites, booking pages and online tools.", TERMS)]:
    open(name + ".html", "w").write(PAGE.format(title=title, desc=desc, updated=UPDATED, body=render(md)))
    print(name, "written")
