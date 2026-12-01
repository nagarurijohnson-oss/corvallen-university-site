"""
Static page builder for the fictional Corvallen University demo site.

Wraps each page body in the shared header, navigation and footer so the
HTML pages stay consistent. Run `python3 build.py` to regenerate the pages;
the generated .html files are committed so GitHub Pages serves them directly.
Every name, figure, date, address, phone number and email here is invented.
"""
import html

SITE = "Corvallen University"
NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("programs.html", "Programs & Courses"),
    ("admissions.html", "Admissions"),
    ("tuition-fees.html", "Tuition & Fees"),
    ("academic-calendar.html", "Calendar"),
    ("student-services.html", "Student Services"),
    ("housing-dining.html", "Housing & Dining"),
    ("contact.html", "Contact"),
]

DISCLAIMER = (
    "This is a demonstration website. Corvallen University is a fictional institution: every name, "
    "program, course, fee, date, address, phone number and email address on this site is invented for "
    "software testing. It is not affiliated with any real university."
)


def table(caption, headers, rows, attrs=None):
    """Return an accessible, horizontally scrollable table."""
    head = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = []
    for index, row in enumerate(rows):
        extra = attrs[index] if attrs else ""
        cells = "".join(f"<td>{c}</td>" for c in row)
        body.append(f"<tr{extra}>{cells}</tr>")
    return (
        f'<div class="table-wrap"><table><caption>{caption}</caption>'
        f'<thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'
    )


def page_hero(title, lead):
    return (
        f'<section class="page-hero"><div class="container">'
        f'<nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a> / {title}</nav>'
        f"<h1>{title}</h1><p>{lead}</p></div></section>"
    )


def sidebar(*cards):
    return '<aside class="sidebar">' + "".join(cards) + "</aside>"


def side_card(title, inner):
    return f'<div class="card"><h3>{title}</h3>{inner}</div>'


def with_sidebar(main_html, side_html):
    return (
        f'<div class="content"><div class="container content-grid">'
        f"<div>{main_html}</div>{side_html}</div></div>"
    )


CTA = (
    '<section class="cta"><div class="container"><div><h2>Ready to join the Ravens?</h2>'
    "<p>Applications for Autumn 2027 entry are open. Early Action closes 1 November 2026.</p></div>"
    '<div class="btn-row"><a class="btn btn-primary" href="admissions.html">Start your application</a>'
    '<a class="btn btn-outline" href="contact.html">Ask a question</a></div></div></section>'
)

QUICK_HELP = side_card(
    "Need help?",
    "<p>Our One-Stop Student Center answers questions about admissions, fees and registration.</p>"
    '<p><strong>Phone:</strong> 555-0200<br><strong>Email:</strong> '
    '<a href="mailto:onestop@corvallen.example">onestop@corvallen.example</a></p>'
    '<a class="card-link" href="contact.html">All contacts</a>',
)


