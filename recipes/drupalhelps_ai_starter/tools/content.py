"""Sample content for the starter recipe: 10 articles, 15 images, 2 test editors.

Everything is about a fictional library, Riverside Public Library, the same
example the manual uses. Edit here, then run tools/build.py.

Articles are written for specific labs:
- 2 and 4 are dense on purpose, for the plain-language automator (Lab 4).
- 1, 5 and 10 carry dates, times, places and costs, for tone (Lab 3a) and SEO (Lab 9).
- 6 and 7 overlap, so the taxonomy steward finds near-duplicate topics (Lab 5).
- 5 names a staff contact with an email and phone number, for the PII guardrail (Lab 2).
- 9 is full of numbers, for "keep every fact" checks.
"""

ARTICLES = [
    {
        "title": "Summer Reading Challenge opens June 7",
        "body": """
<p>The Summer Reading Challenge returns on June 7, 2027 at all 4 Riverside Public Library branches. It's free for readers ages 5 to 12 and runs until August 14.</p>
<p>Sign up online or at any library desk. Every reader gets a reading log and a free book to keep. Log 20 hours of reading by August 14 to earn a prize pack and an invitation to the end-of-summer party at the Main Branch on August 21 at 2:00 p.m.</p>
<h2>Weekly events</h2>
<ul>
<li>Storytime in the Park, Tuesdays at 10:30 a.m., Riverside Park bandstand</li>
<li>Build It Wednesdays, LEGO challenges at the Eastside and Harbor branches, 3:00 p.m.</li>
<li>Read to a Therapy Dog, Thursdays at 4:00 p.m., Northgate Branch</li>
</ul>
<p>Last summer 2,310 young readers signed up and logged 41,800 books. This year we're aiming for 2,500.</p>
<p>Teens and adults have their own challenges. Pick up a bingo card at any branch from June 7.</p>
""",
    },
    {
        "title": "Library card eligibility and renewal",
        "body": """
<p>Pursuant to the Library Board's Circulation Policy (revised March 2026), eligibility for a Riverside Public Library borrower's card is extended to all individuals who are residents of, own real property within, or are employed on a full-time or part-time basis within the boundaries of the Riverside Library District, as well as to students enrolled in any accredited educational institution located within said district, subject to the provision of acceptable documentation as hereinafter described.</p>
<p>Applicants must present, in person at any branch location, one (1) form of current government-issued photo identification together with one (1) document evidencing a current address within the district, said document having been issued no more than sixty (60) days prior to the date of application. Acceptable address documentation includes, but is not limited to, utility statements, lease agreements, property tax notices, and correspondence from a government agency. Applicants under the age of eighteen (18) years require the signature of a parent or legal guardian, who assumes responsibility for materials borrowed on the minor's account.</p>
<p>Borrower's cards remain valid for a period of three (3) years from the date of issue, after which the cardholder is required to verify continued eligibility. Renewal may be effected online, provided that no outstanding replacement charges in excess of twenty-five dollars ($25.00) are associated with the account, or in person at any service desk. Non-residents who do not otherwise qualify may obtain a card upon payment of an annual fee of sixty dollars ($60.00), which is non-refundable.</p>
""",
    },
    {
        "title": "No more overdue fines starting January 1",
        "body": """
<p>Starting January 1, 2027, Riverside Public Library will no longer charge fines for late returns. The Library Board voted 6 to 1 for the change on November 18.</p>
<p>Fines brought in about $38,000 a year, less than 1% of the library's budget. They also kept people away. About 4,200 cardholders had borrowing blocked because of fines of $10 or more, and 1 in 3 of them lived in the Harbor and Eastside neighborhoods.</p>
<p>All existing overdue fines will be cleared on January 1. You don't need to do anything.</p>
<p>Please still return items on time so others can borrow them. Items more than 30 days overdue are marked lost, and you'll be billed the replacement cost. The charge is removed when you return the item.</p>
<p>Questions? Ask at any service desk or call 555-0100.</p>
""",
    },
    {
        "title": "Meeting room reservation policy",
        "body": """
<p>Meeting rooms at the Main, Eastside, and Northgate branches are made available to community groups for activities of an educational, cultural, civic, or recreational nature, on an equitable basis and without regard to the beliefs or affiliations of the individuals or groups requesting their use. The provision of a meeting room does not constitute an endorsement by Riverside Public Library of the views expressed by any group.</p>
<p>Reservations may be submitted no earlier than sixty (60) days and no later than seven (7) days in advance of the requested date, via the online booking system or at the information desk. Each group is limited to a maximum of four (4) reservations per calendar month across all branches, inclusive of recurring bookings. Groups charging admission or soliciting sales are required to remit a fee of seventy-five dollars ($75.00) per session and a refundable damage deposit of one hundred dollars ($100.00), payable no fewer than five (5) business days prior to the reservation.</p>
<p>Cancellations must be communicated a minimum of forty-eight (48) hours prior to the scheduled start time; failure to do so will result in forfeiture of the deposit and may result in suspension of booking privileges for a period not exceeding ninety (90) days. Rooms must be vacated, and furniture returned to its original configuration, by fifteen (15) minutes before closing. Community Room A accommodates forty (40) persons; Rooms B and C accommodate twelve (12) persons each.</p>
""",
    },
    {
        "title": "Free tax help at the Main Branch, February to April",
        "body": """
<p>Trained volunteers will prepare and file basic tax returns for free at the Main Branch from February 2 to April 14, 2027. The service is for households earning up to $67,000 a year.</p>
<h2>When and where</h2>
<ul>
<li>Tuesdays, 4:00 to 8:00 p.m.</li>
<li>Saturdays, 10:00 a.m. to 2:00 p.m.</li>
<li>Community Room A, Main Branch, 200 River Street</li>
</ul>
<p>Appointments are required. Book online or call 555-0100. Walk-ins are only seen if there's a cancellation.</p>
<h2>What to bring</h2>
<ul>
<li>Photo ID for you and your spouse, if filing jointly</li>
<li>Social Security cards or ITIN letters for everyone on the return</li>
<li>All W-2, 1099, and 1098 forms</li>
<li>Last year's return, if you have it</li>
<li>A blank check, if you want your refund deposited</li>
</ul>
<p>Volunteers can't help with rental property, business returns with employees, or returns for other states.</p>
<p>For questions about the program, contact Jordan Ellis, adult services coordinator, at jordan.ellis@example.org or 555-0142.</p>
""",
    },
    {
        "title": "Borrow e-books and audiobooks with your library card",
        "body": """
<p>Your Riverside Public Library card gives you free e-books and audiobooks on your phone, tablet, or computer. There are more than 18,000 titles, and no late fees, because loans return themselves.</p>
<h2>Get started</h2>
<ol>
<li>Download the Riverside Reads app from your app store, or go to read.riverside-library.example.</li>
<li>Sign in with your library card number and PIN.</li>
<li>Search for a title and select Borrow.</li>
</ol>
<p>You can have 10 titles on loan and 5 holds at a time. Loans last 14 or 21 days, and you can choose which when you borrow. If nobody is waiting, you can renew 3 days before the due date.</p>
<p>Prefer a Kindle? Most e-books can be sent to a Kindle from the app.</p>
<p>Need help? Bring your device to Tech Help Drop-in, Mondays from 1:00 to 3:00 p.m. at any branch.</p>
""",
    },
    {
        "title": "Digital library: downloading books to your device",
        "body": """
<p>The library's digital collection lets you read and listen without visiting a branch. E-books, digital audiobooks, and digital magazines are all included with your card.</p>
<p>Digital books download to your device, so you can read them offline once they're downloaded. Audiobooks can be streamed or downloaded. Downloading over Wi-Fi saves your mobile data.</p>
<p>Digital magazines work differently. There's no waiting list, and issues are yours to keep for as long as you like.</p>
<p>Don't have a device? Borrow a tablet or a Wi-Fi hotspot from the Main Branch for 2 weeks. Tablets come loaded with the Riverside Reads app, and hotspots include unlimited data.</p>
<p>New to digital reading? Book a free 30-minute session with a librarian. We'll set up your device with you.</p>
""",
    },
    {
        "title": "Homework help for students in grades 3 to 12",
        "body": """
<p>Students can get free homework help from trained tutors at Riverside Public Library, in person or online.</p>
<h2>In person</h2>
<p>Homework Help Centers are open Monday to Thursday, 3:30 to 6:30 p.m., at the Eastside, Harbor, and Northgate branches while school is in session. No appointment needed. Tutors help with math, reading, writing, and science.</p>
<h2>Online</h2>
<p>Live online tutors are available every day from 2:00 to 11:00 p.m. in English and Spanish. Sign in from the library website with your library card. Students can also upload an essay and get written feedback within 24 hours.</p>
<h2>Study rooms and test prep</h2>
<p>Teens can book a study room for up to 2 hours a day. Free SAT and ACT practice tests run on the first Saturday of each month at the Main Branch at 9:00 a.m. Registration is required.</p>
<p>Parents and teachers can ask a youth services librarian for reading lists by grade.</p>
""",
    },
    {
        "title": "Library Board approves 2027 budget",
        "body": """
<p>The Riverside Public Library Board of Trustees approved a $4.2 million budget for 2027 at its meeting on October 21. That's 3.4% more than the 2026 budget of $4.06 million.</p>
<p>Staff costs are $2.6 million, or 62% of the budget. Books and media are $756,000 (18%). Buildings are $504,000 (12%), and technology is $336,000 (8%).</p>
<p>Main changes from 2026:</p>
<ul>
<li>Sunday hours at the Harbor Branch, from 1:00 to 5:00 p.m., starting in March</li>
<li>$60,000 more for e-books and audiobooks, where demand rose 27% in 2 years</li>
<li>$45,000 to replace 60 public computers</li>
<li>The first year of Eastside Branch renovation costs, paid from the capital fund, not the operating budget</li>
</ul>
<p>In-person visits reached 58,000 in 2026, up from 41,000 in 2024. Digital loans passed 112,000.</p>
<p>The full budget document is available at any branch and on the library website.</p>
""",
    },
    {
        "title": "Eastside Branch renovation: what to expect",
        "body": """
<p>The Eastside Branch will close on April 5, 2027 for renovation and is expected to reopen in early 2028. The project costs $3.1 million and is paid for by the 2025 library bond.</p>
<h2>What's changing</h2>
<ul>
<li>A new entrance with a ramp and automatic doors</li>
<li>All-gender restrooms and a family restroom</li>
<li>A teen space and 4 study rooms</li>
<li>Solar panels and new heating and cooling</li>
</ul>
<h2>While we're closed</h2>
<p>A temporary library opens on April 12 in the Eastside Community Center, 45 Mill Road. It's open Monday to Saturday, 10:00 a.m. to 6:00 p.m., with holds pickup, returns, computers, and storytime on Wednesdays at 10:30 a.m.</p>
<p>Holds set for pickup at Eastside will move to the temporary library automatically. The book drop at the Eastside Branch stays open until March 31.</p>
<p>See plans and give feedback on furniture and colors at a public meeting on February 10 at 6:00 p.m. at the Eastside Community Center.</p>
""",
    },
]

# 15 images, 3 of each type in Lab 9B's tally table.
# kind: drawn = made by tools/draw_images.py. photo = supplied by the instructor (see README).
IMAGES = [
    # Photos of people
    {"file": "photo-volunteers-tree-planting.jpg", "name": "Volunteers planting trees", "type": "Photos of people", "kind": "photo"},
    {"file": "photo-storytime.jpg", "name": "Storytime with children", "type": "Photos of people", "kind": "photo"},
    {"file": "photo-tax-help.jpg", "name": "Volunteer helping a resident", "type": "Photos of people", "kind": "photo"},
    # Charts and infographics
    {"file": "chart-library-visits.png", "name": "Chart: library visits 2024 to 2026", "type": "Charts and infographics", "kind": "drawn"},
    {"file": "chart-budget-2027.png", "name": "Chart: 2027 budget", "type": "Charts and infographics", "kind": "drawn"},
    {"file": "infographic-summer-reading.png", "name": "Infographic: Summer Reading 2026", "type": "Charts and infographics", "kind": "drawn"},
    # Logos and icons
    {"file": "logo-riverside-library.png", "name": "Riverside Public Library logo", "type": "Logos and icons", "kind": "drawn"},
    {"file": "icon-wifi-hotspot.png", "name": "Icon: Wi-Fi hotspot lending", "type": "Logos and icons", "kind": "drawn"},
    {"file": "decorative-leaf-border.png", "name": "Leaf border", "type": "Logos and icons", "kind": "drawn"},
    # Buildings and places
    {"file": "photo-main-branch.jpg", "name": "Main Branch exterior", "type": "Buildings and places", "kind": "photo"},
    {"file": "photo-reading-room.jpg", "name": "Reading room interior", "type": "Buildings and places", "kind": "photo"},
    {"file": "map-branches.png", "name": "Map of library branches", "type": "Buildings and places", "kind": "drawn"},
    # Screenshots
    {"file": "screenshot-catalog-search.png", "name": "Screenshot: catalog search", "type": "Screenshots", "kind": "drawn"},
    {"file": "screenshot-ebook-loans.png", "name": "Screenshot: digital loans", "type": "Screenshots", "kind": "drawn"},
    {"file": "screenshot-room-booking.png", "name": "Screenshot: room booking", "type": "Screenshots", "kind": "drawn"},
]

# Test users. No passwords: log in with `drush uli --name=test_editor`.
USERS = [
    {"name": "test_editor", "mail": "test-editor@example.com"},
    {"name": "test_editor_2", "mail": "test-editor-2@example.com"},
]