def render(filename, title, description, body):
    """Wrap a page body in the shared layout and write it to disk."""
    nav_items = []
    for href, label in NAV:
        current = ' aria-current="page"' if href == filename else ""
        nav_items.append(f'<li><a href="{href}"{current}>{label}</a></li>')
    footer_links = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV[1:6])
    footer_links_2 = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV[6:])
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {SITE}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="theme-color" content="#13294b">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="utility"><div class="container"><span>Fictional demo site &middot; Larkmoor campus</span>
<span class="links"><a href="student-services.html">Current students</a><a href="contact.html">Visit</a><a href="admissions.html">Apply</a></span></div></div>
<header class="site-header"><div class="container">
<a class="brand" href="index.html" aria-label="{SITE} home"><span class="brand-mark" aria-hidden="true">C</span>
<span class="brand-name">{SITE}<small>Larkmoor &middot; Est. 1958</small></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav">&#9776; Menu</button>
<nav class="main-nav" id="main-nav" aria-label="Main"><ul>{"".join(nav_items)}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="container">
<div class="footer-grid">
<div><h3>{SITE}</h3><p>1 Corvallen Avenue, Larkmoor, LK 00000 (fictional)<br>Main switchboard: 555-0200<br>
<a href="mailto:info@corvallen.example">info@corvallen.example</a></p></div>
<div><h3>Explore</h3><ul>{footer_links}</ul></div>
<div><h3>Campus life</h3><ul>{footer_links_2}</ul></div>
<div><h3>Visit</h3><p>Campus tours Mon&ndash;Fri 10:00 and 14:00, Sat 11:00 from the Welcome Center, Ashford Hall.</p></div>
</div>
<p class="disclaimer">&copy; <span id="year">2026</span> {SITE} (fictional). {DISCLAIMER}</p>
</div></footer>
<button class="back-to-top" type="button" aria-label="Back to top">&uarr;</button>
<script src="assets/main.js" defer></script>
</body>
</html>
"""
    with open(filename, "w", encoding="utf-8") as handle:
        handle.write(doc)


# ---------------------------------------------------------------- Home
HOME = f"""
<section class="hero"><div class="container">
<p class="eyebrow">Fictional university &middot; Demo website</p>
<h1>Learn boldly. Lead with purpose.</h1>
<p>Corvallen University is a fictional public research university in the city of Larkmoor, home to about 9,800
undergraduate and 2,700 graduate students across four schools.</p>
<div class="btn-row"><a class="btn btn-primary" href="programs.html">Explore programs</a>
<a class="btn btn-outline" href="admissions.html">How to apply</a></div>
</div></section>

<div class="container"><div class="stats">
<div class="stat"><strong>12,500</strong><span>Students enrolled</span></div>
<div class="stat"><strong>64</strong><span>Degree programs</span></div>
<div class="stat"><strong>15:1</strong><span>Student to faculty ratio</span></div>
<div class="stat"><strong>93%</strong><span>Graduates employed in 6 months</span></div>
</div></div>

<section class="block"><div class="container">
<h2 class="section-title">Find what you need</h2>
<p class="section-lead">Quick links to the most-visited pages on this site.</p>
<div class="grid grid-3">
<div class="card"><div class="card-icon" aria-hidden="true">&#127891;</div><h3>Programs and courses</h3><p>Undergraduate and graduate degrees, plus the Autumn 2026 course schedule.</p><a class="card-link" href="programs.html">Browse programs</a></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128221;</div><h3>Admissions</h3><p>Deadlines, entry requirements and campus visits for 2027 entry.</p><a class="card-link" href="admissions.html">Admissions guide</a></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128176;</div><h3>Tuition and fees</h3><p>2026-27 tuition, mandatory fees, payment deadlines and scholarships.</p><a class="card-link" href="tuition-fees.html">See costs</a></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128197;</div><h3>Academic calendar</h3><p>Term dates, add/drop deadlines, exam weeks and commencement.</p><a class="card-link" href="academic-calendar.html">View calendar</a></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#129309;</div><h3>Student services</h3><p>Advising, careers, wellbeing, library, IT help and accessibility support.</p><a class="card-link" href="student-services.html">Get support</a></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#127968;</div><h3>Housing and dining</h3><p>Residence halls, room rates and meal plans for 2026-27.</p><a class="card-link" href="housing-dining.html">Live on campus</a></div>
</div></div></section>

<section class="block alt"><div class="container grid grid-2">
<div><h2 class="section-title">Latest news</h2>
<article class="news-item"><time datetime="2026-11-18">18 November 2026</time><h3>Brightwater Health Sciences Building opens</h3><p>The new teaching clinic and simulation suite welcome their first nursing cohort in Spring 2027.</p></article>
<article class="news-item"><time datetime="2026-10-30">30 October 2026</time><h3>Spring 2027 graduate applications close 1 November</h3><p>Final call for MS and MBA applicants planning to start in January.</p></article>
<article class="news-item"><time datetime="2026-10-06">6 October 2026</time><h3>Ravens robotics team wins regional title</h3><p>Students from the School of Engineering and Applied Science took first place at the (fictional) Northlake Challenge.</p></article>
</div>
<div><h2 class="section-title">Upcoming events</h2>
{table("Upcoming events", ["Date", "Event", "Location"], [
    ["11 December 2026", "Last day of autumn classes", "All campuses"],
    ["14-18 December 2026", "Final exam week", "See exam timetable"],
    ["16 January 2027", "Spring open day for applicants", "Ashford Hall"],
    ["19 January 2027", "Spring classes begin", "All campuses"],
])}
<a class="btn btn-dark" href="academic-calendar.html">Full calendar</a></div>
</div></section>
{CTA}
"""

# ---------------------------------------------------------------- About
ABOUT = page_hero("About Corvallen", "A fictional public research university founded in 1958. Motto: &ldquo;Lux per Laborem&rdquo; (Light through Work).") + with_sidebar(
    "<h2>Key facts</h2>"
    + table("Key facts", ["Item", "Detail"], [
        ["Founded", "1958"],
        ["Type", "Public research university (fictional)"],
        ["Campus", "Larkmoor main campus, 210 acres, plus the Eastport Health Campus"],
        ["Students", "About 9,800 undergraduate and 2,700 graduate"],
        ["Faculty", "830 full-time faculty"],
        ["Student to faculty ratio", "15 to 1"],
        ["President", "Dr. Amara Whitcombe (since 2022)"],
        ["Colors", "Navy and gold"],
        ["Mascot", "The Corvallen Raven"],
    ])
    + "<h2>Schools</h2>"
    + '<div class="grid grid-2">'
    + '<div class="card"><h3>School of Engineering and Applied Science</h3><p>Civil, mechanical and software engineering with industry-sponsored capstones.</p></div>'
    + '<div class="card"><h3>School of Business</h3><p>Accounting, finance, marketing and an evening MBA.</p></div>'
    + '<div class="card"><h3>School of Arts and Humanities</h3><p>English, history, psychology and media studies.</p></div>'
    + '<div class="card"><h3>School of Health Sciences</h3><p>Nursing, public health and kinesiology at the Eastport Health Campus.</p></div>'
    + "</div><h2>Our mission</h2><p>Corvallen exists to open doors: to make an excellent, affordable education available to every "
    "qualified student in the region, to pursue research that improves daily life, and to serve the communities around our campuses.</p>",
    sidebar(QUICK_HELP, side_card("Leadership", "<ul><li>President: Dr. Amara Whitcombe</li><li>Provost: Prof. Daniel Achterberg</li><li>Dean of Students: Dr. Lucia Ferrante</li></ul>")),
)

# ---------------------------------------------------------------- Programs
COURSES = [
    ("SE 110", "Programming Fundamentals", "4", "Mon/Wed 09:00-10:30", "Prof. N. Halloran", "Engineering", "Undergraduate"),
    ("SE 230", "Software Design and Testing", "4", "Tue/Thu 11:00-12:30", "Dr. I. Mbeki", "Engineering", "Undergraduate"),
    ("CE 205", "Structural Analysis I", "3", "Mon/Wed 13:00-14:15", "Prof. G. Sorensen", "Engineering", "Undergraduate"),
    ("ME 140", "Thermodynamics", "3", "Tue/Thu 09:00-10:15", "Dr. F. Albescu", "Engineering", "Undergraduate"),
    ("BU 101", "Principles of Accounting", "3", "Mon/Wed/Fri 10:00-11:00", "Dr. R. Castellano", "Business", "Undergraduate"),
    ("BU 320", "Digital Marketing Strategy", "3", "Thu 14:00-16:45", "Prof. E. Dunmore", "Business", "Undergraduate"),
    ("AH 150", "Introduction to Psychology", "3", "Tue/Thu 13:00-14:15", "Dr. P. Okonjo", "Arts and Humanities", "Undergraduate"),
    ("AH 260", "Media, Culture and Society", "3", "Wed 15:00-17:45", "Prof. H. Lindgren", "Arts and Humanities", "Undergraduate"),
    ("HS 120", "Human Anatomy and Physiology", "4", "Mon/Wed 08:00-09:30", "Dr. S. Varga", "Health Sciences", "Undergraduate"),
    ("HS 310", "Epidemiology", "3", "Fri 09:00-11:45", "Dr. T. Nakashima", "Health Sciences", "Undergraduate"),
    ("SE 540", "Machine Learning Systems (graduate)", "3", "Tue 17:30-20:00", "Prof. A. Rosenthal", "Engineering", "Graduate"),
    ("BU 610", "Strategic Leadership (MBA)", "3", "Mon 18:00-21:00", "Dr. C. Ogundipe", "Business", "Graduate"),
    ("HS 520", "Global Health Policy (graduate)", "3", "Thu 17:30-20:00", "Dr. M. Ferreira", "Health Sciences", "Graduate"),
]
course_rows = [list(c[:5]) + [c[5]] for c in COURSES]
course_attrs = [f' data-school="{c[5]}" data-level="{c[6]}"' for c in COURSES]
course_table = table("Autumn 2026 course schedule", ["Code", "Title", "Credits", "Schedule", "Instructor", "School"], course_rows, course_attrs).replace("<table>", '<table id="course-table">', 1)

PROGRAMS = page_hero("Programs and Courses", "64 undergraduate and graduate programs across four schools. Below are featured degrees and a searchable sample of the Autumn 2026 schedule.") + with_sidebar(
    "<h2>Undergraduate degrees</h2><p>Bachelor's degrees take 4 years and require 120 credits.</p>"
    + table("Undergraduate degrees", ["Degree", "School", "Credits"], [
        ["BS Software Engineering", "Engineering and Applied Science", "120"],
        ["BS Civil Engineering", "Engineering and Applied Science", "124"],
        ["BBA Accounting and Finance", "Business", "120"],
        ["BA Psychology", "Arts and Humanities", "120"],
        ["BA Media and Communication", "Arts and Humanities", "120"],
        ["BSN Nursing", "Health Sciences", "126"],
    ])
    + "<h2>Graduate degrees</h2>"
    + table("Graduate degrees", ["Degree", "Length", "Credits", "Format"], [
        ["MS Software Engineering", "2 years", "36", "On campus"],
        ["MS Data and AI", "2 years", "36", "On campus or online"],
        ["MBA (evening)", "2 years", "45", "Evenings, Larkmoor"],
        ["MPH Public Health", "2 years", "42", "Hybrid"],
    ])
    + '<h2 id="courses">Course finder: Autumn 2026</h2><p>Search by code, title or instructor, or filter by school and level.</p>'
    + '<div class="filters"><label class="visually-hidden" for="course-search">Search courses</label>'
    '<input id="course-search" type="search" placeholder="Search e.g. SE 110, marketing, Halloran" aria-label="Search courses">'
    '<select id="course-school" aria-label="Filter by school"><option value="">All schools</option><option>Engineering</option><option>Business</option><option>Arts and Humanities</option><option>Health Sciences</option></select>'
    '<select id="course-level" aria-label="Filter by level"><option value="">All levels</option><option>Undergraduate</option><option>Graduate</option></select></div>'
    '<p class="result-count" id="course-count" aria-live="polite"></p>'
    + course_table
    + '<div class="notice"><strong>Prerequisites:</strong> SE 230 requires SE 110. CE 205 requires first-year calculus. '
    "HS 310 requires HS 120 or a statistics course. 500- and 600-level courses are open to graduate students only.</div>",
    sidebar(QUICK_HELP, side_card("Registration", "<p>Spring 2027 registration opens 9 November 2026 for continuing students. The last day to add a class is 29 January 2027.</p><a class=\"card-link\" href=\"academic-calendar.html\">Key dates</a>")),
)

# ---------------------------------------------------------------- Admissions
ADMISSIONS = page_hero("Admissions", "Everything you need to apply to Corvallen for 2027 entry: deadlines, requirements and how to visit.") + with_sidebar(
    "<h2>Undergraduate deadlines for Autumn 2027</h2>"
    + table("Undergraduate application rounds", ["Round", "Application deadline", "Decision released"], [
        ["Early Action", "1 November 2026", "12 December 2026"],
        ["Regular Decision", "15 January 2027", "20 March 2027"],
        ["Transfer", "1 March 2027", "1 May 2027"],
    ])
    + "<p>Admitted students confirm their place with a $300 enrolment deposit by 1 May 2027.</p>"
    + "<h2>How to apply</h2><ol><li>Create an account on the (fictional) Corvallen Applicant Portal.</li>"
    "<li>Submit the online application and the $60 application fee (fee waivers available).</li>"
    "<li>Upload your high school transcript and one teacher recommendation.</li>"
    "<li>Write a 500-word personal statement.</li><li>Track your status and decision in the portal.</li></ol>"
    + "<h2>Undergraduate requirements</h2><ul><li>Minimum high school GPA of 3.0 (recommended)</li>"
    "<li>Four years of English and three years of mathematics</li><li>Test scores optional for 2027 entry</li>"
    "<li>International applicants: TOEFL 85 or IELTS 6.5</li><li>BSN Nursing also requires chemistry and biology</li></ul>"
    + "<h2>Graduate programs</h2>"
    + table("Graduate admissions", ["Entry term", "Deadline", "Requirements"], [
        ["Spring 2027", "1 November 2026", "Bachelor's degree, statement of purpose, two references, CV, $80 fee"],
        ["Autumn 2027", "1 February 2027", "As above; MBA also requires 2 years of work experience"],
    ])
    + "<h2>Frequently asked questions</h2><div class=\"faq\">"
    "<details><summary>Can I apply to more than one program?</summary><p>You may list a first and second choice program on a single application.</p></details>"
    "<details><summary>Do you offer scholarships?</summary><p>All admitted first-year students are automatically considered for merit scholarships of $2,000 to $8,000 per year. See Tuition and Fees.</p></details>"
    "<details><summary>Can I defer my place?</summary><p>Yes, admitted undergraduates may request a deferral of up to one year by 1 June 2027.</p></details>"
    "</div><h2>Visit campus</h2><p>Guided tours run Monday to Friday at 10:00 and 14:00, and Saturdays at 11:00, starting at the Welcome Center in Ashford Hall.</p>",
    sidebar(side_card("Admissions office", "<p>Ashford Hall, room 105<br>Mon&ndash;Fri 08:30&ndash;17:00<br>555-0210<br><a href=\"mailto:admissions@corvallen.example\">admissions@corvallen.example</a></p><a class=\"btn btn-dark\" href=\"contact.html\">Contact admissions</a>"), QUICK_HELP),
)

# ---------------------------------------------------------------- Tuition
TUITION = page_hero("Tuition and Fees", "All amounts are in US dollars for the 2026-27 academic year (Autumn 2026 and Spring 2027).") + with_sidebar(
    "<h2>Tuition</h2>"
    + table("Tuition 2026-27", ["Student type", "Per semester", "Per year"], [
        ["Undergraduate, full time, in-state (12-18 credits)", "$6,850", "$13,700"],
        ["Undergraduate, full time, out-of-state", "$15,400", "$30,800"],
        ["Undergraduate, part time", "$575 per credit", "&mdash;"],
        ["Graduate (MS, MPH)", "$1,120 per credit", "&mdash;"],
        ["MBA (evening)", "$1,340 per credit", "&mdash;"],
    ])
    + "<h2>Mandatory fees (per semester)</h2>"
    + table("Mandatory fees", ["Fee", "Amount"], [
        ["Student services fee", "$210"], ["Technology fee", "$165"], ["Recreation center fee", "$120"],
        ["Clinical lab fee (nursing and health sciences only)", "$275 per clinical course"],
    ])
    + "<h2>Scholarships and aid</h2><ul><li>Raven Merit Scholarship: $2,000 to $8,000 per year, automatic consideration</li>"
    "<li>Larkmoor Promise Grant: covers in-state tuition for families earning under $65,000</li>"
    "<li>Work-study: up to 15 hours per week on campus</li></ul>"
    + "<h2>Payment deadlines</h2><ul><li>Autumn 2026 balance due: 14 August 2026</li><li>Spring 2027 balance due: 8 January 2027</li>"
    "<li>Late payment fee: $75 after the due date</li><li>Payment plan: 4 monthly instalments per semester, $40 set-up charge</li></ul>",
    sidebar(side_card("Student Accounts", "<p>Ashford Hall, room 210<br>Mon&ndash;Fri 09:00&ndash;16:30<br>555-0240<br><a href=\"mailto:accounts@corvallen.example\">accounts@corvallen.example</a></p>"), QUICK_HELP),
)

# ---------------------------------------------------------------- Calendar
CALENDAR = page_hero("Academic Calendar 2026-27", "Term dates, registration deadlines, exam weeks and holidays.") + with_sidebar(
    "<h2>Autumn semester 2026</h2>"
    + table("Autumn 2026", ["Date", "Event"], [
        ["24-28 August 2026", "New student orientation week"], ["31 August 2026", "Classes begin"],
        ["11 September 2026", "Last day to add a class"], ["13-16 October 2026", "Midterm exam week"],
        ["9 November 2026", "Spring 2027 registration opens"], ["26-27 November 2026", "Thanksgiving break, no classes"],
        ["11 December 2026", "Last day of classes"], ["14-18 December 2026", "Final exam week"],
        ["23 December 2026", "Final grades published"],
    ])
    + "<h2>Spring semester 2027</h2>"
    + table("Spring 2027", ["Date", "Event"], [
        ["19 January 2027", "Classes begin"], ["29 January 2027", "Last day to add a class"],
        ["15-19 March 2027", "Spring break, no classes"], ["7 May 2027", "Last day of classes"],
        ["10-14 May 2027", "Final exam week"], ["22 May 2027", "Commencement, Raven Field, 10:00"],
    ])
    + "<h2>Summer session 2027</h2><p>Summer session runs from 7 June to 30 July 2027 (8 weeks), with a 4-week intensive option from 7 June to 2 July.</p>",
    sidebar(side_card("Registrar", "<p>Ashford Hall, room 220<br>Mon&ndash;Fri 09:00&ndash;16:30<br>555-0250<br><a href=\"mailto:registrar@corvallen.example\">registrar@corvallen.example</a></p>"), QUICK_HELP),
)

# ---------------------------------------------------------------- Student services
SERVICES = page_hero("Student Services", "Support for every part of student life, from your first week to graduation and beyond.") + f"""
<section class="block"><div class="container">
<div class="grid grid-3">
<div class="card"><div class="card-icon" aria-hidden="true">&#129517;</div><h3>Academic Advising</h3><p>Every student has an assigned advisor for course planning and degree audits. Book through the Raven Student Hub.</p><p><strong>Where:</strong> Ashford Hall, level 2</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128188;</div><h3>Career Center</h3><p>CV reviews, mock interviews, internship listings and two career fairs a year (October and February).</p><p><strong>Where:</strong> Harlow Student Union, room 140</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128154;</div><h3>Health and Wellbeing</h3><p>Primary care, counselling and a 24/7 support line. Up to 8 free counselling sessions per year.</p><p><strong>Where:</strong> Wellness Center, Elm Court</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128218;</div><h3>Library</h3><p>Pemberton Library is open 07:00&ndash;midnight during term, with 24-hour access in exam weeks.</p><p><strong>Where:</strong> Pemberton Library</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#128187;</div><h3>IT Help Desk</h3><p>Wi-Fi, accounts, password resets and laptop loans. Walk-in, phone, or live chat.</p><p><strong>Where:</strong> Pemberton Library, level 1</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#9855;</div><h3>Accessibility Services</h3><p>Exam adjustments, note-taking support and assistive technology for registered students.</p><p><strong>Where:</strong> Ashford Hall, room 130</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#127758;</div><h3>International Student Office</h3><p>Visa guidance, arrival support and a buddy program for new international students.</p><p><strong>Where:</strong> Harlow Student Union, room 210</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#9997;</div><h3>Writing and Tutoring Center</h3><p>Free drop-in tutoring for writing, mathematics and science courses, Monday to Thursday.</p><p><strong>Where:</strong> Pemberton Library, level 2</p></div>
<div class="card"><div class="card-icon" aria-hidden="true">&#127941;</div><h3>Recreation and Clubs</h3><p>More than 180 student clubs, intramural sports and the Raven Recreation Center.</p><p><strong>Where:</strong> Raven Recreation Center</p></div>
</div></div></section>
<section class="block alt"><div class="container">
<h2 class="section-title">Service hours</h2>
{table("Student service hours", ["Service", "Hours", "Phone", "Email"], [
    ["Academic Advising", "Mon-Fri 09:00-17:00", "555-0260", '<a href="mailto:advising@corvallen.example">advising@corvallen.example</a>'],
    ["Career Center", "Mon-Fri 09:00-17:00", "555-0265", '<a href="mailto:careers@corvallen.example">careers@corvallen.example</a>'],
    ["Health and Wellbeing", "Mon-Fri 08:00-18:00; support line 24/7", "555-0270", '<a href="mailto:wellbeing@corvallen.example">wellbeing@corvallen.example</a>'],
    ["IT Help Desk", "Mon-Fri 08:00-20:00, Sat 10:00-16:00", "555-0290", '<a href="mailto:helpdesk@corvallen.example">helpdesk@corvallen.example</a>'],
    ["Accessibility Services", "Mon-Fri 09:00-16:30", "555-0275", '<a href="mailto:access@corvallen.example">access@corvallen.example</a>'],
])}
</div></section>
"""

# ---------------------------------------------------------------- Housing
HOUSING = page_hero("Housing and Dining", "First-year undergraduates live on campus. Housing is guaranteed for the first two years.") + with_sidebar(
    "<h2>Residence halls, 2026-27 rates per semester</h2>"
    + table("Residence halls", ["Hall", "Room type", "Rate per semester"], [
        ["Maple Court", "Double room, first-year", "$4,900"], ["Thornbury Hall", "Single room", "$6,300"],
        ["Riverside Suites", "4-person suite with kitchenette", "$5,750"], ["Graduate Village", "Studio apartment", "$7,400"],
    ])
    + "<h2>Meal plans per semester</h2>"
    + table("Meal plans", ["Plan", "Includes", "Price"], [
        ["Raven Unlimited", "Unlimited dining hall access plus $150 dining dollars", "$2,980"],
        ["Raven 12", "12 meals a week plus $250 dining dollars", "$2,540"],
        ["Commuter 40", "40 meals per semester", "$610"],
    ])
    + "<p>First-year residents choose Raven Unlimited or Raven 12. The housing application for 2027-28 opens on 1 February 2027.</p>",
    sidebar(side_card("Residential Life", "<p>Maple Court, ground floor<br>Mon&ndash;Fri 09:00&ndash;17:00<br>555-0280<br><a href=\"mailto:housing@corvallen.example\">housing@corvallen.example</a></p>"), QUICK_HELP),
)

# ---------------------------------------------------------------- Contact
CONTACT = page_hero("Contact", "Main campus: 1 Corvallen Avenue, Larkmoor, LK 00000 (fictional). Switchboard 555-0200.") + f"""
<div class="content"><div class="container">
<h2>Offices and opening hours</h2>
{table("Contact directory", ["Office", "Location", "Phone", "Email", "Hours"], [
    ["Admissions", "Ashford Hall, room 105", "555-0210", '<a href="mailto:admissions@corvallen.example">admissions@corvallen.example</a>', "Mon-Fri 08:30-17:00"],
    ["Student Accounts", "Ashford Hall, room 210", "555-0240", '<a href="mailto:accounts@corvallen.example">accounts@corvallen.example</a>', "Mon-Fri 09:00-16:30"],
    ["Registrar", "Ashford Hall, room 220", "555-0250", '<a href="mailto:registrar@corvallen.example">registrar@corvallen.example</a>', "Mon-Fri 09:00-16:30"],
    ["Residential Life", "Maple Court, ground floor", "555-0280", '<a href="mailto:housing@corvallen.example">housing@corvallen.example</a>', "Mon-Fri 09:00-17:00"],
    ["IT Help Desk", "Pemberton Library, level 1", "555-0290", '<a href="mailto:helpdesk@corvallen.example">helpdesk@corvallen.example</a>', "Mon-Fri 08:00-20:00, Sat 10:00-16:00"],
    ["Campus Safety", "North Gate Lodge", "555-0299", '<a href="mailto:safety@corvallen.example">safety@corvallen.example</a>', "24 hours, 7 days"],
])}
<div class="grid grid-2" style="margin-top:2rem">
<div class="card"><h2 style="margin-top:0">Send us a message</h2>
<p>This form is a demonstration. Messages are checked in your browser and are not sent anywhere.</p>
<form id="contact-form" class="form" novalidate>
<div class="form-row">
<div><label for="fullname">Full name</label><input id="fullname" name="fullname" autocomplete="name" required><span class="field-error" id="fullname-error"></span></div>
<div><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required><span class="field-error" id="email-error"></span></div>
</div>
<div><label for="topic">Topic</label><select id="topic" name="topic" required><option value="">Choose a topic</option><option>Admissions</option><option>Programs and courses</option><option>Tuition and fees</option><option>Housing and dining</option><option>Student services</option><option>Other</option></select><span class="field-error" id="topic-error"></span></div>
<div><label for="message">Message</label><textarea id="message" name="message" rows="5" required></textarea><span class="field-error" id="message-error"></span></div>
<button class="btn btn-dark" type="submit">Send message</button>
<div class="form-status" id="form-status" role="status" aria-live="polite"></div>
</form></div>
<div class="card"><h2 style="margin-top:0">Getting here</h2>
<p><strong>Address:</strong> 1 Corvallen Avenue, Larkmoor, LK 00000 (fictional)</p>
<p><strong>By bus:</strong> Routes 4 and 17 stop at Corvallen Avenue / Ashford Hall.</p>
<p><strong>By car:</strong> Visitor parking in Lot B, $5 per day; free on weekends.</p>
<p><strong>Campus tours:</strong> Mon&ndash;Fri 10:00 and 14:00, Sat 11:00, from the Welcome Center in Ashford Hall.</p>
<div class="notice">Emergency on campus? Call Campus Safety on 555-0299, 24 hours a day.</div></div>
</div></div></div>
"""

NOT_FOUND = page_hero("Page not found", "Sorry, we could not find that page.") + (
    '<div class="content"><div class="container"><p>Try the <a href="index.html">home page</a> or one of the links in the menu.</p></div></div>'
)

PAGES = [
    ("index.html", "Home", "Home page of Corvallen University, a fictional university demo website.", HOME),
    ("about.html", "About", "Key facts, schools and leadership of fictional Corvallen University.", ABOUT),
    ("programs.html", "Programs and Courses", "Degree programs and a searchable Autumn 2026 course schedule.", PROGRAMS),
    ("admissions.html", "Admissions", "Application deadlines, requirements and campus visits for 2027 entry.", ADMISSIONS),
    ("tuition-fees.html", "Tuition and Fees", "Tuition, mandatory fees, scholarships and payment deadlines for 2026-27.", TUITION),
    ("academic-calendar.html", "Academic Calendar 2026-27", "Term dates, deadlines and exam weeks for 2026-27.", CALENDAR),
    ("student-services.html", "Student Services", "Advising, careers, wellbeing, library, IT and accessibility services.", SERVICES),
    ("housing-dining.html", "Housing and Dining", "Residence halls, room rates and meal plans for 2026-27.", HOUSING),
    ("contact.html", "Contact", "Office locations, phone numbers, emails, hours and a demo contact form.", CONTACT),
    ("404.html", "Page not found", "Page not found.", NOT_FOUND),
]

if __name__ == "__main__":
    for page in PAGES:
        render(*page)
    print(f"Built {len(PAGES)} pages")
