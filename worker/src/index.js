import RECORDER from "./recorder.html";
import GUIDES_ML from "./guides_ml.json";
import COLLAB_TARGETS from "./collab_targets.json";   // creators the owner DMs for collab posts (6 Dec)   // Malayalam guides, translated by the free AIs (translate-guides workflow)
// rl-kerala-autopilot: runs 24/7 on Cloudflare, independent of Claude.
//  - cron: posts reels (with cover, trial reels when allowed) and Stories at IST slots from the GitHub Pages library
//  - cron: pulls insights daily and rewrites content-mix weights (optimiser)
//  - webhook: answers Instagram DMs / keyword comments with a English qualifying bot, stores leads
// Secrets (wrangler secret / dashboard): IG_TOKEN, IG_USER_ID, VERIFY_TOKEN, ADMIN_KEY
// Vars: LIB_BASE (GitHub Pages base URL of library/), GRAPH (graph API base)
// KV binding: STATE

// Daily volume rises in stages (owner's plan, Nov 2026). A stage starts on its date unless KV "stage_hold" is set
// (the monitor sets it when reach per post drops sharply or Instagram flags the account), or KV "stage_force" picks one.
// Three topics share the one account but are run as if each had its own: own stages, stock, keywords, DM flow and lead label.
// co = company registration (since 1 Nov), gst = GST registration and inv = investor agreements (both from 20 Nov, same ramp).
// 19 Nov data: after 114 posts the account has 1 follower; reels reach ~100-130 non-followers each, carousels and stories
// reach 0-2 (they are shown to followers). So until 100 followers each topic keeps 2 carousels + 3 stories and the
// quota goes to reels. The 100-follower check raises carousels/stories back to 5 (KV "low_reach_mode" = "0").
const RAMP = (d0, d1, d2, d3, d4) => [
  { from: d0, reel: 5, carousel: 5, story: 5, poster: 0 },
  // owner, 13 Nov: 0 followers so carousels/posters reach ~nobody; keep them at stage-0 numbers and give the planned increase to reels
  { from: d1, reel: 13, carousel: 5, story: 5, poster: 0 },
  { from: d2, reel: 21, carousel: 5, story: 5, poster: 0 },
  { from: d3, reel: 29, carousel: 5, story: 5, poster: 0 },
  { from: d4, reel: 35, carousel: 5, story: 5, poster: 0 },
];
const LOW_REACH = { carousel: 2, story: 3 };
// ---- SEVEN MORE TOPICS (owner, 19 Nov evening): same plan, goal and automation as company registration --------------
// Each entry fills TOPICS, keywords, DM bot, fallback questions, buttons, keyword replies and lead fields below.
const Q_END = ["Could you share a phone number so our team can call you?", "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)", "Thank you! 🙏 Our team will call you shortly."];
const NEWT = {
  jobsafe: { label: "SAFE JOBS (OFFER LETTERS & PF)", noun: "fair offer letters, PF and job agreements (for employers and employees)", shift: 114,
    about: "helps both sides of a job get it right: employers learn what happens when offer letters, PF, allowances or bonds are done wrongly, and job seekers learn how to check an offer, PF deposits and agreement terms so they are not misled; no blame on any company or person",
    facts: "Every employee must get an appointment letter (Labour Codes, from 21 Nov 2025); read it before joining: role, pay and its split, hours, probation, notice, bond or penalty clauses. Allowances above 50% of pay are added back to 'wages', so very low basic pay with large allowances doesn't reduce PF or gratuity the way it used to. An employer that deducts PF must deposit it; employees can check deposits in their EPFO passbook using their UAN, and complaints can be raised on EPFO's grievance portal (EPFiGMS). A clause stopping someone from joining a competitor after leaving is generally void in India; a training bond is usually enforceable only for a reasonable amount linked to real training cost, not as a penalty. Wages due on exit must be paid within two working days (Code on Wages). Red flags in job offers: being asked to pay a 'registration', 'training' or 'security' fee to get a job, an offer with no company details you can verify, pressure to sign the same day, or keeping original certificates without a written receipt. Employers who do these things wrongly face disputes, PF recovery with interest and damages, and lost trust. Never name or accuse any company or person; never give final legal advice (labour-law professional); never state our fee.",
    qs: ["Are you an employer setting up offer letters, or someone checking an offer you received?", "What worries you: the offer letter, PF (provident fund), a bond, salary split, or something else?", "Is it already signed, or not yet?", "Roughly how many employees are involved?"],
    next: ["Talk to our team", "Is this bond valid?", "Check my PF?"],
    kws: { OFFERCHECK: ["Want the checklist to check an offer letter before you sign (or before you send one)?", "Here you go! Offer letter check:\n\n📄 Role, pay and how it's split (basic + allowances)\n⏳ Probation and notice period on both sides\n⚠️ Bond or penalty clauses: a fair bond matches real training cost\n🚫 'No competitor job after leaving' is generally void in India\n💸 Any fee asked to get the job is a red flag\n🗂 Original certificates only with a written receipt\n\nAre you the employer or the person checking an offer?"],
           PFCHECK: ["Want to know how to check that PF deducted from salary is really deposited?", "Here you go! PF check:\n\n1. Get your UAN from your employer or salary slip\n2. Check your EPFO passbook online or in the UMANG app\n3. Every month's deduction should show as a deposit\n4. Missing months? Ask HR in writing first\n5. Still missing? Raise it on EPFO's grievance portal (EPFiGMS)\n\nEmployers: PF deducted must be deposited, or you face recovery with interest and damages. Which side are you on?"] } },
  hire: { label: "HIRING STAFF", noun: "hiring employees (job post to first day)", shift: 105,
    about: "helps businesses hire well and legally: writing the role, where to find people, interviews and work tests, reference and background checks with consent, offer and appointment letters, salary structure under the Labour Codes, fixed-term hiring, onboarding and probation",
    facts: "Write the role first: tasks, skills, hours, place, pay band and who they report to. Find people through referrals, job portals, LinkedIn, campus placement cells and local groups. Use the same questions for every candidate and a short practical task related to the job. Check references, and do background checks only with the candidate's written consent. Under the Labour Codes in force from 21 Nov 2025, every employee must get an appointment letter; allowances above 50% of pay are added back to 'wages'. The Code on Wages bars discrimination on gender in recruitment and wages for the same work. Fixed-term employment is allowed, with the same pay and benefits as permanent staff, and fixed-term employees get gratuity after one year. Crossing 10 employees brings ESIC and a POSH Internal Committee; 20 brings EPF. Register the shop or office under the state's Shops Act. Onboard in writing: role, probation, policies, laptop and account access. Never state our fee; disputes go to a labour-law professional.",
    qs: ["What role are you hiring for, and how many people?", "Is it full-time, part-time, fixed-term, or a freelancer or consultant?", "How many people work for you now?", "Do you have an appointment letter and a salary structure ready?"],
    next: ["Talk to our team", "What goes in an offer?", "Fixed-term hiring?"],
    kws: { HIRING: ["Want the checklist to hire your next employee the right way?", "Here you go! Hiring checklist:\n\n📝 Write the role: tasks, skills, hours, pay band, reporting\n🔎 Find people: referrals, job portals, LinkedIn, campus, local groups\n🎯 Same questions for everyone + a short job-related task\n✅ References; background checks only with written consent\n📄 Appointment letter for every employee (Labour Codes)\n🚀 Written onboarding and probation\n\nWhich role are you hiring for?"],
           INTERVIEW: ["Want to know how to interview so you pick the right person?", "Here you go! Better interviews:\n\n1. Decide what 'good' looks like before you meet anyone\n2. Ask everyone the same questions\n3. Ask what they DID, not what they would do\n4. A short practical task related to the job\n5. Check references\n6. No questions or choices based on gender, religion or marital status\n\nHow many candidates are you interviewing?"] } },
  intern: { label: "INTERNS & APPRENTICES", noun: "taking on interns and apprentices", shift: 108,
    about: "helps businesses run internships and apprenticeships properly: when an intern is really an employee, internship letters, stipends, learning plans and mentors, confidentiality and IP, certificates, college requirements, and apprentices under the Apprentices Act with NAPS stipend support",
    facts: "An internship is for learning: a written internship letter should cover duration, hours, stipend (if any), the learning plan and mentor, confidentiality, ownership of work and IP created during the internship, and the certificate at the end. If an intern does a regular employee's full-time work for a long time, it can be treated as employment: pay fairly and don't use internships as free labour. Many colleges ask for an internship letter and a completion certificate. Apprentices are engaged under the Apprentices Act with a contract registered on the apprenticeship portal; the employer pays at least the prescribed stipend, and under NAPS the government shares 25% of the stipend, up to Rs 1,500 a month per apprentice, paid to the apprentice by direct transfer, subject to the scheme's conditions. Interns count when deciding whether a POSH Internal Committee is needed (10 or more people). Never promise jobs or stipend support; never state our fee.",
    qs: ["Are you taking interns (students) or apprentices?", "How many, for how long, and what will they work on?", "Will you pay a stipend?", "Do you have an internship letter and a mentor for them?"],
    next: ["Talk to our team", "Do I pay interns?", "Apprentice support?"],
    kws: { INTERNSHIP: ["Want the checklist to run an internship properly?", "Here you go! Internship checklist:\n\n📄 Internship letter: duration, hours, stipend, learning plan\n👩‍🏫 A mentor and real learning, not free labour\n🔒 Confidentiality and who owns the work\n🎓 College letters and a completion certificate\n⚠️ Long full-time regular work can count as employment\n\nHow many interns are you planning?"],
           APPRENTICE: ["Want to know how apprentices work, and the government stipend support?", "Here you go! Apprentices in short:\n\n1. Engaged under the Apprentices Act, contract on the apprenticeship portal\n2. You pay at least the prescribed stipend\n3. Under NAPS the government shares 25% of the stipend, up to Rs 1,500 a month per apprentice (scheme conditions apply)\n4. Structured training in a trade or role\n\nWhich roles could you train apprentices for?"] } },
  team: { label: "HR, POSH & EXITS", noun: "running a team: HR policies, POSH and employee exits", shift: 111,
    about: "helps small employers run a team fairly and legally after hiring: written HR policies, leave and hours, POSH (Internal Committee at 10+ people), performance reviews and warnings, fair process before termination, resignations and notice, full and final settlement within two working days, gratuity, relieving and experience letters, and getting laptops and access back",
    facts: "Put HR policies in writing: hours, leave, attendance, conduct, devices, data. The POSH Act applies to every workplace; with 10 or more employees (interns and part-time staff count) an Internal Committee is mandatory, and not forming it can mean a fine up to Rs 50,000. Review performance regularly and document warnings; follow a fair process (notice of the issue, a chance to explain) before any termination. Resignation and notice terms come from the appointment letter. Under the Code on Wages (in force from 21 Nov 2025) wages due on resignation, removal, dismissal or retrenchment must be paid within two working days; gratuity and some other dues follow their own timelines. Gratuity: after 5 years of continuous service for permanent staff, after 1 year for fixed-term employees. Give relieving and experience letters; recover laptops, data and account access on the last day. Never state our fee; disputes go to a labour-law professional.",
    qs: ["How many people work for you now?", "Do you have written staff (HR) policies and appointment letters?", "Is there a POSH Internal Committee (the committee for workplace sexual-harassment complaints, needed at 10+ people)?", "Is someone joining, leaving, or is there a problem with an employee right now?"],
    next: ["Talk to our team", "POSH at 10 staff?", "Final settlement?"],
    kws: { POSH: ["Want the POSH checklist for your workplace?", "Here you go! POSH in short:\n\n🛡 The POSH Act applies to every workplace\n👥 10+ employees (interns and part-timers count): Internal Committee is mandatory\n👩‍⚖️ Led by a senior woman, with an external member\n📋 A written policy, awareness sessions, and the annual report\n⚠️ No committee can mean a fine up to Rs 50,000\n\nHow many people work with you?"],
           EXIT: ["Want the checklist for when an employee leaves?", "Here you go! When someone leaves:\n\n1. Notice period as per the appointment letter\n2. Wages due paid within 2 working days of exit (Code on Wages)\n3. Gratuity if eligible: 5 years, or 1 year for fixed-term staff\n4. Relieving and experience letters\n5. Laptop, data and account access back on the last day\n\nIs someone leaving your team now?"] } },
  price: { label: "PRICING", noun: "pricing your product or service", shift: 99,
    about: "helps founders and small businesses set prices that cover every cost and leave a real margin: cost-plus vs value-based pricing, margin vs markup, GST and MRP rules, discounts, and pricing for shops and distributors (we never quote our own fees)",
    facts: "Know every cost first: materials or stock, your time, rent and bills, packing and delivery, payment gateway and marketplace charges, returns, and GST. Cost-plus pricing adds a margin to cost; value-based pricing starts from what the result is worth to the customer; competitor prices are a check, not the answer. Margin is profit as a share of the selling price; markup is profit as a share of cost (a 50% markup is only about a 33% margin). Say clearly whether a price includes GST; registered businesses charge GST on top or include it, but the invoice must show it. Packaged goods sold in shops must show the MRP, inclusive of all taxes, and must not be sold above the MRP (Legal Metrology rules). Shops and distributors need their own margin, so work back from the shelf MRP. Discounts must stay above cost; a discount on a thin margin can mean selling at a loss. Raise prices with notice to existing customers and a reason. Never state what OUR services cost; never quote prices for the person's business as fact (give the method).",
    qs: ["What do you sell, and to whom: consumers, businesses, or both?", "How do you set your price now: costs plus a margin, what competitors charge, or a guess?", "Do you know your full cost per unit or per project, including GST and platform charges?", "Are you selling through shops, distributors or marketplaces as well?"],
    next: ["Talk to our team", "Margin vs markup?", "How to raise prices?"],
    kws: { PRICING: ["Want the checklist to set a price that actually leaves profit?", "Here you go! Pricing in short:\n\n🧾 Count EVERY cost: stock, your time, rent, delivery, platform and gateway charges, GST\n➕ Cost-plus: cost + margin\n💎 Value-based: what the result is worth to the customer\n👀 Competitor prices: a check, not the answer\n🏷 Packaged goods: MRP includes all taxes, never sell above it\n\nWhat do you sell, and how do you price it now?"],
           MARGIN: ["Want to know the difference between margin and markup (and why it matters)?", "Here you go! Margin vs markup:\n\n📈 Markup = profit as a share of COST\n💰 Margin = profit as a share of the SELLING price\n⚠️ A 50% markup is only about a 33% margin\n🏪 Shops and distributors need their own margin: work back from the MRP\n🏷 Discounts must stay above cost\n\nDo you know your margin per sale?"] } },
  b2b: { label: "B2B DEALS", noun: "B2B deals and collaborations (what to check before you finalise)", shift: 102,
    about: "helps businesses get a B2B deal or collaboration right before they finalise it: checking the other company, a written agreement (not just WhatsApp), scope, payment terms and milestones, GST invoicing, MoU vs binding contract, exclusivity, IP, confidentiality, termination and disputes",
    facts: "Before finalising a deal with another business: check them (GSTIN on the GST portal's taxpayer search, company or LLP details on the MCA portal, past work and references). Put it in a written agreement signed by both sides; WhatsApp messages alone cause disputes. The agreement should cover exact scope and deliverables, price and payment terms with milestones and advance, delivery dates and what happens if they slip, who owns the work and any IP, confidentiality (an NDA if ideas or data are shared), exclusivity (only if both agree and for a limited time), termination and notice, and how disputes are settled and where. An MoU or letter of intent is often NOT binding unless it says so; don't start full work on an MoU alone. Agreements should be stamped as the state's stamp law requires. Invoices must follow GST rules if registered; check whether TDS applies to the payment. If the supplier is a Udyam-registered micro or small enterprise, the buyer must pay within the agreed time, never more than 45 days (15 days if there is no written agreement), or owe interest; delays can go to the MSME Samadhaan portal. For collaborations: who invests what, who invoices the customer, how revenue or profit is split and calculated, and what happens when one side leaves. Never give legal advice as final; complex deals go to a lawyer. Never state our fee.",
    qs: ["What is the deal: selling a service, supplying goods, a collaboration or a partnership with another business?", "Do you have anything in writing yet: an MoU, an email, a contract, or only WhatsApp?", "What are the payment terms: advance, milestones, or payment after delivery?", "Is either side Udyam-registered (the free MSME registration for small businesses), and are both GST-registered?"],
    next: ["Talk to our team", "Is an MoU binding?", "Payment terms?"],
    kws: { DEAL: ["Want the checklist of what to check before you finalise a B2B deal?", "Here you go! Before you finalise a B2B deal:\n\n🔍 Check them: GSTIN on the GST portal, company details on MCA, references\n📝 A signed written agreement, not just WhatsApp\n📋 Exact scope and deliverables\n💰 Payment terms, milestones, advance, late-payment terms\n©️ Who owns the work and IP; confidentiality\n🚪 Termination, notice and how disputes are settled\n\nWhat kind of deal is it?"],
           MOU: ["Want to know when an MoU binds you (and when it doesn't)?", "Here you go! MoU vs contract:\n\n1. An MoU or letter of intent is often NOT binding unless it says so\n2. Don't start full work on an MoU alone\n3. Move to a signed agreement: scope, payment, IP, exit\n4. Stamp it as your state's stamp law requires\n5. Collaborations: who invests, who invoices, how the split is calculated\n\nDo you have an MoU or a full agreement right now?"] } },
  gtm: { label: "GO-TO-MARKET", noun: "go-to-market plans and getting your first customers", shift: 93,
    about: "helps founders and small businesses plan how they will reach and win their first customers: who the first customer is, which one channel to test first, pricing and margins, founder-led first sales, and the go-to-market (GTM) part of pitch decks and project reports",
    facts: "A go-to-market (GTM) plan says: who exactly the first customer is (one niche, one city or one type of business), the one problem you solve for them, where they already spend time and how they buy, and ONE main channel to test first (WhatsApp and Instagram, a Google Business Profile for local search, referrals, direct calls to businesses, distributors or retailers, online marketplaces). Price from the value to the customer and your margin, and test it; distributors and shops need a margin of their own, so work back from the shelf price. Track what it costs to win each customer against what that customer brings over time (repeat orders) and stop channels that don't pay back. First sales are usually founder-led: the founder sells, learns the objections, then writes the sales script. Launch small, in one place, before spending on ads everywhere. Investors and banks expect a GTM plan in pitch decks and project reports. Never promise sales, customers, leads or results; never state our fee.",
    qs: ["What are you selling, and who exactly is your first customer?", "Have you made any sales yet? Roughly how many customers so far?", "Which channel are you trying now: Instagram/WhatsApp, shops or distributors, direct to businesses, or online marketplaces?", "Is this for your own launch, or for a pitch deck or project report?"],
    next: ["Talk to our team", "Which channel first?", "Pricing and margins?"],
    kws: { GTM: ["Want the checklist for a go-to-market plan that gets your first customers?", "Here you go! Go-to-market (GTM) plan in short:\n\n🎯 One first customer: one niche, one place\n📍 Where they already are, and how they buy\n📣 ONE channel to test first, not ten\n💰 Price from value and margin (shops and distributors need theirs too)\n📊 Cost to win a customer vs what they bring over time\n\nWhat are you selling, and to whom first?"],
           FIRSTSALE: ["Want to know the mistakes that delay the first sale?", "Here you go! First-sale mistakes:\n\n1. Selling to 'everyone' instead of one clear customer\n2. Spending on ads before the founder has sold by hand\n3. Trying every channel at once\n4. No margin left for distributors or shops\n5. Not tracking what each customer costs to win\n\nHave you made your first sales yet?"] } },
  lean: { label: "LEAN VALIDATION", noun: "lean validation: MVPs, quick experiments and when to pivot", shift: 96,
    about: "helps founders test their riskiest assumption cheaply before building more: choosing the right MVP (minimum viable product), setting a pass mark before the test, customer interviews that give real evidence, reading the results, and deciding to continue, change one thing or pivot",
    facts: "Find the riskiest assumption (will people pay? can we reach them? can we deliver?) and test it cheaply before building more. Build-measure-learn: build the smallest test, measure real behaviour, decide. An MVP (minimum viable product) is the smallest thing that tests the assumption, not a cheap version of the full product: for example a landing page or WhatsApp catalogue taking pre-orders or a waitlist, a 'concierge' service done by hand, a 'Wizard of Oz' test where it looks automatic but people do the work behind it, or a pilot with a few customers. Decide the pass mark before the test (for example how many paid pre-orders out of how many people asked). In customer interviews ask what people did in the past and what they paid, not whether they 'would buy'; compliments are not evidence. Payment, pre-orders and repeat use are the strongest signals. After each test: continue, change one thing, or pivot (change the customer, the problem or the channel, keeping what you learned). Taking pre-payments needs clear refund terms and honest delivery dates. Never promise success or funding; never state our fee.",
    qs: ["What is the idea or product, and what have you built so far?", "What is the one thing you're least sure about: will people pay, can you reach them, or can you deliver?", "Have you spoken to customers or taken any pre-orders or payments yet?", "Are you deciding whether to continue, change something or pivot?"],
    next: ["Talk to our team", "Which MVP fits?", "Should I pivot?"],
    kws: { LEAN: ["Want the checklist to test your idea cheaply before building more?", "Here you go! Lean validation in short:\n\n⚠️ Find your riskiest assumption first\n🧪 Test it with the smallest MVP (minimum viable product): pre-orders, a landing page, doing it by hand\n🎯 Set the pass mark BEFORE the test\n💬 Ask what people did and paid, not 'would you buy?'\n💸 Payment and repeat use beat compliments\n\nWhat's the one thing you're least sure about?"],
           PIVOT: ["Want the checklist to decide: continue, change one thing, or pivot?", "Here you go! Continue or pivot?\n\n1. Did the test hit the pass mark you set before?\n2. Who paid or came back, and who didn't?\n3. Change ONE thing (customer, problem or channel) and test again\n4. Pivot keeps what you learned; it isn't starting from zero\n5. Never keep building on compliments alone\n\nWhat did your last test show?"] } },
  acc: { label: "MONTHLY COMPLIANCE", noun: "GST returns, accounts and ITR", shift: 51,
    about: "files GST returns, keeps accounts and files income-tax returns and TDS for small businesses and freelancers every month",
    facts: "GST returns are due even in months with no sales (nil returns). Since the July 2025 tax period, the GST portal blocks filing a return once 3 years have passed from its due date, so old gaps stay on record for good. From the July 2025 period, the sales figure GSTR-3B takes from GSTR-1 can't be edited in 3B; mistakes are fixed in GSTR-1A before filing 3B. GST rates were reset on 22 September 2025 (slabs of 5% and 18%, plus 40% for a few goods), so old invoice rates may now be wrong. The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026: 'Tax Year' replaces assessment year and previous year, and section numbers changed. A late income-tax return costs a fee of Rs 1,000 if income is up to Rs 5 lakh and Rs 5,000 above that. Freelancers and professionals may use presumptive taxation (50% of receipts treated as income) under the conditions in the Act. Always tell them to check this year's due dates with the team; never state a tax amount for them or our fee.",
    qs: ["Is your business GST-registered, and are your returns up to date?", "Who keeps your accounts now: yourself, an accountant, or nobody yet?", "Is it a proprietorship, LLP (limited liability partnership) or company, or are you a freelancer?", "Any GST or income-tax notice you have received?"],
    next: ["Check my case", "Missed returns?", "Freelancer ITR?"],
    kws: { ITR: ["Want our checklist so your GST and income-tax filings never slip?", "Here you go! Monthly compliance in short:\n\n📅 GST returns every period, even with no sales (nil return)\n⛔ Since July 2025, GST returns older than 3 years can't be filed at all\n🔒 GSTR-3B sales figures now come locked from GSTR-1: fix mistakes in GSTR-1A first\n🧾 New Income-tax Act from 1 April 2026: 'Tax Year', new section numbers\n⏰ Late income-tax return: fee of Rs 1,000 or Rs 5,000\n\nAre your GST returns up to date?"],
           ACCOUNTS: ["Want to know what your monthly accounts should cover?", "Here you go! Monthly accounts for a small business:\n\n1. Every sale and purchase bill recorded\n2. Bank statement matched with the books\n3. GST returns filed from the books, not guesses\n4. TDS deducted and paid where it applies\n5. Year-end: income-tax return from the same books\n\nWho keeps your accounts now?"] } },
  kl: { label: "KERALA LICENCES", noun: "trade licence, Shops Act and professional tax", shift: 57,
    about: "gets Kerala local-body trade licences (K-SMART), Shops and Commercial Establishments Act registration and professional tax sorted for shops and small businesses",
    facts: "In Kerala a shop, office or other business place needs a licence from its local body (panchayat, municipality or corporation); municipal and corporation services now run on the K-SMART portal. Every shop and commercial establishment must register under the Kerala Shops and Commercial Establishments Act, whatever the number of workers (even none), online through the Labour Commissionerate portal within 60 days of starting, with a copy of the local-body licence attached; the registration is renewed every year. Professional tax was revised from 1 October 2024; it is collected by the local body, the employer deducts it from salaries and pays it, and the maximum is Rs 2,500 a year. GST or FSSAI does not replace the local-body licence. Local-body rules for home businesses were being changed in 2025: tell them to check the current rule with the team. Never state penalties or our fee.",
    qs: ["What kind of business is it, and where: a shop, office, home or rented building?", "Is it inside a panchayat, municipality or corporation area?", "Do you already have a local-body licence, GST or FSSAI (food licence)?", "Do you have staff on salary?"],
    next: ["Check my case", "Shop with no staff?", "Professional tax?"],
    kws: { SHOPS: ["Want the checklist of licences a Kerala shop or office needs?", "Here you go! Kerala business place checklist:\n\n🏛 Local-body licence (panchayat / municipality; K-SMART in towns)\n📝 Shops and Commercial Establishments Act registration within 60 days of starting, even with no staff\n🔁 Renew the Shops Act registration every year\n💼 Professional tax if you have staff on salary (max Rs 2,500 a year)\n\nGST or FSSAI don't replace these. What kind of business is it?"],
           KSMART: ["Want to know how the K-SMART business licence works?", "Here you go! Local-body licence in short:\n\n1. Apply to your local body; towns and cities use the K-SMART portal\n2. Keep building and ownership or rent papers ready\n3. Get this licence first: the Shops Act registration needs its copy\n4. Renew on time\n\nIs your business in a panchayat or a municipality?"] } },
  nri: { label: "PRAVASI FOUNDER", noun: "pravasi business loans and NRI filings", shift: 63,
    about: "helps Gulf returnees and NRI founders with bank-ready project reports for NORKA NDPREM, Mudra and PMEGP loans, and with RBI (FEMA) filings when NRIs invest in a company",
    facts: "NORKA Roots' NDPREM scheme: bank loans of Rs 1 lakh to Rs 30 lakh for Keralites who have returned home for good after working abroad for at least 2 years, with a 15% capital subsidy (up to Rs 3 lakh) and, for those who repay on time, a 3% interest subsidy for the first 4 years, through partner banks; exact subsidy release rules are set by NORKA and the bank, so tell them to check with the team. Mudra: the Rs 20 lakh Tarun Plus level is only for borrowers who have repaid an earlier Tarun loan. PMEGP loans are decided by banks, and a strong project report matters. When a company issues shares to a non-resident (NRI), it must report form FC-GPR to RBI within 30 days of allotment; a share transfer with a non-resident is reported in FC-TRS within 60 days; companies with foreign investment file the annual FLA return by 15 July. The bank decides every loan: never promise a sanction or subsidy, never state our fee.",
    qs: ["Have you worked abroad, and for how long? Are you back in Kerala now?", "What business do you want to start or grow?", "Roughly how much funding do you need, and how much can you put in yourself?", "Is any NRI (someone living abroad) putting money into a company as shares?"],
    next: ["Check my case", "Am I eligible?", "NRI investing?"],
    kws: { PRAVASI: ["Want the checklist for a returnee business loan with NORKA support?", "Here you go! NORKA NDPREM in short:\n\n✈️ For Keralites back home for good after at least 2 years abroad\n🏦 Bank loans from Rs 1 lakh to Rs 30 lakh through partner banks\n💰 15% capital subsidy (up to Rs 3 lakh), plus 3% interest subsidy for the first 4 years if you repay on time\n📄 A strong project report decides a lot\n\nThe bank decides the loan. How long did you work abroad?"],
           NORKA: ["Want to know what banks look for in a returnee's project report?", "Here you go! A bank-ready project report has:\n\n1. What you will sell and to whom\n2. Cost of the project and how much you put in\n3. Monthly sales and expense estimates\n4. How the loan is repaid\n5. Your experience, including what you did abroad\n\nWhat business are you planning?"] } },
  pay: { label: "PAYROLL & PF/ESI", noun: "payroll, EPF and ESIC", shift: 69,
    about: "runs payroll and EPF and ESIC registration and monthly returns for small employers, under the new Labour Codes",
    facts: "The four Labour Codes came into force on 21 November 2025. ESIC now applies to establishments with 10 or more employees across India (wage ceiling Rs 21,000 a month). EPF applies to establishments with 20 or more employees, and its wage ceiling was raised from Rs 15,000 to Rs 25,000 a month from 17 September 2026. Under the Codes, allowances above 50% of pay are added back to 'wages', which can bring more pay under PF, and appointment letters are required. Under PM Viksit Bharat Rozgar Yojana (from 1 August 2025), EPFO-registered employers can get up to Rs 3,000 a month (the amount depends on the new employee's wage slab) for each additional employee kept at least 6 months, for 2 years (4 years in manufacturing), subject to the scheme's conditions such as a minimum number of new hires. Never promise an incentive, never state our fee; disputes and inspections go to a labour-law professional.",
    qs: ["How many people work for you now, and how many will you hire this year?", "Are you registered with EPF (provident fund) or ESIC (employees' state insurance) already?", "Do your staff have appointment letters and salary slips?", "Who handles salaries and deductions now?"],
    next: ["Check my case", "When is ESIC needed?", "Hiring incentive?"],
    kws: { ESIC: ["Want the checklist for staff, PF and ESIC under the new Labour Codes?", "Here you go! Employer checklist:\n\n👥 10+ employees: ESIC (wage ceiling Rs 21,000 a month)\n🏦 20+ employees: EPF (wage ceiling Rs 25,000 a month from 17 Sep 2026)\n📃 Appointment letters for every staff member\n🧮 Allowances above 50% of pay count as wages\n\nHow many people work for you?"],
           PAYROLL: ["Want to know what a clean monthly payroll includes?", "Here you go! Monthly payroll:\n\n1. Salary slips with the right wage split\n2. PF and ESI deducted and paid on time\n3. Professional tax deducted where it applies\n4. Records kept for inspections\n\nTip: EPFO-registered employers may get up to Rs 3,000 a month per new hire for 2 years under PM-VBRY. Are you registered with EPF yet?"] } },
  dpr: { label: "PROJECT REPORT", noun: "project report (DPR) for a bank loan or scheme", shift: 30,
    about: "prepares project reports (DPRs) for bank loans and government schemes such as PMEGP and Mudra: the business plan, project cost, how it will be funded, projections and the repayment picture, in the format the bank or scheme asks for",
    facts: "A project report (often called a DPR, detailed project report) brings the proposal together for a bank or scheme: about the promoter, the business and market, project cost (machinery, setup, working capital), means of finance (own contribution and loan), projected sales, costs and profit for the coming years, and whether the business can repay the loan (banks often look at the debt service coverage ratio, DSCR). There is no single RBI format for every loan: the lender's or scheme's checklist and template come first. PMEGP applications need a project report; banks may also ask for CMA data for working-capital or larger loans, usually prepared or certified by a CA. Numbers must be realistic and match across the report; inflated sales projections are a common reason for questions or rejection. NEVER promise a loan, a sanction, a subsidy or a timeline, and never state a price or fee.",
    qs: ["What is the project report for: a bank term loan, working capital, a scheme loan (PMEGP subsidy loan, Mudra small-business loan, NORKA loan for returned expats) or something else?", "What is the business, and is it new or already running?", "Roughly what will the project cost cover: machinery, shop setup, stock, working capital?", "Has a bank or officer already asked for the report, and by when?"],
    next: ["Check my case", "What goes in a DPR?", "Which loan scheme?"],
    kws: { PROJECTREPORT: ["Want the checklist of what a bank project report must have?", "Here you go! What a project report (DPR) usually covers:\n\n👤 About you and the business\n🏭 Project cost: machinery, setup, working capital\n💰 Means of finance: your share + loan\n📈 Sales, costs and profit for the next few years\n🏦 Can it repay? (banks check DSCR)\n\nThe bank's or scheme's own format comes first. Which loan is it for?"],
           DPR: ["Want to know the mistakes that get project reports questioned by the bank?", "Here you go! Common project report mistakes:\n\n1. Sales projections far above what the market supports\n2. Numbers that don't match between sections\n3. Working capital left out\n4. Not using the bank's or scheme's format\n5. No clear repayment picture\n\nIs this for a new business or an existing one?"] } },
  deck: { label: "PITCH DECK", noun: "pitch deck", shift: 42,
    about: "prepares pitch decks for every purpose (investor fundraising, demo days and pitch events, grant and incubator applications, bank or lender meetings, and sales decks for clients) and makes sure the numbers match the projections and the data room",
    facts: "A pitch deck is a short slide presentation of the business. Different purposes need different decks: an investor deck (problem, solution, market, traction, business model, competition, team, the ask and use of funds), a short demo-day or pitch-event deck (a few slides for a timed pitch), a grant or incubator application deck (KSUM and other programmes look at the idea, stage, team and how the money will be used), a lender or bank deck (repayment ability, cash flows, security), a sales deck for clients (their problem and your solution, proof, process), and a one-page summary sent before a meeting. Investors often see the deck before meeting you, so the story should be clear in a few slides. Numbers in the deck must match the financial projections and the data room; inflated traction loses trust. NEVER promise funding, an investor, selection, a grant or any result, and never state a price or fee.",
    qs: ["What is the deck for: investors, a demo day or pitch event, a grant or incubator application, a bank, or clients?", "What does the business do, and what stage is it at: idea, prototype, revenue?", "Do you already have financial projections and a current deck?", "Is there a date for the pitch or application?"],
    next: ["Check my case", "Which deck do I need?", "What slides go in?"],
    kws: { PITCHDECK: ["Want the slide-by-slide checklist for an investor pitch deck?", "Here you go! A typical investor pitch deck:\n\n1. Problem\n2. Solution\n3. Market\n4. Traction so far\n5. Business model\n6. Competition\n7. Team\n8. The ask and how you'll use the money\n\nNumbers must match your projections. What stage is your startup at?"],
           DECK: ["Want to know which kind of pitch deck you need?", "Here you go! Different decks for different rooms:\n\n💼 Investor deck: full story + the ask\n⏱ Demo day: a few slides for a timed pitch\n🏛 Grant / incubator: idea, stage, team, use of money\n🏦 Bank: cash flows and repayment\n🤝 Sales deck: the client's problem and your proof\n📄 One-pager: sent before the meeting\n\nWhich one are you preparing?"] } },
  cap: { label: "CAP TABLE & SHARES", noun: "cap table and share records", shift: 60,
    about: "prepares and cleans up cap tables and share records for companies: who owns what, share issues and transfers, the register of members, the filings that go with them, and demat where it applies, so the records match before investors look",
    facts: "A cap table shows who owns how many shares (founders, investors, ESOP pool) and how that changes after each round. It must match the company's own records: share certificates or demat records, the register of members, and the filings with the ROC for every share issue and transfer (for example the return of allotment, form PAS-3, after shares are allotted). Investors check that the cap table matches these records during due diligence; mismatches are a common red flag. Under MCA rules (Rule 9B, PAS Rules), private companies other than small companies must issue and transfer securities only in demat form (the deadline was extended to 30 June 2025), and must demat promoters' and directors' holdings before a new issue; small companies are exempt. Dilution: each new round reduces existing holders' percentage. Promises of shares to early helpers or advisers should be written down and approved properly. NEVER state a company value or a price or fee, and never promise funding.",
    qs: ["Is the company a private limited company, and how many shareholders are there now?", "Have shares been issued or transferred after incorporation, and were the ROC filings (forms to the Registrar of Companies) done?", "Are the shares in physical certificates or demat?", "Is an investor round, ESOP pool (shares set aside for employees) or share transfer coming up?"],
    next: ["Check my case", "What's a cap table?", "Do I need demat?"],
    kws: { CAPTABLE: ["Want the checklist to make sure your cap table matches your company records?", "Here you go! Cap table check before investors look:\n\n📊 Cap table: who holds how many shares\n📜 Matches the register of members\n🧾 Every share issue filed with ROC (e.g. PAS-3)\n🔐 Demat done if your company must\n✍️ Any promised shares written and approved\n\nMismatches are a common due diligence red flag. Is a round coming up?"],
           SHARES: ["Want to know the share record rules private companies often miss?", "Here you go! Share record rules often missed:\n\n1. File the return of allotment (PAS-3) after issuing shares\n2. Keep the register of members up to date\n3. Private companies other than small companies must use demat for share issues and transfers\n4. Demat promoters' and directors' shares before a new issue\n5. Put promised shares in writing\n\nAre your shares physical or demat?"] } },
  esop: { label: "ESOP", noun: "ESOP plan for employees", shift: 66,
    about: "sets up ESOP plans for private companies and startups: the scheme, pool size, vesting, approvals and filings, and explains to the team how ESOPs work and are taxed",
    facts: "An ESOP gives employees the option to buy company shares later at a fixed price. Private companies issue ESOPs under Section 62(1)(b) of the Companies Act, 2013 and Rule 12 of the Share Capital Rules, with shareholders' approval by special resolution. There must be at least one year between grant and vesting. Normally promoters and directors holding more than 10% cannot get ESOPs, but a DPIIT-recognised startup can grant them to such people for up to 10 years from incorporation. Tax: when an employee exercises the option, the difference between the share's fair value and the exercise price is taxed as salary (a perquisite); when the shares are sold later, capital gains tax applies. Employees of eligible startups with the Inter-Ministerial Board certificate (Section 140 of the Income-tax Act, 2025, earlier 80-IAC) can defer the tax at exercise; DPIIT recognition alone is not enough. ESOP pools reduce founders' percentage and appear in the cap table investors check. NEVER promise the value of options, a payout, a valuation or tax savings, and never state a price or fee.",
    qs: ["Is the company a private limited company, and does it have DPIIT recognition (the government's Startup India certificate)?", "Who should get ESOPs: early employees, key hires, co-founders or advisers?", "Is there an existing ESOP plan (employee stock options) or promises made to anyone already?", "Is an investor round coming that may ask for an ESOP pool?"],
    next: ["Check my case", "How do ESOPs work?", "How are they taxed?"],
    kws: { ESOP: ["Want the checklist to set up an ESOP plan for your team?", "Here you go! Setting up an ESOP plan:\n\n1. Private limited company\n2. Scheme approved by shareholders (special resolution)\n3. Decide the pool size and who gets options\n4. Vesting: at least 1 year between grant and vesting\n5. Record it in the cap table and filings\n\nDPIIT-recognised startups (Startup India certificate) can include founders for 10 years from incorporation. Who do you want to give ESOPs to?"],
           OPTIONS: ["Want to know how ESOPs are taxed for employees?", "Here you go! How ESOPs are taxed:\n\n💼 At exercise: fair value minus exercise price is taxed as salary\n📈 At sale: capital gains on the rise after exercise\n⏳ Eligible startups with the 80-IAC tax certificate (from the government's Inter-Ministerial Board): employees can defer the exercise tax\n⚠️ DPIIT recognition (Startup India certificate) alone doesn't give the deferral\n\nIs your company DPIIT-recognised (the government's Startup India certificate)?"] } },
  contract: { label: "BUSINESS CONTRACTS", noun: "business contracts (client, vendor, service and employment agreements)", shift: 72,
    about: "drafts and reviews business contracts: client and service agreements, vendor and supplier agreements, employment and consultant agreements, and properly stamped agreements that hold up when there's a dispute",
    facts: "Key business contracts: client or service agreements, vendor and supplier agreements, employment and consultant agreements, rent or lease agreements, and distributor or franchise agreements. A good contract covers: the parties, scope of work or goods, price and payment terms, delivery and timelines, who owns the work (IP), confidentiality, liability limits, termination, and how disputes are resolved. In Kerala, agreements are governed by the Kerala Stamp Act, 1959: an agreement that is not properly stamped can be refused as evidence until the deficit duty and a penalty are paid; e-stamping is available. Some documents (such as leases above a certain term) must also be registered. Messages and emails can help prove a deal but a signed written contract is far stronger. Investors check key customer and vendor contracts during due diligence. NEVER promise the outcome of a dispute or recovery of money, never give a stamp duty amount unless it's from the official schedule, and never state a price or fee.",
    qs: ["Which contract do you need: with a client, a vendor or supplier, an employee or consultant, or something else?", "Is this a new deal, or a dispute about an existing one?", "Is there anything written already (a quote, emails, WhatsApp messages, a draft)?", "When does it need to be signed?"],
    next: ["Check my case", "What should it include?", "Is WhatsApp enough?"],
    kws: { CONTRACT: ["Want the checklist of what every business contract must include?", "Here you go! Every business contract should cover:\n\n👥 Who the parties are\n📋 Exactly what's delivered (scope)\n💰 Price and payment terms\n📅 Delivery and timelines\n©️ Who owns the work (IP)\n🔒 Confidentiality\n🚪 Termination and how disputes are settled\n\nAnd it must be properly stamped. Is it with a client or a vendor?"],
           VENDOR: ["Want to know what to check before signing with a vendor or supplier?", "Here you go! Before signing with a vendor:\n\n1. Exact specs, quantity and quality standard\n2. Delivery dates and what happens if they're late\n3. Payment terms tied to delivery\n4. Who bears defects and returns\n5. Termination and dispute terms\n6. Properly stamped and signed\n\nWhat are you buying from them?"] } },
  inc: { label: "INCUBATION & GRANTS", noun: "incubation and startup grants", shift: 75,
    about: "helps startups pick the right incubator and grant or scheme, check incubation agreements before signing, and get the papers ready (company, DPIIT, KSUM Unique ID, projections, pitch deck) for grants and incubation calls",
    facts: "Incubation is not the same as funding. Many incubators give no cash but give other benefits: workspace, mentors, lab or Fab Lab access, investor connects, cloud credits, legal and compliance help, support letters for DPIIT and tax-holiday applications, and market access. Kinds: government and academic incubators (DST NIDHI-TBIs, IIT / IIM / NIT incubators, BIRAC BioNEST), Atal Incubation Centres (the AIM grant goes to the incubator, not to the startup), KSUM incubators and IEDCs in Kerala, corporate incubators and accelerators (may want pilots, exclusivity or first look), private accelerators (usually invest for equity), and virtual programmes. Some incubators take a small equity stake for incubation services and more for any seed money: read the incubation agreement for the equity %, whether it's shares or a convertible, IP ownership (IP should stay with the startup), exclusivity or first right on your next round, lock-in and exit, monthly fees, grant clawback, board or veto rights. Some grants and schemes only reach you through an incubator (for example NIDHI-PRAYAS through PRAYAS centres, BIRAC BIG through partner incubators). The Startup India Seed Fund Scheme stopped taking new startup applications on 31 May 2026. Startup India Fund of Funds invests through SEBI-registered funds and is not a grant; startups can't apply to it directly. Grants come with conditions: milestones, tranches, utilisation certificates, the founder's own margin money, limits on what they can pay for (usually not founder salaries or rent), and return of unused money. Some schemes are loans or equity, not grants (KSUM seed fund is a soft loan). NEVER promise selection, a grant, funding or an amount, never state an amount above an official 'up to' limit, never say a scheme is open without checking the live call, and never state a price or fee.",
    qs: ["What stage is the startup at: idea, prototype, or earning revenue?", "Is it registered as a private limited company or LLP? Does it have DPIIT recognition (the government's Startup India certificate) and a KSUM Unique ID (Kerala Startup Mission's ID for startups)?", "What do you need most: money, mentoring and space, lab access, or investor connects?", "Has an incubator already offered you a place or an agreement to sign?"],
    next: ["Check my case", "Which incubator fits?", "Check my agreement"],
    kws: { INCUBATION: ["Want the checklist to pick the right incubator (and what to check before signing)?", "Here you go! Before you join an incubator:\n\n💰 Does it give money, or only space and mentoring?\n📊 How much equity does it take, and for what?\n©️ Does the IP stay with your startup?\n🔒 Any exclusivity or first right on your next round?\n🚪 Lock-in, exit and monthly fees\n🎯 Which grants it can route to you\n\nIncubated doesn't mean funded. What stage is your startup at?"],
           SCHEME: ["Want to know how startup grants really work (the conditions nobody mentions)?", "Here you go! How grants really work:\n\n1. Paid in tranches, not all at once\n2. Next tranche after a progress report and utilisation certificate\n3. You put in your own share (margin money)\n4. Usually can't pay founder salaries or rent\n5. Some 'funds' are loans or equity, not grants\n6. Check the live call: schemes open and close\n\nWhich grant are you looking at?"] } },
  clause: { label: "AGREEMENT CLAUSES", noun: "risky clauses in business and investor agreements", shift: 78,
    about: "reviews agreements before you sign and flags risky clauses: vague scope, payment terms, one-sided termination, unlimited liability, IP ownership, auto-renewal, exclusivity, non-competes, far-away arbitration, and investor terms such as liquidation preference, anti-dilution and drag-along",
    facts: "Clauses that commonly hurt small businesses: vague scope ('build an app' with no deliverables or acceptance criteria); no payment dates or late-payment interest (registered micro and small suppliers must be paid within the agreed time, never more than 45 days, or 15 days with no written agreement, and late payment carries compound interest at three times the RBI bank rate under the MSMED Act, whatever the contract says); one-sided termination with no payment for work done; unlimited liability or indemnity (cap it, usually to fees paid, and exclude indirect losses); IP left with the developer or vendor (assign all IP and source code to the company on payment); auto-renewal with a long notice window; exclusivity with no sales target; post-termination non-competes (an agreement restraining someone from a lawful trade is void to that extent under Section 27 of the Indian Contract Act, except on sale of goodwill; restraints during the contract are generally fine; Delhi High Court, Varun Tyagi v. Daffodil Software, 2025); arbitration seat in a far-away city; no dispute-resolution steps; missing confidentiality; 'penalty' figures (under Section 74 courts award reasonable compensation up to the stated amount, not automatically the full figure). An unstamped agreement is not void, but courts won't admit it as evidence until the duty and a penalty are paid (Supreme Court, 7 judges, Dec 2023); Kerala offers e-stamping. Electronic contracts and Aadhaar eSign are valid under the IT Act, with exceptions such as wills and property sale. Investor terms to understand: liquidation preference (1x non-participating is founder-friendlier than participating), anti-dilution (full ratchet hurts founders far more than broad-based weighted average), drag-along (needs a minimum price and thresholds), tag-along, founder vesting and good / bad leaver, reserved matters and vetoes, ROFR timelines, board control, and put options (avoid personal founder liability). Leases and franchises: lock-in with rent for the rest of the term, yearly escalation, deposit refund terms, royalty on gross sales, no territory protection. NEVER say a template is court-proof or 100% enforceable, never say non-competes are always void, never state a stamp duty amount or an interest rate figure, never promise the outcome of a dispute, and never state a price or fee; this is general information, not legal advice for a specific case.",
    qs: ["What kind of agreement is it: with a client, vendor, developer, investor, landlord or franchisor?", "Has it been signed already, or are you about to sign?", "Which part worries you: payment, scope, termination, IP (who owns the work), non-compete, investor terms, or something else?", "Is there a dispute already, or a deadline to sign?"],
    next: ["Check my case", "Check my agreement", "Investor terms?"],
    kws: { CLAUSE: ["Want the list of red-flag clauses to check before you sign any agreement?", "Here you go! Red flags before you sign:\n\n🚩 Vague scope: no list of deliverables\n🚩 No payment dates or late-payment interest\n🚩 Only they can terminate\n🚩 Unlimited liability or indemnity\n🚩 IP stays with the vendor or developer\n🚩 Auto-renewal you'll forget\n🚩 Arbitration in a far-away city\n🚩 Not stamped\n\nWhat kind of agreement are you signing?"],
           REDFLAG: ["Want the investor term sheet clauses founders should understand before signing?", "Here you go! Investor clauses to understand:\n\n1. Liquidation preference: 1x non-participating vs participating\n2. Anti-dilution: full ratchet vs weighted average\n3. Drag-along: can they force a sale?\n4. Founder vesting and good / bad leaver\n5. Vetoes on everyday decisions\n6. Put options with personal liability\n\nHave you received a term sheet?"] } },
  sweat: { label: "EQUITY FOR WORK", noun: "giving equity instead of paying (developers, agencies, advisors)", shift: 81,
    about: "helps founders who plan to give equity instead of cash to a developer, agency, freelancer or advisor: whether to do it at all, the legal route, how much and on what terms, with vesting, milestones, IP assignment and account ownership protected",
    facts: "Giving equity instead of paying is often the most expensive way to pay. Risks: giving too much too early; no vesting, so someone who leaves after a few months keeps a big stake; the code, designs, GitHub, cloud, domain and App Store / Play Store accounts held in the developer's or agency's name; IP never assigned to the company (fails investor due diligence); 'dead equity' with people no longer involved, which worries investors; disputes over what the work was worth; and tax for the person who receives shares. Legal routes in India: sweat equity under Section 54 of the Companies Act and Rule 8 can be issued only to employees and directors, with a special resolution and a registered valuer's report, within limits (startups have higher limits for 10 years from incorporation), and is locked in for 3 years; a 3-year lock-in only stops selling, it is not vesting. ESOPs are only for employees and directors, not outside agencies. For an outside developer or agency the route is usually a properly valued share issue with the right approvals, or cash plus a smaller vesting stake, or a convertible arrangement, or a contract-based upside (phantom equity). Angel tax (Section 56(2)(viib)) no longer applies from AY 2025-26, but the person receiving shares can still be taxed. Non-resident recipients need FEMA compliance. Protective terms: vesting with a cliff or milestone vesting (MVP, launch, maintenance), present assignment of all IP to the company, repositories and accounts in the company's name with the founder as admin, good-leaver / bad-leaver and buy-back of unvested shares, confidentiality and non-solicit during the term (post-term non-competes on individuals are generally void), and a cap on advisor equity that vests only while they help. Is the person a real co-founder (full-time, long-term) or a vendor paid in equity? Treat them differently. NEVER say sweat equity can be issued to an outside agency, never say there's no tax, never give a 'standard' percentage, never state a company value or a price or fee.",
    qs: ["Who would get the equity: a developer, an agency, a freelancer, an advisor, or a possible co-founder?", "Is the company registered as a private limited company?", "How much has been offered or asked, and has anything been signed?", "Who holds the code, domain and app store accounts right now?"],
    next: ["Check my case", "Co-founder or vendor?", "What to sign first?"],
    kws: { SWEAT: ["Want the checklist before you give equity to a developer or agency instead of paying?", "Here you go! Before you give equity for work:\n\n1. Co-founder or vendor? Treat them differently\n2. Vesting with a cliff or milestones, never all upfront\n3. All IP and source code assigned to the company\n4. GitHub, domain, cloud and app store accounts in the company's name\n5. Buy-back of unvested shares if they leave\n6. The right legal route (sweat equity is only for employees and directors)\n\nWho are you thinking of giving equity to?"],
           DEVSHARE: ["Want to know the mistakes founders make when they pay developers in equity?", "Here you go! Equity-for-work mistakes:\n\n🚩 30% given before a single line of code\n🚩 No vesting: they leave, the shares stay\n🚩 Code on the developer's personal GitHub\n🚩 Play Store account in the agency's name\n🚩 'Sweat equity' promised to an outside agency\n🚩 Tax for the receiver ignored\n\nHas anything been signed yet?"] } },
  staff: { label: "STAFF AGREEMENTS", noun: "staff agreements (appointment letters, employment and consultant agreements)", shift: 84,
    about: "prepares staff agreements for businesses and startups: appointment letters, employment agreements, consultant and intern agreements, with clear pay, probation, notice, confidentiality and IP terms that work under Indian law",
    facts: "Under the Labour Codes in force from 21 Nov 2025, employers must give employees appointment letters. A good staff agreement covers: role and reporting, pay and what counts as wages (allowances above 50% of pay are added back for wage calculations), working hours and leave, probation, notice period on both sides, confidentiality, assignment of all work and IP created on the job to the company, return of laptops, data and accounts on exit, non-solicitation of clients and staff during employment, and how disputes are handled. Consultants and freelancers need a separate consultant agreement (not an appointment letter) with scope, payment and IP assignment. Post-employment non-compete clauses are generally void under Section 27 of the Indian Contract Act (Delhi High Court, Varun Tyagi v. Daffodil Software, 2025, also set aside a post-employment non-solicit), so protect the business through confidentiality, IP assignment and restrictions during employment instead. Training bonds or 'pay us if you leave' clauses are not automatically enforceable for the full figure; under Section 74 courts allow only reasonable compensation, for example actual training costs. Agreements should be properly stamped. Shops and Establishments registration and PF / ESI rules apply separately. NEVER promise that a clause will be enforced, never state a stamp duty amount, salary figure or our price or fee; disputes go to a labour-law professional.",
    qs: ["How many staff do you have, and are they employees, consultants, interns or freelancers?", "Do they have appointment letters or signed agreements today?", "What worries you most: notice period, confidentiality, someone leaving with clients or code, probation, or a training bond?", "Is someone joining or leaving soon?"],
    next: ["Check my case", "What goes in it?", "Is non-compete valid?"],
    kws: { STAFF: ["Want the checklist of what every staff appointment letter should have?", "Here you go! Every appointment letter / staff agreement:\n\n👤 Role and who they report to\n💰 Pay, and what counts as wages\n⏳ Probation and notice period (both sides)\n🔒 Confidentiality\n©️ Work and IP created on the job belong to the company\n💻 Return of laptop, data and accounts on exit\n🤝 No poaching clients or staff while employed\n\nAppointment letters are required under the Labour Codes. How many staff do you have?"],
           OFFERLETTER: ["Want to know which staff agreement clauses don't hold up in India (and what to use instead)?", "Here you go! Clauses that often fail:\n\n🚫 'Can't join a competitor for 2 years after leaving': generally void\n🚫 'Pay ₹X if you leave early': only reasonable compensation\n🚫 No IP clause: the code may not clearly be yours\n\nUse instead:\n✅ Strong confidentiality\n✅ IP assignment to the company\n✅ Restrictions during employment\n\nIs someone joining or leaving soon?"] } },
  raise: { label: "FUNDRAISING ROUNDS", noun: "fundraising rounds, from bootstrapping and pre-seed to Series A, B and IPO", shift: 87,
    about: "helps founders plan a fundraise: which stage they are at, how much to raise and for which milestone, which instrument fits (equity, CCPS, convertible note), what dilution means, and keeping the ask the same across the pitch deck, projections and every conversation",
    facts: "Know your stage first: bootstrapping (own money and revenue), friends and family, grants and incubator support (KSUM, the Kerala Startup Mission, is the Kerala government's startup agency; DPIIT recognition is the central government's startup certificate), pre-seed (idea or prototype to first product or MVP, the minimum viable product), seed (early users or revenue, finding product-market fit), pre-Series A or bridge rounds (between seed and A), Series A (a repeatable business model with growing revenue, usually venture capital funds), Series B, C and later (scaling across markets), venture debt (loans to funded startups), and pre-IPO and IPO (listing on a stock exchange; SME platforms exist with their own SEBI eligibility rules). Signs of your stage: what you have built, how many paying customers, revenue and growth, and the team. Raise for the next milestone, with a clear use of funds: how much, for what, by when, and what it proves for the next round. The ask must be the same everywhere: if the deck says one figure and the founder says a smaller one, investors lose trust; if you raise in stages, show each stage's milestone in the deck. Preparation by stage: pitch deck, financial projections, valuation (a registered valuer's report is needed when shares are issued on a preferential basis), cap table, data room with incorporation papers, filings, agreements and IP; term sheet, then due diligence, then the share subscription agreement (SSA) and shareholders' agreement (SHA). Compliance when shares are issued: board and shareholder approval (a special resolution, filed with the ROC, the Registrar of Companies, in form MGT-14), a private placement offer letter (PAS-4), the return of allotment (PAS-3) within the time limit, updated register of members, demat where it applies, and for a foreign investor FEMA pricing and the FC-GPR filing with RBI within 30 days of allotment. Equity investors buy a share and take the risk with you; they are not promised a fixed return or guaranteed buyback, and offering one turns it into something else that needs different paperwork and advice. Instruments: equity shares, compulsorily convertible preference shares (CCPS), and convertible notes: a DPIIT-recognised startup can take a convertible note of Rs 25 lakh or more in a single tranche from a person, convertible or repayable within ten years, without it counting as a deposit. Raising from your community or many people at once is regulated: a private placement offer can go to at most 200 persons in a financial year (excluding qualified institutional buyers and ESOP employees), identified by the board; anything wider is a public offer. Market size: a bottom-up count of real customers you can reach convinces more than 'a huge industry, we take 1%'. Comparing yourself to a famous app ('Uber for X') helps people understand, but investors still ask what is different and why now. Dilution: every round reduces existing holders' percentage; keep enough for later rounds and an ESOP pool. NEVER promise funding, an investor, a valuation, a return, an exit or a timeline, never state a price or fee, and explain every abbreviation (KSUM, DPIIT, ROC, MVP, SHA, CCPS) in plain words the first time.",
    qs: ["What stage are you at: idea, community or pilot, MVP (a first simple version), or revenue?", "How much do you plan to raise, and what will it get done (which milestone)?", "Do you have a pitch deck and projections, and do they show the same figure?", "Is the company a private limited company, and does it have DPIIT recognition (the government's Startup India certificate)?"],
    next: ["Check my case", "How much should I raise?", "Which instrument?"],
    kws: { PRESEED: ["Want the checklist to plan how much to raise and for what?", "Here you go! Before you ask investors for money:\n\n🎯 The milestone this money gets you to\n🧾 Use of funds: how much, for what, by when\n📊 The same figure in your deck, projections and pitch\n🪜 If you raise in stages, show each stage's milestone\n📉 Dilution: how much of the company you give\n🚫 No promised returns or guaranteed exits\n\nWhat stage are you at?"],
           RAISE: ["Want to know the fundraising mistakes that make investors walk away?", "Here you go! Fundraising mistakes:\n\n1. A different figure in the deck and on the call\n2. Promising the investor a fixed return or exit\n3. Only big top-down market numbers\n4. 'We're the Uber of X' with nothing on what's different\n5. Collecting money from your community without the right process\n6. Giving away too much in the first round\n\nHave you started talking to investors?"] } },
  fundfit: { label: "LOAN OR INVESTOR", noun: "choosing between a loan and an investor (equity) for a business", shift: 90,
    about: "helps business owners decide whether a loan, a working-capital limit, a scheme or an equity investor fits their need, works out what each really costs, and prepares the project report and papers for the route they choose",
    facts: "Equity means giving a share of the business, and of every future profit, for as long as the investor holds it; a loan is repaid with interest and then it's over. For a steady, profitable business that needs money for stock, fit-out or expansion, a loan or working-capital limit (cash credit, overdraft) is often cheaper than giving equity, even if the interest rate looks high; compare the interest with the share of profit you would give away. Equity investors usually look for businesses that can grow many times and give them an exit; a single well-run shop may suit loans better. Collateral-free loans: under the CGTMSE credit guarantee scheme (Ministry of MSME and SIDBI), member banks and lenders give eligible micro and small enterprises loans without collateral or third-party guarantee; the guarantee ceiling was raised from 5 crore to 10 crore from 1 April 2025; approval is the bank's decision. Buying stock on credit has a hidden cost: suppliers' credit prices or lost cash discounts can cost more than a working-capital loan; work it out before choosing. A partnership firm has no shares: an investor would have to join as a partner (sharing liability under the partnership) or the business must first become an LLP or private limited company; every partner's consent matters. Schemes: PMEGP is mainly for setting up new units; check eligibility before planning expansion on it; returnee schemes such as NORKA's have their own rules. Importing stock directly (for example from China) needs an IEC and brings customs duty and product rules. A project report prepared properly is reused for banks, schemes and investors. NEVER promise a loan, sanction, subsidy, interest rate or investor, never state a rate or amount unless official, and never state a price or fee.",
    qs: ["What is the money for: stock, fit-out, expansion, a new branch, clearing credit, or something else?", "How long has the business been running, and is it a proprietorship, partnership, LLP or company?", "Is it Udyam-registered (the free MSME registration for small businesses), and do you already have any business loans?", "Have you been offered an investor, a loan or a scheme already?"],
    next: ["Check my case", "Loan or investor?", "Working capital options?"],
    kws: { FUNDFIT: ["Want the checklist to decide between a loan and an investor for your business?", "Here you go! Loan or investor?\n\n💰 Loan: repay with interest, then it's over\n🤝 Investor: gives money for a share of every future profit\n📈 Steady profitable business → a loan often costs less\n🚀 Business that can grow many times → investors may fit\n🏦 CGTMSE: collateral-free loans for eligible micro and small businesses\n🧾 Partnership firm? It has no shares to give\n\nWhat do you need the money for?"],
           WORKINGCAP: ["Want to know the hidden cost of buying stock on credit, and the cheaper options?", "Here you go! Stock on credit:\n\n1. Credit prices and lost cash discounts are a real cost\n2. Work out that cost per year in %\n3. Compare it with a working-capital loan or overdraft\n4. Udyam registration helps with bank and scheme routes\n5. A good project report makes the bank's job easier\n\nHow much stock do you buy on credit each month?"] } },
  idea: { label: "IDEA VALIDATION", noun: "startup idea validation", shift: 18,
    about: "helps people with a new business idea (often professionals switching careers) test real demand cheaply before spending on an app, a website or a company: one niche, real orders handled by hand, and the numbers that decide whether to build, change direction or stop; then the right registration, valuation and tech when it's time",
    facts: "Validate before you build: pick ONE specific product or customer niche; test demand with real customers on Instagram and other social media; handle the first orders by hand (connect buyer and seller yourself) instead of building an app or website first; track what it costs to win each customer against what each order earns (commission or margin) and how many customers come back; find out whether getting customers or getting reliable suppliers is the harder side; decide from real orders whether to continue, change direction or stop. Occasion-based products (gifts, custom work) need repeat buyers checked early. Structure in stages: a sole proprietorship (with free Udyam registration on the official government portal using Aadhaar and PAN) is enough to test, but it is not a separate legal entity, so personal and business liability are linked; once the model works and outside investors come in, a private limited company gives limited liability and can issue shares. Early valuation for a startup without revenue rests on projections, market and business model; a CA's valuation can support early investor talks, while formal share issues may need a registered valuer or a SEBI-registered merchant banker depending on the case; a valuation is for one purpose and date and usually needs updating after a few months or as the business changes. NEVER promise demand, sales, funding or any result; never state a price or fee.",
    qs: ["What is the idea, and who exactly is the customer?", "Have you sold anything yet, even a few orders by hand?", "What are you planning to spend on first: an app or website, registration, or marketing?", "Is this a side project for now, or are you leaving a job for it?"],
    next: ["Check my case", "How do I test it?", "Register now or later?"],
    kws: { VALIDATE: ["Want our checklist to test a business idea before you spend on it?", "Here you go! Test your idea before you build:\n\n🎯 Pick ONE niche, not everything at once\n📱 Show it on Instagram and see who actually asks\n🤝 Handle the first orders by hand, no app needed yet\n📊 Track: cost to win a customer vs what each order earns\n🔁 Check if buyers come back\n\nReal orders tell you whether to build, change or stop. What's your idea?"],
           IDEA: ["Want to know what to do first with a new business idea (and what to wait on)?", "Here you go! New idea, the order that saves money:\n\n1. Test demand with real orders first\n2. A proprietorship + free Udyam is enough to start\n3. Build the app or website after demand is proven\n4. Private limited when investors come in\n5. Valuation when you're ready to raise\n\nWhat's your idea, and who is it for?"] } },
  dr: { label: "DATA ROOM", noun: "investor data room", shift: 6,
    about: "sets up investor data rooms for startups and businesses preparing to raise money, sell or bring in a partner, and prepares whatever is missing for it (company registration, financial projections, valuation, agreements, pending compliance)",
    facts: "Data rooms are used for investor fundraising (each round), bank and NBFC loans, selling the company or a stake, a strategic or joint-venture partner, large grants and incubator due diligence, and big tenders; each needs a different depth. A data room is a secure, organised online folder that investors, lenders or buyers review during due diligence. It usually holds: incorporation documents (certificate of incorporation, MOA and AOA, PAN), the cap table and share records, shareholder, co-founder and other key agreements, financial statements and bank statements, financial projections and the business model, tax and compliance records (GST returns, income tax, ROC filings), IP such as trademarks, key customer and vendor contracts, team details and ESOPs, and the pitch deck. Missing or messy documents slow due diligence or raise red flags. Our team sets up the data room and prepares what is missing (for example company registration if the business isn't registered, financial projections, valuation, agreements, or pending filings). NEVER promise funding, an investor, a valuation figure or a timeline, and never state a price or fee.",
    qs: ["What is the data room for: raising investment, a bank loan, selling the business, or bringing in a partner?", "Is the business registered (private limited, LLP or other), and since when?", "Which of these do you already have: financial statements, projections, a cap table (who owns which shares), signed agreements, up-to-date GST and ROC (Registrar of Companies) filings?", "Is an investor or buyer already asking for documents, and by when?"],
    next: ["Check my case", "What goes in it?", "Not registered yet?"],
    kws: { DATAROOM: ["Want our checklist of what investors expect in a data room?", "Here you go! What an investor data room usually holds:\n\n🏛 Registration: incorporation certificate, MOA, AOA, PAN\n📊 Cap table and share records\n🤝 Shareholder, co-founder and key agreements\n💰 Financial statements and projections\n🧾 GST, income tax and ROC filings up to date\n™ IP: trademarks and key contracts\n\nMissing pieces slow due diligence. Is your business registered yet?"],
           DILIGENCE: ["Want to know the red flags investors find during due diligence?", "Here you go! Common due diligence red flags:\n\n1. Pending ROC or GST filings\n2. No signed co-founder or shareholder agreement\n3. Cap table that doesn't match share records\n4. No financial projections, or numbers that don't add up\n5. Brand not protected (no trademark)\n\nWhat are you preparing for: investment, a loan or a sale?"] } },
  pg: { label: "PAYMENT GATEWAY", noun: "payment gateway setup", shift: 39,
    about: "helps businesses get the documents and registrations ready so a payment gateway can be activated",
    facts: "Every online payment gateway in India must run KYC on the business before it can accept live payments (RBI rules). The documents depend on the business type: a proprietor gives their identity and address proof, a business proof and bank details; a private limited company gives its PAN, incorporation record (CIN), MOA and AOA (asked since January 2026 by major gateways), a board resolution or authorisation, owner (UBO) details for holders above 10% and the signatory's KYC. The settlement bank account should be in the business's name, and the name must match across PAN, bank and registration, or activation gets delayed or rejected. Website policy pages are no longer required at onboarding by some major gateways, but website or app details are commonly asked. Never name a gateway's fees, never promise activation.",
    qs: ["What do you sell, and where do customers pay you now (website, app, Instagram, WhatsApp)?", "Is the business a proprietorship, partnership, LLP or private limited company, or not registered yet?", "Is your bank account in the business's name?", "How soon do you want to start taking online payments?"],
    next: ["Check my case", "Documents needed?", "Proprietor or company?"],
    kws: { GATEWAY: ["Want our checklist to get a payment gateway activated without rejections?", "Here you go! Payment gateway checklist:\n\n🪪 KYC is compulsory for every business\n📄 Documents depend on business type: proprietor ID + business proof, or company PAN, CIN, MOA and AOA\n🏦 Bank account in the business's name\n🔤 Same business name on PAN, bank and registration (mismatches get rejected)\n🌐 Keep your website or app details ready\n\nWhat do you sell, and where do customers pay you now?"],
           PAYMENT: ["Want to know what your business needs before it can take online payments?", "Here you go! Before taking online payments:\n\n1. Decide the business type (proprietor, LLP or company)\n2. Get the registration and PAN in the business name\n3. Open a bank account in that name\n4. Keep KYC documents and website or app details ready\n\nIs your business registered yet?"] } },
  web: { label: "TECH / WEBSITE", noun: "website or app development", shift: 45,
    about: "builds websites, apps, software and MVPs for startups and businesses as a business-minded partner (we understand the business, not just the code), with an option to pay in monthly parts instead of one big amount up front",
    facts: "Our team builds websites, mobile apps, software, MVPs and automations for startups and growing businesses. The difference from a plain developer: we start from the business (customers, revenue, compliance, payments, investor needs) and build what moves it, not just what was asked. Instead of paying the whole amount up front, a business can pay in monthly parts until the total is paid; the amount depends on the project and is worked out after understanding it. NEVER state a price, an instalment amount, a timeline or a delivery date, and never promise rankings, users, sales, funding or any result. Good practice: start with the smallest version that solves the main problem (an MVP), mobile-friendly, a domain in the business's name, clear contact details, fast loading; payment gateways commonly ask for website or app details during KYC; terms, privacy and refund pages help customers trust you.",
    qs: ["What does your business do, and who are your customers?", "What do you want built: a website, a mobile app, software for your team, or an MVP (a first simple version) for a new idea?", "What should it achieve for the business: enquiries, online sales, bookings, running operations, or showing investors?", "Do you have anything built already, or is this from scratch, and when would you like to start?"],
    next: ["Check my case", "Monthly payment?", "App or website?"],
    kws: { WEBSITE: ["Want our checklist for a startup website that brings enquiries?", "Here you go! A good startup website has:\n\n📱 Works well on mobile\n🌐 A domain in your business's name\n📞 Clear contact details and a WhatsApp button\n🛍 What you sell, with real photos\n⚡ Loads fast\n📄 Terms, privacy and refund pages if you take payments\n\nWhat does your business do?"],
           WEBPLAN: ["Want to know how our monthly plan for websites and apps works?", "Here you go! Build now, pay in monthly parts:\n\n💳 No big payment up front: pay in monthly parts until it's paid off\n🧩 The parts depend on what you actually need, worked out after understanding your business\n🧠 We look at your business first, then build what helps it\n\nWhat do you want built: a website, an app or software?"],
           APP: ["Want our checklist before you build an app or software?", "Here you go! Before building an app or software:\n\n🎯 Write the one problem it must solve first\n🧪 Start with the smallest version (MVP), then grow it\n👥 Know who uses it and how they'll pay\n💳 Plan payments, KYC and data rules early\n🧠 Build with someone who understands the business, not just the code\n\nWhat does your business do?"] } },
  tm: { label: "TRADEMARK", noun: "trademark registration", shift: 3,
    about: "registers trademarks (brand names and logos) in India",
    facts: "A trademark application is filed with the Trade Marks Registry; once filed you may use the TM symbol, and the R symbol only after registration. There are 45 classes of goods and services and you file in the classes you trade in. After examination an objection may come, which must be answered within 30 days; after publication in the journal anyone can oppose within 4 months. A registered trademark lasts 10 years and can be renewed. Getting a company name approved does NOT protect the brand; only a trademark does. Never promise registration.",
    qs: ["What is the brand name or logo, and what does your business sell or do?", "Is the business a proprietorship, partnership, LLP or company? Is it already using the brand?", "Have you checked if anyone else uses a similar name?", "How soon do you want to file?"],
    next: ["Check my case", "Can I use TM now?", "Name vs trademark?"],
    kws: { TRADEMARK: ["Want our quick guide to protecting your brand name with a trademark?", "Here you go! Trademark in short:\n\n™ You can use TM once you file; ® only after registration\n📂 45 classes: you file in the classes you sell in\n⏱ Objection replies within 30 days; anyone can oppose within 4 months of publication\n🔁 Valid 10 years, renewable\n⚠️ A company name approval does NOT protect your brand\n\nWhat is your brand name, and what do you sell?"],
           BRAND: ["Want the checklist to make sure nobody can copy your brand name?", "Here you go! Protecting your brand:\n\n1. Search for similar marks before you print anything\n2. File a trademark in the right class (45 classes)\n3. Use ™ after filing, ® only after registration\n4. Renew every 10 years\n\nYour company or domain name alone does not stop someone else using the brand. What is your brand name?"] } },
  roc: { label: "ROC COMPLIANCE", noun: "ROC annual compliance", shift: 9,
    about: "handles ROC annual compliance for private limited companies and LLPs",
    facts: "A private limited company holds its AGM by 30 September, files AOC-4 (financial statements) within 30 days of the AGM and MGT-7/7A (annual return) within 60 days of the AGM; every director files DIR-3 KYC by 30 September. Late filing costs Rs 100 per day per form, with no upper limit. INC-20A is due within 180 days of incorporation and the first auditor within 30 days. Not filing for 3 years can disqualify directors for 5 years and the company can be struck off. An LLP files Form 11 by 30 May and Form 8 by 30 October. These are due even if the company had no business.",
    qs: ["Is it a private limited company or an LLP (limited liability partnership), and when was it registered?", "Which filings are done so far, and are any pending or late?", "Did the company have any business or bank transactions this year?", "How soon do you want everything up to date?"],
    next: ["Check my case", "No business, still file?", "What's the late fee?"],
    kws: { ROC: ["Want the yearly ROC filing calendar for your company?", "Here you go! Yearly ROC filings for a private limited company:\n\n📅 AGM by 30 September\n📄 AOC-4 within 30 days of the AGM\n📄 MGT-7/7A within 60 days of the AGM\n🪪 DIR-3 KYC for every director by 30 September\n⚠️ Late: Rs 100 per day per form, no upper limit\n🚫 3 years unfiled: directors can be disqualified for 5 years\n\nDue even if there was no business. Is your company a Pvt Ltd or an LLP?"],
           FILING: ["Want the list of filings a company must do even with zero business?", "Here you go! Even with zero business, a company files:\n\n📄 AOC-4 and MGT-7/7A every year\n🪪 DIR-3 KYC for every director\n🧾 Income tax return\n⚠️ Each ROC form late = Rs 100 a day, no cap\n\nAn LLP files Form 11 (by 30 May) and Form 8 (by 30 October). When was your company registered?"] } },
  fssai: { label: "FSSAI", noun: "FSSAI food registration / licence", shift: 15,
    about: "gets FSSAI registration and licences for food businesses",
    facts: "Every food business needs FSSAI: since 1 April 2026, registration for turnover up to Rs 1.5 crore a year (including home bakers and small sellers), a state licence above Rs 1.5 crore up to Rs 50 crore, and a central licence above Rs 50 crore or for importers; some kinds of business need a licence whatever the turnover. The old Rs 12 lakh and Rs 20 crore limits no longer apply. The 14-digit FSSAI number must be printed on packaged food labels. Selling food without registration or licence can be punished with a penalty of up to Rs 5 lakh and imprisonment of up to 6 months. Registrations and licences issued on or after 1 April 2026 have perpetual validity (no renewal application; valid until suspended, cancelled or surrendered). For a licence issued before April 2026, never say renewal can be skipped: tell them to check its expiry on FoSCoS. In all cases the annual fee is still payable (it can be paid for several years in advance) and food safety rules continue. The annual return (Form D-1, on FoSCoS by 31 May) is filed only by licensed manufacturers (including repackers and relabellers), importers and manufacturer-exporters; retailers, distributors, transporters, storage and petty registration holders don't file it at present (FSSAI advisory 16 Apr 2024). Never promise approval.",
    qs: ["What food do you make or sell, and from where (home, shop, kitchen, online)?", "Roughly what is your yearly turnover?", "Do you sell packaged food, or sell through Swiggy, Zomato, Amazon or other states?", "How soon do you need the FSSAI number?"],
    next: ["Check my case", "Home bakers too?", "Registration or licence?"],
    kws: { FSSAI: ["Want our quick guide on which FSSAI registration your food business needs?", "Here you go! Which FSSAI do you need?\n\n🥘 Registration: turnover up to Rs 1.5 crore a year (home bakers too)\n🏪 State licence: Rs 1.5 crore to Rs 50 crore\n🏭 Central licence: above Rs 50 crore, and importers\n📅 New limits since 1 April 2026; new licences need no renewal (annual fee continues). Older licence? Check its expiry on FoSCoS\n🏷 Print the 14-digit FSSAI number on packaged food\n⚠️ Selling without it: penalty up to Rs 5 lakh\n\nWhat food do you make or sell?"],
           FOOD: ["Want the checklist for selling food legally from home or a shop?", "Here you go! Selling food legally:\n\n1. FSSAI registration (turnover up to Rs 1.5 crore) or licence\n2. FSSAI number on every packet\n3. Issued from April 2026: no renewal, but keep paying the annual fee (you can pay several years ahead). Older licence: check its expiry on FoSCoS\n4. Food delivery apps ask for the FSSAI number before listing you\n\nWhat food do you sell, and from home or a shop?"] } },
  iec: { label: "IEC (IMPORT-EXPORT)", noun: "IEC import-export registration", shift: 21,
    about: "gets the Import Export Code (IEC) from DGFT for businesses that import or export",
    facts: "IMPORT CLEARANCE (added 1 Dec from an anonymised call: a clothing brand got an IEC, imported fabric from China, and at arrival faced extra steps nobody had told her about, with delays and extra cost). The IEC is only the start. BEFORE ordering: find the correct HS code of the goods; work out the total landed cost: Basic Customs Duty (BCD) + Social Welfare Surcharge (10% of BCD) + IGST on (value + BCD + surcharge), plus any anti-dumping or safeguard duty notified for that product from that country (some Chinese textiles and yarns have them), plus freight, insurance, customs broker, port and transport charges; check whether a BIS Quality Control Order covers the product (some textile items such as certain polyester yarns are covered; the list changes often, so check at the time of ordering); be GST-registered to claim credit for the IGST paid at customs. Clearance: a Bill of Entry is filed on ICEGATE, usually through a licensed customs broker, by the end of the day before the ship or aircraft arrives (it may be filed up to 30 days in advance); late filing attracts per-day charges, and goods waiting at the port pile up storage and container charges. Keep the commercial invoice, packing list and bill of lading / airway bill matching each other. Goods packed for retail sale need Legal Metrology labels (importer's name and address, MRP and other details). Never state duty rates as fixed for a product (they depend on the HS code and current notifications); never promise clearance times or our fee. The IEC is a 10-digit code issued by DGFT, linked to the business PAN; it is needed to import or export goods, and customs and banks ask for it. One IEC covers the whole business (one PAN). It does not expire, but it must be updated online every year between April and June, otherwise it is deactivated. Exporters of services need it to claim export benefits. Import or export for personal use does not need it. Never promise approval or export incentives. For services: an IEC is needed only to take Foreign Trade Policy benefits (or for specified services), and under FTP 2023 it must be held on the date the service is rendered, so get it before billing foreign clients. The old SEIS incentive (up to 7% of net foreign earnings) was discontinued under FTP 2023; never promise a cash incentive or any benefit amount.",
    qs: ["What do you want to import or export, and to or from which country?", "Is the business a proprietorship, partnership, LLP (limited liability partnership) or company? Does it have GST?", "Is this your first shipment, or are you already trading?", "How soon is the first shipment?"],
    next: ["Check my case", "Do I need IEC?", "Yearly update?"],
    kws: { IEC: ["Want our quick guide to the Import Export Code (IEC)?", "Here you go! IEC in short:\n\n🌍 10-digit code from DGFT, linked to your business PAN\n📦 Needed to import or export goods; customs and banks ask for it\n🔁 Never expires, but must be updated every year between April and June or it is deactivated\n🙋 Not needed for personal-use imports\n\nWhat do you want to import or export?"],
           EXPORT: ["Want the checklist before your first export order?", "Here you go! Before your first export:\n\n1. IEC (Import Export Code) from DGFT\n2. GST registration for the business\n3. A current account that can receive foreign payments\n4. Update the IEC every April-June\n\nWhat do you want to export, and to which country?"] } },
  nda: { label: "NDA", noun: "NDA (non-disclosure agreement)", shift: 27,
    about: "drafts NDAs (non-disclosure agreements) for businesses and founders",
    facts: "An NDA is a contract that is enforceable in India if it is properly drafted and stamped as per the state's stamp law. It can be one-way or mutual. A good NDA defines what is confidential, what is excluded (already public, independently developed), how long the duty lasts, and the remedies, such as an injunction. An NDA cannot protect information that is already public. Many investors do not sign NDAs at the pitch stage, so share only what you are comfortable with. Never promise an outcome in a dispute.",
    qs: ["Who will you share information with: an employee, freelancer, vendor, partner or investor?", "What do you need to protect: an idea, code, designs, client lists, recipes, something else?", "One-way NDA (confidentiality agreement) or mutual (both sides share)?", "How soon do you need it?"],
    next: ["Check my case", "One-way or mutual?", "Will investors sign?"],
    kws: { NDA: ["Want our guide to what a strong NDA must have?", "Here you go! A strong NDA has:\n\n🔒 A clear definition of what is confidential\n🚫 Exclusions (already public, independently developed)\n⏱ How long the duty lasts\n⚖️ Remedies, such as an injunction\n🧾 Proper stamping as per the state's stamp law\n\nAn NDA cannot protect what is already public. Who will you share information with?"],
           SECRET: ["Want the checklist before sharing your idea with anyone?", "Here you go! Before you share your idea:\n\n1. Decide what must stay secret (code, recipe, client list, design)\n2. Get an NDA signed, one-way or mutual\n3. Share only what that person needs\n4. Note: many investors won't sign NDAs at pitch stage, so pitch the what, not the how\n\nWho are you about to share it with?"] } },
  cfa: { label: "CO-FOUNDER AGREEMENT", noun: "co-founder agreement", shift: 33,
    about: "drafts co-founder agreements (equity split, vesting, roles, IP and exits)",
    facts: "A co-founder agreement records the equity split, vesting (a common practice is 4 years with a 1-year cliff), roles and decision-making, assignment of all IP to the company, what happens when a founder leaves (buy-back of unvested shares), and dispute resolution. In India a non-compete that applies after someone leaves is generally not enforceable, but confidentiality and non-solicitation can be. For share rights to bind the company they should also be reflected in the shareholders' agreement and the articles. Never decide the split for them.",
    qs: ["How many co-founders are there, and have you agreed a split yet?", "Is the company registered yet (private limited, LLP or not yet)?", "Who built what so far (idea, code, money, clients)?", "How soon do you want the agreement signed?"],
    next: ["Check my case", "What is vesting?", "If one leaves?"],
    kws: { COFOUNDER: ["Want our checklist of what every co-founder agreement must cover?", "Here you go! A co-founder agreement covers:\n\n📊 Equity split\n⏳ Vesting (commonly 4 years with a 1-year cliff)\n🧭 Roles and who decides what\n💡 All IP owned by the company\n🚪 What happens if a founder leaves (unvested shares come back)\n⚖️ How disputes are settled\n\nHow many co-founders are you?"],
           VESTING: ["Want to know how vesting protects co-founders?", "Here you go! Vesting in short:\n\n⏳ Shares are earned over time (commonly 4 years)\n🧱 A 1-year cliff: leave before 1 year and you keep none\n🚪 Leave later and unvested shares come back to the company\n\nWithout vesting, a co-founder who leaves in month 6 can keep their full share. Have you agreed your split yet?"] } },
  fp: { label: "FINANCIAL PROJECTIONS", noun: "financial projections", shift: 39,
    about: "prepares investor-ready financial projections: a 3-year revenue and expense forecast with P&L, cash flow and the assumptions behind it",
    facts: "Investors, banks and grant panels ask for financial projections. A good set covers 3 years month by month for year 1, with revenue drivers (customers, price, growth), costs and hiring, a P&L, cash flow and break-even, plus the assumptions written down so they can be questioned. Projections must be realistic and tied to traction; inflated numbers lose credibility with investors. Banks may ask for a project report for loans. Never state our fee for this service; the team quotes on the call.",
    qs: ["What does your business do, and is it already earning revenue?", "What are the projections for: an investor, a bank loan, a grant, or your own planning?", "Do you have past numbers (sales, costs) we can build on?", "By when do you need them?"],
    next: ["Check my case", "What do investors check?", "For a bank loan?"],
    kws: { PROJECTION: ["Want the checklist of what investors look for in financial projections?", "Here you go! Investor-ready projections have:\n\n📈 3 years: month by month for year 1\n👥 Revenue drivers: customers, price, growth\n💸 Costs and hiring plan\n📊 P&L, cash flow and break-even point\n📝 Assumptions written down\n\nInflated numbers lose investors' trust; tie them to your traction. Is your business earning revenue yet?"],
           FORECAST: ["Want to know how to build a 3-year revenue and expense forecast?", "Here you go! A 3-year forecast in 4 steps:\n\n1. Start from real numbers (sales, costs) if you have them\n2. Set drivers: customers per month, price, growth\n3. Add costs, salaries and one-time spends\n4. Check cash flow: when does money run out, when do you break even?\n\nWho is it for: an investor, a bank or a grant?"] } },
  hacks: { label: "FOUNDER TIPS", noun: "practical business and startup tips", shift: 45,
    about: "shares free, evidence-backed tips for founders and small business owners (each from a named study or the law); when someone needs hands-on help, the team also helps with registration, compliance, agreements and fundraising",
    facts: "Only these tips, each with its source: reply to enquiries within the hour (Harvard Business Review 2011: nearly 7 times as likely to qualify the lead); talk to customers before building (CB Insights: 'no market need' was the most cited reason startups failed, 42%); watch cash weekly and keep a buffer (CB Insights: running out of cash, 29%; JPMorgan Chase Institute 2016: the median small business holds about 27 days of cash); keep existing customers (Bain & Company: +5% retention raises profits 25% to 95%); MSMED Act section 15: buyers must pay Udyam-registered micro and small suppliers within the agreed period, at most 45 days, or 15 days if nothing is agreed in writing, with interest at three times the RBI bank rate if late; put payment terms in writing; keep a separate business bank account. Never invent other tips or success stories.",
    qs: ["What are you building or running right now?", "What's the hardest part this month: customers, money, team or paperwork?", "Is the business registered yet (and Udyam), or still an idea?", "Can I get your phone number so our team can call with ideas for your exact case?"],
    next: ["Check my case", "More money tips", "First customers?"],
    kws: { TIPS: ["Want 5 founder tips that are backed by real studies?", "Here you go! 5 founder tips with proof:\n\n⚡ Reply to enquiries within the hour: a Harvard Business Review study found firms that did were ~7x as likely to qualify the lead\n🗣 Talk to customers before you build: 'no market need' was the top reason in CB Insights' study of failed startups (42%)\n📊 Check cash every week: the median small business holds only ~27 days of cash (JPMorgan Chase Institute)\n🔁 Keep your customers: +5% retention raised profits 25-95% (Bain & Company)\n🏦 Keep a separate business bank account from day one\n\nWhat are you building right now?"],
           HACK: ["Want to know the law that makes buyers pay small businesses on time?", "Here you go! Get paid on time (MSMED Act, 2006):\n\n🏷 Your business must be Udyam-registered as micro or small\n✍️ Put payment terms in writing: max 45 days from acceptance\n⏱ Nothing in writing? The buyer must pay within 15 days\n💸 Late? Compound interest at 3x the RBI bank rate (section 16)\n🖥 Claims go to the Ministry of MSME's online portal\n\nAre you Udyam-registered yet?"] } },
  val: { label: "COMPANY VALUATION", noun: "company valuation", shift: 45,
    about: "prepares company and share valuation reports for any purpose: raising investment, ESOPs, share transfers, a partner's exit, buy-backs, mergers, NRI or foreign investment, loans or disputes",
    facts: "A valuation is needed when raising investment, issuing ESOPs, transferring shares, a founder or partner exits, a buy-back or merger, and for NRI or foreign investment. When a company issues shares by preferential allotment, the price must be backed by a valuation report from a registered valuer. For NRI or foreign investment on repatriation basis, shares cannot be issued below fair value worked out by an accepted method and certified by a CA, a SEBI-registered merchant banker or a cost accountant. Common methods are discounted cash flow (future cash flows), comparable companies or deals, and net asset value; early startups often rely on comparables and projections. A valuation is given for a specific purpose and date. Never state a value or our fee.",
    qs: ["What is the valuation for: raising money, ESOPs (employee stock options), a share transfer, a partner's exit, investment from abroad, a loan or something else?", "Is the company a private limited company or an LLP, and roughly how old is it?", "Is it earning revenue yet? Do you have past financials or projections?", "By when do you need the report?"],
    next: ["Check my case", "Which method fits me?", "Who must sign it?"],
    kws: { VALUATION: ["Want our guide on when a company needs a valuation and which method fits?", "Here you go! When a company needs a valuation:\n\n💰 Raising investment, ESOPs, share transfers, a partner's exit, buy-backs, mergers\n🌍 NRI or foreign investment: shares can't be issued below fair value\n📜 Preferential allotment: a registered valuer's report is needed\n📐 Methods: discounted cash flow, comparable companies or deals, net asset value\n📅 A valuation is for a specific purpose and date\n\nWhat do you need the valuation for?"],
           WORTH: ["Want to know how investors decide what your company is worth?", "Here you go! How a company's worth is worked out:\n\n1. Future cash flows (discounted cash flow)\n2. What similar companies or deals were valued at\n3. The net value of assets\n\nEarly startups lean on comparables and projections, so good financial projections matter. What do you need the valuation for?"] } },
};

const TOPICS = {
  co: { label: "COMPANY REG", noun: "company registration", storyShift: 0, stages: RAMP("2026-11-01", "2026-11-14", "2026-11-21", "2026-11-28", "2026-12-05") },
  gst: { label: "GST", noun: "GST registration", storyShift: 12, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") },
  inv: { label: "INVESTOR AGREEMENT", noun: "investor agreement", storyShift: 24, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") },
  sui: { label: "STARTUP INDIA", noun: "Startup India (DPIIT) recognition", storyShift: 36, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") },
  ud: { label: "UDYAM (MSME)", noun: "Udyam (MSME) registration", storyShift: 54, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") },
  sk: { label: "KERALA STARTUP MISSION", noun: "Kerala Startup Mission registration", storyShift: 48, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") },
};
for (const [t, c] of Object.entries(NEWT)) TOPICS[t] = { label: c.label, noun: c.noun, storyShift: c.shift, stages: RAMP("2026-11-20", "2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18") };
const STAGES = TOPICS.co.stages;
const topicOf = x => (x && TOPICS[x.topic]) ? x.topic : "co";
// Instagram allows 100 API posts per rolling 24 h (stories count; checked 14 Nov: quota_total 100). Keep a margin for retries.
// When the topics together ask for more, posters go first, then carousels (down to 1 per topic, new topics first),
// then reels of the new topics; company registration's reels are never cut.
const DAILY_CAP = 96;
const STORY_TIMES = [[8, 10], [13, 5], [18, 10], [20, 15], [22, 10]];   // story logic picks teaser / tip / quiz / contact by hour
async function stageNow(env, day, topic = "co") {
  const ST = TOPICS[topic].stages, sfx = topic === "co" ? "" : "_" + topic;
  const f = await env.STATE.get("stage_force" + sfx); if (f !== null && ST[+f]) return { i: +f, ...ST[+f] };
  if (day < ST[0].from) return null;                                             // topic not started yet
  let i = 0; ST.forEach((st, k) => { if (day >= st.from) i = k; });
  for (const hk of ["stage_hold", "stage_hold" + sfx]) { const hold = await env.STATE.get(hk); if (hold !== null && +hold < i) i = +hold; }   // hold = highest stage allowed
  return { i, ...ST[i] };
}
// REEL-MAX MODE (owner, 19 Nov: "as many reels as the daily limit allows, stop carousels/stories if needed").
// While low_reach_mode is on (under 100 followers) and from 20 Nov: no carousels, stories or posters (they reach ~0 people
// without followers); every slot is a reel. The total ramps up over 4 days so the account isn't flagged for a sudden jump;
// the monitor can lower it with KV "reel_cap" if reach per reel drops. Reels are split by topic share and by built stock,
// so a topic with little stock never blocks the quota: its unused share goes to topics that have reels ready.
const REEL_RAMP = [["2026-11-20", 40], ["2026-11-21", 60], ["2026-11-22", 80]];   // owner, 19 Nov night: capped at 80 so tips + news fit under 100/24 h
// TIPS + NEWS (owner, 19 Nov night). On top of the reel split: one "tip" reel per topic per day (quick check, calendar,
// checklist, comparison, what-if), and NEWS_SLOTS slots for verified news / opportunity / correction reels (theme
// "news" | "opportunity" | "correction"). These themes are reserved: normal reel slots never use them. Empty slots post nothing.
const NEWS_SLOTS = 4;
const RETIRED = ["thx01", "thx02"];
const MIN_BUILT = { thx07: 1796824281 };   // 9 Dec: rewritten after it was built (now opens with an apology): wait for the new build   // merged into thx03 (owner: one thank-you reel per person); never post them even if a build made them
const SPECIAL = ["tip", "news", "opportunity", "correction", "thanks"];
const todayIST = () => IST().toISOString().slice(0, 10);
const live_ = i => !i.expires || i.expires >= todayIST();   // a news item is never posted after its "as of" deadline
// owner, 19 Nov: company-registration reels were starting to feel repetitive, so co drops to 25% and Udyam joins at 15%
// owner, 19 Nov evening: 13 topics, same goal each; company registration keeps a little more as the original topic
// 26 Nov review (GROWTH_PLAN rule 4): inv and fp cut to 5% (0 leads, 0 keyword comments, lowest reach per reel);
// their 3.6 points go to val (the only real lead with a phone, qv032) and iec (best keyword comments per 1,000 reach + high reach).
const REEL_SHARE = { co: 0.0488, gst: 0.0276, inv: 0.0198, sui: 0.0212, sk: 0.0236, ud: 0.0198, tm: 0.0212, roc: 0.0221, fssai: 0.0348, iec: 0.0221, nda: 0.0198, cfa: 0.0212, fp: 0.0134, val: 0.0228, pg: 0.0198, web: 0.0198, acc: 0.0252, kl: 0.0102, nri: 0.0198, pay: 0.0159, dr: 0.0182, idea: 0.0206, dpr: 0.0244, deck: 0.0244, cap: 0.0244, esop: 0.0244, contract: 0.0244, inc: 0.0266, clause: 0.0266, sweat: 0.0266, staff: 0.0266, raise: 0.0228, fundfit: 0.0228, gtm: 0.0243, lean: 0.0243, price: 0.0258, b2b: 0.0258, hire: 0.0263, intern: 0.0263, team: 0.0263, jobsafe: 0.0192, hacks: 0.04 };   // 29 Nov weekly review: tm -0.3 pt, sui -0.2 pt; val +0.3 pt, sk +0.2 pt. 27 Nov weekly review: gst, tm -0.3 pt; val, cfa +0.3 pt. 20 topics (27 Nov: acc, kl, nri, pay added); topics without stock pass their slots on
// 26 Nov review: tip reels (list format) reached ~98 people each vs ~330 for story reels, 0 breakouts in 84, 3.5 s watch.
// Tips now post every TIP_EVERY days per topic (topics alternate, so ~7 a day); the freed slots go to normal reels.
// 29 Nov review: API limit is 50 posts / 24 h, so tips (list, ~108 reach, 3.7 s, 0 breakouts in 87) took ~25% of the slots; every 3rd day per topic now.
const TIP_EVERY = 3;
async function reelMaxPlan(env, day) {
  const ck = `plan2:${day}`; const cached = await kv(env, ck, null); if (cached) return cached;   // frozen once a day so slot times never move
  let total = 0; for (const [d, n] of REEL_RAMP) if (day >= d) total = n;
  // 29 Nov night: size the day from Instagram's REAL limit (content_publishing_limit quota_total: 50 since 28 Nov, was 100).
  // reel_cap 21 was set only because of the 50 limit, so it is ignored automatically on days Instagram allows 100 again.
  let qt = 100; try { const r0 = await graph(env, `${env.IG_USER_ID}/content_publishing_limit`, { fields: "config" }, "GET"); qt = +(r0.data?.[0]?.config?.quota_total || 100); } catch (e) {}
  await env.STATE.put("quota_total", String(qt));
  const rc = await env.STATE.get("reel_cap"); if (rc !== null && !(qt >= 100 && +rc === 21)) total = Math.min(total, +rc);
  const tipEvery = qt < 100 ? 6 : TIP_EVERY;   // with only 50 posts a day, tips (lowest reach, 0 breakouts) give their slots to story reels
  const m = await manifest(env); const posted = await kv(env, "posted", {});
  const avail = {}; for (const t of Object.keys(TOPICS)) avail[t] = 0;
  for (const i of m.items || []) if (!i.posted && !posted[i.id] && !SPECIAL.includes(i.theme)) avail[topicOf(i)]++;
  const live = Object.keys(TOPICS).filter(t => day >= TOPICS[t].stages[0].from);
  const dn = Math.floor(Date.parse(day + "T00:00:00Z") / 86400e3);
  const plan = {}; live.forEach((t, k) => { plan[t] = { reel: 0, carousel: 0, story: 0, poster: 0, tip: (dn + k) % tipEvery === 0 ? 1 : 0 }; });
  total += live.filter(t => !plan[t].tip).length;   // a topic's skipped tip slot becomes a normal reel (same daily post count)
  const tipsN = live.filter(t => plan[t].tip).length;   // 27 Nov night: with 21 topics this overshot Instagram's 100 posts / 24 h (a reel was skipped).
  const rsOn = (await env.STATE.get("reply_stories")) === "on" ? 1 : 0;   // the daily reply story (5 Dec) takes one reel slot
  total = Math.min(total, qt - 1 - NEWS_SLOTS - 1 - tipsN - rsOn);   // keep reels + tips + news + the daily shout-out post + 1 spare under Instagram's limit
  let left = total;   // pass 1: each topic its share, limited by stock; pass 2: hand leftovers to topics with stock, co first
  for (const t of live) { const n = Math.min(Math.floor(total * (REEL_SHARE[t] || 0)), avail[t]); plan[t].reel = n; left -= n; }
  const order = ["co", ...live.filter(x => x !== "co")]; let moved = true;   // leftovers one at a time, round-robin over topics that still have stock
  while (left > 0 && moved) { moved = false; for (const t of order) if (plan[t] && left > 0 && plan[t].reel < avail[t]) { plan[t].reel++; left--; moved = true; } }
  const P = { cap: total, quota_total: qt, mode: "reel-max", stages: {}, plan, news: NEWS_SLOTS, total: total - left, tips: live.filter(t => plan[t].tip).length, stock: avail };
  await kvPut(env, ck, P); return P;
}
async function planDay(env, day) {
  if (day >= REEL_RAMP[0][0] && (await env.STATE.get("low_reach_mode")) !== "0") return reelMaxPlan(env, day);
  const cap = +(await env.STATE.get("daily_cap") || DAILY_CAP); const stages = {}, plan = {};
  const low = (await env.STATE.get("low_reach_mode")) !== "0";
  for (const t of Object.keys(TOPICS)) { const st = await stageNow(env, day, t); if (st) { stages[t] = st; plan[t] = { reel: st.reel, carousel: low ? Math.min(st.carousel, LOW_REACH.carousel) : st.carousel, story: low ? Math.min(st.story, LOW_REACH.story) : st.story, poster: st.poster }; } }
  const total = () => Object.values(plan).reduce((a, p) => a + p.reel + p.carousel + p.story + p.poster, 0);
  const order = Object.keys(plan).sort((a, b) => (a === "co") - (b === "co"));   // new topics trimmed first
  for (const t of order) while (total() > cap && plan[t].poster > 0) plan[t].poster--;
  let cut = true; while (total() > cap && cut) { cut = false; for (const t of order) if (total() > cap && plan[t].carousel > 1) { plan[t].carousel--; cut = true; } }
  const news = order.filter(t => t !== "co");
  cut = true; while (total() > cap && cut) { cut = false; for (const t of news) if (total() > cap && plan[t].reel > 1) { plan[t].reel--; cut = true; } }
  return { cap, stages, plan, total: total() };
}
function slotsFor(P) {   // P = planDay result (or one stage, old style). Feed posts spread 06:30-23:15 IST, topics and types interleaved
  if (!P.plan) P = { plan: { co: P } };
  const out = [];
  for (const [t, p] of Object.entries(P.plan)) STORY_TIMES.slice(0, p.story).forEach(([h, m]) => { const x = h * 60 + m + TOPICS[t].storyShift; out.push([Math.floor(x / 60), x % 60, "story", t]); });
  const feed = [];   // each post gets a position in its own topic+type series; merging by position interleaves everything evenly
  for (const [t, p] of Object.entries(P.plan)) for (const k of ["reel", "carousel", "poster", "tip"]) for (let j = 0; j < (p[k] || 0); j++) feed.push({ pos: k === "tip" ? 0.3 + 0.4 * ((Object.keys(P.plan).indexOf(t) + 0.5) / Object.keys(P.plan).length) : (j + 0.5) / p[k], k, t });
  for (let j = 0; j < (P.news || 0); j++) feed.push({ pos: (j + 0.5) / P.news, k: "news", t: "co" });
  feed.sort((a, b) => a.pos - b.pos || (a.t < b.t ? -1 : 1));
  const multi = Object.keys(P.plan).length > 1;   // company registration alone keeps its 07:05-22:45 day
  const tot = feed.length, start = multi ? 6 * 60 + 30 : 7 * 60 + 5, end = multi ? 23 * 60 + 15 : 22 * 60 + 45, storyMin = out.map(([h, m]) => h * 60 + m); let last = -99;
  const gap = tot > 40 ? 8 : 11, clear = tot > 40 ? 4 : 12;
  feed.forEach((f, k) => {
    let m = Math.round(start + (end - start) * (k + 0.5) / tot);
    while (storyMin.some(x => Math.abs(x - m) < clear) || m - last < gap) m++;
    last = m; out.push([Math.floor(m / 60), m % 60, f.k, f.t]);
  });
  return out.sort((a, b) => a[0] * 60 + a[1] - b[0] * 60 - b[1]);
}
// ---- FOLLOWER SHOUT-OUTS (owner, 19 Nov) --------------------------------------------------------------------------
// Only people who said YES are named, by @username only, never with what they asked about. Asked once (after their chat
// is complete, or when they comment/DM WELCOME). "remove me" / "no tag" switches it off for good.
// Each person gets one weekly welcome; a monthly "top supporters" post names the 3-5 most engaged (by distinct days),
// never the same person two months running. Batches of 20 (Instagram's tag limit), one post a day. Starts once the
// account has SHOUT_MIN followers (KV "shout_min", default 30). Factory renders the images from /public/shoutqueue.
const SHOUT_Q = "Quick one 🙏 Can we thank you by your Instagram username in our weekly welcome post? We only say thank you, never what you asked about.";
const SHOUT_BTN = ["Yes, tag me 🙌", "No thanks"];
const SHOUT_MIN = 30;
const SHOUT_CTA = "Want your name here next time? Comment WELCOME on any post or DM us 🙏";
async function shoutNote(env, uname, igsid, patch) {   // registry keyed by lowercase username
  if (!uname) return; const reg = await kv(env, "shout", {}); const k = uname.toLowerCase();
  const r = reg[k] || { u: uname, eng: {} }; if (igsid) r.id = igsid;
  if (patch === "engage") { const mo = IST().toISOString().slice(0, 7), d = IST().toISOString().slice(8, 10); const a = r.eng[mo] || []; if (a.includes(d)) return; a.push(d); r.eng[mo] = a; for (const m0 of Object.keys(r.eng)) if (m0 < IST(new Date(Date.now() - 70 * 86400e3)).toISOString().slice(0, 7)) delete r.eng[m0]; }
  else Object.assign(r, patch);
  reg[k] = r; await kvPut(env, "shout", reg);
}
async function shoutPlan(env) {   // Sunday 09:41: queue this week's welcomes (and on the first Sunday of a month, top supporters)
  let followers = 0; try { followers = (await graph(env, env.IG_USER_ID, { fields: "followers_count" }, "GET")).followers_count || 0; } catch (e) {}
  const min = +(await env.STATE.get("shout_min") || SHOUT_MIN); if (followers < min) { await log(env, `shout-outs waiting: ${followers}/${min} followers`); return; }
  const reg = await kv(env, "shout", {}); const queue = await kv(env, "shout_queue", []); const wk = IST().toISOString().slice(0, 10);
  const yes = Object.values(reg).filter(r => r.yes);
  const still = async r => { if (!r.id) return true; const p = await igProfile(env, r.id); return p.follows !== false; };
  const fresh = []; for (const r of yes.filter(r => !r.welcomed).sort((a, b) => (a.yes_t || 0) - (b.yes_t || 0))) { if (fresh.length >= 100) break; if (await still(r)) fresh.push(r); }
  for (let i = 0; i < fresh.length; i += 20) queue.push({ id: `sw${wk.replace(/-/g, "")}_${i / 20 + 1}`, kind: "welcome", names: fresh.slice(i, i + 20).map(r => r.u) });
  fresh.forEach(r => { reg[r.u.toLowerCase()].welcomed = wk; });
  if (+wk.slice(8, 10) <= 7) {   // first Sunday of the month: last month's top supporters
    const lm = IST(new Date(Date.now() - 20 * 86400e3)).toISOString().slice(0, 7), pm = IST(new Date(Date.now() - 50 * 86400e3)).toISOString().slice(0, 7);
    const top = yes.filter(r => (r.eng?.[lm] || []).length >= 2 && !(r.top || []).includes(pm)).sort((a, b) => (b.eng[lm] || []).length - (a.eng[lm] || []).length).slice(0, 5);
    if (top.length) { queue.push({ id: `st${lm.replace("-", "")}`, kind: "top", month: lm, names: top.map(r => r.u) }); top.forEach(r => { const x = reg[r.u.toLowerCase()]; x.top = [...(x.top || []), lm]; }); }
  }
  await kvPut(env, "shout", reg); await kvPut(env, "shout_queue", queue); await log(env, `shout-outs queued: ${fresh.length} welcomes`);
}
async function shoutPost(env) {   // daily 12:47: post the oldest queued shout-out whose image the factory has made
  const queue = await kv(env, "shout_queue", []); if (!queue.length) return;
  const m = await manifest(env); const q = queue[0]; const img = (m.shoutouts || []).find(x => x.id === q.id); if (!img) return;
  const reg = await kv(env, "shout", {}); const names = q.names.filter(u => reg[u.toLowerCase()]?.yes);   // someone may have opted out since
  if (!names.length) { queue.shift(); await kvPut(env, "shout_queue", queue); return; }
  const cols = names.length > 10 ? 2 : 1;
  const tags = names.map((u, i) => ({ username: u, x: cols === 1 ? 0.5 : (i % 2 ? 0.72 : 0.28), y: Math.min(0.9, 0.36 + (cols === 1 ? i : Math.floor(i / 2)) * 0.055) }));
  const head = q.kind === "top" ? "Thank you to our top supporters this month 🏆" : "Welcome to the rejectionlist.kerala family 🙏 Thank you for following!";
  const cap = `${head}\n\n${names.map(u => "@" + u).join(" ")}\n\n${SHOUT_CTA}`;
  const c = await graph(env, `${env.IG_USER_ID}/media`, { image_url: `${env.LIB_BASE}/${img.image}`, caption: cap, user_tags: JSON.stringify(tags) });
  await waitReady(env, c.id); const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
  const posted = await kv(env, "posted", {}); posted[q.id] = { media: pub.id, t: Date.now(), topic: "co", kind: "shoutout", segment: q.kind }; await kvPut(env, "posted", posted);
  queue.shift(); await kvPut(env, "shout_queue", queue); await log(env, `shout-out ${q.id} posted (${names.length} names)`);
}

async function quotaLeft(env) {   // posts left in Instagram's rolling 24 h window (null if Instagram won't say)
  try { const r = await graph(env, `${env.IG_USER_ID}/content_publishing_limit`, { fields: "config,quota_usage" }, "GET"); const d = r.data?.[0]; return (d?.config?.quota_total ?? 100) - (d?.quota_usage ?? 0); }
  catch (e) { return null; }
}
const TRIAL_DAY = 3;      // trial reels per day at most (API cap, 6 Dec)
const TRIAL_SHARE = 0.4; // share of reels posted as trial reels (non-followers first) while the feature is available

const IST = (d = new Date()) => new Date(d.getTime() + 5.5 * 3600e3);
const json = (o, s = 200) => new Response(JSON.stringify(o, null, 1), { status: s, headers: { "content-type": "application/json" } });

async function kv(env, k, d) { const v = await env.STATE.get(k); return v ? JSON.parse(v) : d; }
async function kvPut(env, k, v) { await env.STATE.put(k, JSON.stringify(v)); }
// Claim a key once: write our own token, wait, read back. If two copies of the same webhook run at the same moment,
// only the copy whose token survives goes on. Fixes the double comment replies / double DMs (22 Nov log).
async function claimOnce(env, key, ttl = 86400) {
  if (await env.STATE.get(key)) return false;
  const tok = crypto.randomUUID(); await env.STATE.put(key, tok, { expirationTtl: ttl });
  await new Promise(r => setTimeout(r, 1200 + Math.floor(Math.random() * 800)));
  return (await env.STATE.get(key)) === tok;
}
// Keyword text clean-up before matching: fancy fonts (𝐒𝐓𝐀𝐑𝐓), zero-width marks, and letters split by dots,
// spaces or dashes ("G.S.T", "s t a r t", "N-D-A") become plain words; punctuation around a word never blocks a match.
function normKw(text) {
  let t = String(text || "").normalize("NFKC").replace(/[\u200b\u200e\u200f\u2060\ufeff]/g, "");
  t = t.replace(/@[\w.]+/g, " ");   // @mentions are names, not keywords ("@rejectionlist.kerala" matched the own keyword KERALA, 25 Nov)
  t = t.replace(/(?<![A-Za-z])(?:[A-Za-z][.\-_*•·\/ ]+){2,}[A-Za-z](?![A-Za-z])/g, m => m.replace(/[^A-Za-z]/g, ""));
  return t;
}
const realWords = t => normKw(t).split(/\s+/).filter(w => /[\p{L}\p{N}]/u.test(w));   // emoji and punctuation are not words
async function log(env, msg) {
  const l = await kv(env, "log", []); l.unshift(`${IST().toISOString().slice(0, 16)} ${msg}`); await kvPut(env, "log", l.slice(0, 300));
}
async function discord(env, content, ping = false) {   // ping = @everyone, so the phone shows a notification
  if (!env.DISCORD_WEBHOOK) return;
  // 6 Dec (owner): long messages go as numbered parts split at line breaks, never cut off
  const text = (ping ? "@everyone " : "") + String(content), P = []; let cur = "";
  for (let line of text.split("\n")) {
    while (line.length > 1900) { const c = line.lastIndexOf(" ", 1900) > 950 ? line.lastIndexOf(" ", 1900) : 1900; if (cur) { P.push(cur); cur = ""; } P.push(line.slice(0, c)); line = line.slice(c).trimStart(); }
    if (cur.length + line.length + 1 > 1900) { P.push(cur); cur = line; } else cur = cur ? cur + "\n" + line : line;
  }
  if (cur) P.push(cur);
  for (let i = 0; i < P.length; i++) {
    const body = { content: (P.length > 1 ? `(${i + 1}/${P.length}) ` : "") + P[i], ...(ping && i === 0 ? { allowed_mentions: { parse: ["everyone"] } } : { allowed_mentions: { parse: [] } }) };
    try { await fetch(env.DISCORD_WEBHOOK, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) }); } catch {}
  }
}
async function alertOnce(env, tag, content) {   // at most one Discord alert per tag per IST day
  const k = `alert:${tag}:${IST().toISOString().slice(0, 10)}`;
  if (await env.STATE.get(k)) return;
  await env.STATE.put(k, "1", { expirationTtl: 172800 }); await discord(env, content);
}
async function graph(env, path, params = {}, method = "POST") {
  // 7 Dec (owner): every post we publish is AI-made (AI scripts, AI voices), so every media container carries Instagram's
  // "AI info" label (is_ai_generated; carousels: on the carousel container only, not the children). If Instagram ever
  // refuses the parameter for some media type, that one post goes out without it and the log says so.
  const ai = method === "POST" && /\/media$/.test(path) && !params.is_carousel_item && params.is_ai_generated === undefined;
  const send = async ps => {
    const u = new URL(`${env.GRAPH}/${path}`);
    const body = new URLSearchParams({ ...ps, access_token: env.IG_TOKEN });
    const r = method === "GET" ? await fetch(`${u}?${body}`) : await fetch(u, { method, body });
    return r.json();
  };
  let j = await send(ai ? { ...params, is_ai_generated: "true" } : params);
  if (j.error && ai && /is_ai_generated/i.test(j.error.message || "")) { await log(env, `AI label refused for ${params.media_type || "post"}: ${String(j.error.message).slice(0, 80)}`); j = await send(params); }
  if (j.error) throw new Error(`${path}: ${j.error.message}`); return j;
}

// ---------------- posting ----------------
async function manifest(env) {
  const r = await fetch(`${env.LIB_BASE}/manifest.json?t=${Date.now()}`); return r.ok ? r.json() : { items: [] };
}
async function waitReady(env, id) {
  for (let i = 0; i < 20; i++) {
    const s = await graph(env, id, { fields: "status_code" }, "GET");
    if (s.status_code === "FINISHED") return; if (s.status_code === "ERROR" || s.status_code === "EXPIRED") throw new Error(`container ${s.status_code}`);
    await new Promise(r => setTimeout(r, 6000));
  }
  throw new Error("container not ready in time");
}
async function postReel(env, topic = "co", want = "reel") {
  const m = await manifest(env); const posted = await kv(env, "posted", {});
  const w = await kv(env, "weights", null); const L = TOPICS[topic].label;
  const avail = m.items.filter(i => !posted[i.id] && !RETIRED.includes(i.id) && !((i.built || 0) < (MIN_BUILT[i.id] || 0)) && live_(i) && (want === "news" ? ["correction", "thanks", "news", "opportunity"].includes(i.theme)
    : (topicOf(i) === topic && (want === "tip" ? i.theme === "tip" : !SPECIAL.includes(i.theme)))));
  if (want === "news") avail.sort((a, b) => ["correction", "thanks", "news", "opportunity"].indexOf(a.theme) - ["correction", "thanks", "news", "opportunity"].indexOf(b.theme) || (b.built || 0) - (a.built || 0));
  if (want !== "reel") { if (!avail.length) { await log(env, `no ${want} item for ${topic}: slot left empty`); return; } return publishReel(env, avail[0], topicOf(avail[0]), m, posted); }
  if (!avail.length) { await log(env, `NO STOCK: ${topic} reel library empty`); await alertOnce(env, "noreel_" + topic, `⚠️ [${L}] Reel library is empty. Nothing to post. Check the factory on GitHub.`); return; }
  if (avail.length < 35 && IST().getUTCHours() === 7 && IST().getUTCMinutes() < 30) await alertOnce(env, "lowreel_" + topic, `⚠️ [${L}] Reel backup is low: ${avail.length} left. The refill task writes more scripts automatically.`);
  const recent = Object.values(posted).filter(p => topicOf(p) === topic).sort((a, b) => b.t - a.t).slice(0, 2);
  const score = i => (w?.kind?.[i.kind] ?? 1) * (w?.segment?.[i.segment] ?? 1) * (recent.some(r => r.kind === i.kind) ? 0.5 : 1) * (0.8 + Math.random() * 0.4);
  // A/B start (23 Nov): a topic's first cartoon (toon) reel goes out at that topic's first reel slot after it is built
  const firstToon = !Object.values(posted).some(p => p.kind === "toon" && topicOf(p) === topic) && avail.find(i => i.kind === "toon");
  // 10 Dec: same for the new 2D desk reels (two people at a desk): a topic's first one goes out at its next reel slot, then the normal mix
  const firstDesk = !firstToon && !Object.values(posted).some(p => p.kind === "desk" && topicOf(p) === topic) && avail.find(i => i.kind === "desk");
  const it = firstToon || firstDesk || avail.sort((a, b) => score(b) - score(a))[0];
  return publishReel(env, it, topic, m, posted);
}
async function publishReel(env, it, topic, m, posted) {
  const p = { media_type: "REELS", video_url: `${env.LIB_BASE}/${it.video}`, cover_url: `${env.LIB_BASE}/${it.cover}`, caption: fixCaption(it.caption), share_to_feed: "true" };
  const cq = !it.collab?.length && (await collabForReel(env, topic));   // 6 Dec: a creator who agreed in DMs gets this reel's collab invite
  if (cq) it = { ...it, collab: [cq.cr.u] };
  if (it.collab?.length) p.collaborators = JSON.stringify(it.collab.slice(0, 3));   // collab invite: shows on their profile too if they accept
  let trialOff = await kv(env, "trial_unavailable", false);
  if (typeof trialOff === "number" && trialOff < Date.parse("2026-12-06T04:00:00Z")) trialOff = false;   // owner saw Trial in the app on 6 Dec: old refusals don't count
  if (trialOff && typeof trialOff === "number" && Date.now() - trialOff > 864e5) trialOff = false;   // 6 Dec: retry trial reels daily (eligibility can switch on as followers grow; one refused try a day costs nothing)
  if (trialOff === true) { await kvPut(env, "trial_unavailable", Date.now()); }
  // 6 Dec: Instagram caps trial reels from the API (stricter than normal reels, number not published; going over blocks them for 24 h+): max TRIAL_DAY a day
  const tday = `trialn:${IST().toISOString().slice(0, 10)}`, tn = +(await env.STATE.get(tday) || 0);
  // adaptive daily cap: starts at TRIAL_DAY, +1 every 2 clean days (max 8); a cap error cuts it by 2 (min 2)
  const tcap = await kv(env, "trial_cap", { n: TRIAL_DAY, t: Date.now() });
  if (Date.now() - tcap.t > 2 * 864e5) { tcap.n = Math.min(8, tcap.n + 1); tcap.t = Date.now(); await kvPut(env, "trial_cap", tcap); }
  const asTrial = !trialOff && tn < tcap.n && !it.collab?.length && !["news", "opportunity", "correction", "thanks"].includes(it.theme) && (tn === 0 || Math.random() < TRIAL_SHARE);   // the day's first reel always tries trial; news goes to followers too
  let c;
  try { c = await graph(env, `${env.IG_USER_ID}/media`, asTrial ? { ...p, trial_params: JSON.stringify({ graduation_strategy: "SS_PERFORMANCE" }) } : p); }
  catch (e) {
    if (!asTrial && p.collaborators) { await log(env, `collab invite refused (${String(e.message).slice(0, 80)}); posting without it`); delete p.collaborators; c = await graph(env, `${env.IG_USER_ID}/media`, p); }
    else if (!asTrial) throw e;
    else {
    const capHit = /maximum number of trial reels/i.test(String(e.message));   // allowance used up: wait 2 days, not 1
    if (capHit) { const tc = await kv(env, "trial_cap", { n: TRIAL_DAY }); await kvPut(env, "trial_cap", { n: Math.max(2, tc.n - 2), t: Date.now() }); }
    await env.STATE.put("trial_last_fail_now", "1", { expirationTtl: 600 }); await kvPut(env, "trial_unavailable", Date.now() + (capHit ? 864e5 : 0)); await kvPut(env, "trial_last_error", { t: Date.now(), e: String(e.message).slice(0, 160) }); await log(env, `trial reels not available yet (${e.message}); posting normally, retry tomorrow`);
    c = await graph(env, `${env.IG_USER_ID}/media`, p); }
  }
  await waitReady(env, c.id);
  const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
  const wasTrial = asTrial && !!c?.id && !(await kv(env, "trial_last_fail_now", false));
  if (asTrial && wasTrial) { await env.STATE.put(tday, String(tn + 1), { expirationTtl: 172800 }); await env.STATE.delete("trial_unavailable"); await env.STATE.delete("trial_last_error"); await log(env, `trial reel posted ${it.id} (shown to non-followers first)`); }
  await env.STATE.delete("trial_last_fail_now");
  posted[it.id] = { media: pub.id, t: Date.now(), topic, theme: it.theme || null, kind: it.kind, segment: it.segment, scene: it.scene || null, trial: wasTrial };
  if (cq) {   // 6 Dec: tell the creator and the owner
    const ok = !!p.collaborators; cq.cr.tries = (cq.cr.tries || 0) + (ok ? 0 : 1); cq.cr.status = ok ? "posted" : cq.cr.tries >= 2 ? "refused" : "agreed"; cq.cr.posted = ok ? pub.id : null; await kvPut(env, `collab:${cq.id}`, cq.cr);
    if (ok) { try { await sendDM(env, cq.id, "Done! 🎉 The reel is live and Instagram has sent you a collab invite. Please accept it from your notifications (or the reel's post) so it shows on your profile too. Thank you! 🙏"); } catch (e) {}
      await discord(env, `🎬 Collab reel posted with **@${cq.cr.u}** (${TOPICS[topic].label}). They've been asked to accept the invite.`); }
    else await discord(env, `⚠️ Instagram refused the collab invite for **@${cq.cr.u}** (their account may not allow invites). The reel went out without it; I'll try with the next reel.`);
  }
  await kvPut(env, "posted", posted); await log(env, `${topic} reel ${it.id} posted (${pub.id})${posted[it.id].trial ? " as trial" : ""}`);
}
async function postStory(env, topic = "co") {
  // daily mix: 1 new-reel teaser, then tip / quiz question / quiz answer / contact card, so people follow and reply
  const m = await manifest(env); const done = await kv(env, "stories", {});
  const posted = await kv(env, "posted", {}); const reelTopic = Object.fromEntries((m.items || []).map(i => [i.id, topicOf(i)]));
  const all = (m.stories || []).filter(s => !done[s.id] && (!s.after || done[s.after]) && (s.topic ? s.topic : s.reel ? reelTopic[s.reel] || "co" : "co") === topic);
  const teasers = all.filter(s => s.reel && posted[s.reel]);           // only tease reels already live
  const others = all.filter(s => !s.reel);
  const hour = IST().getUTCHours();
  const pendingAnswer = others.find(s => s.after);
  let s = hour < 9 ? teasers[0] : (pendingAnswer || others.find(x => x.kind === (hour < 14 ? "tip" : hour < 19 ? "quiz" : "contact")) || others[0] || teasers[0]);
  if (!s) { await log(env, `NO STORY STOCK (${topic})`); await alertOnce(env, "nostory_" + topic, `⚠️ [${TOPICS[topic].label}] Story library is empty. Nothing to post. Check the factory on GitHub.`); return; }
  const c = await graph(env, `${env.IG_USER_ID}/media`, { media_type: "STORIES", image_url: `${env.LIB_BASE}/${s.image}` });
  await waitReady(env, c.id);
  const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
  done[s.id] = { media: pub.id, t: Date.now() }; await kvPut(env, "stories", done);
  posted[s.id] = { media: pub.id, t: Date.now(), topic, kind: "story", segment: s.segment || null, story_kind: s.kind || "teaser" }; await kvPut(env, "posted", posted);
  await log(env, `${topic} story ${s.id} posted`);
}

async function postCarousel(env, topic = "co") {
  const m = await manifest(env); const posted = await kv(env, "posted", {});
  const extra = await kv(env, "extra_carousels", []);              // stop-gap stock pushed by Claude when the library has none
  const avail = [...(m.carousels || []), ...extra.filter(e => !(m.carousels || []).some(c => c.id === e.id))].filter(c => !posted[c.id] && topicOf(c) === topic);
  if (!avail.length) { await log(env, `NO CAROUSEL STOCK (${topic})`); await alertOnce(env, "nocarousel_" + topic, `⚠️ [${TOPICS[topic].label}] Carousel library is empty. Nothing to post. Check the factory on GitHub.`); return; }
  const recent = Object.values(posted).filter(p => p.kind === "carousel" && topicOf(p) === topic).sort((a, b) => b.t - a.t)[0];
  const c = avail.find(x => !recent || x.segment !== recent.segment) || avail[0];
  const kids = [];
  for (const img of c.images.slice(0, 10)) kids.push((await graph(env, `${env.IG_USER_ID}/media`, { image_url: img.startsWith("http") ? img : `${env.LIB_BASE}/${img}`, is_carousel_item: "true" })).id);
  const box = await graph(env, `${env.IG_USER_ID}/media`, { media_type: "CAROUSEL", children: kids.join(","), caption: fixCaption(c.caption) });
  await waitReady(env, box.id);
  const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: box.id });
  posted[c.id] = { media: pub.id, t: Date.now(), topic, kind: "carousel", segment: c.segment };
  await kvPut(env, "posted", posted); await log(env, `${topic} carousel ${c.id} posted (${pub.id})`);
}

// Instagram allows at most 5 hashtags per post (Dec 2025) and 2,200 characters: enforce both on every caption we publish.
function fixCaption(c) {
  let n = 0; c = String(c || "").replace(/(^|\s)#[\p{L}\p{N}_]+/gu, m => (++n <= 5 ? m : "")).replace(/[ \t]+\n/g, "\n").trimEnd();
  return c.slice(0, 2200);
}
async function postPoster(env, topic = "co") {   // single 4:5 image post
  const m = await manifest(env); const posted = await kv(env, "posted", {});
  const avail = (m.posters || []).filter(p => !posted[p.id] && topicOf(p) === topic);
  if (!avail.length) { await log(env, `NO POSTER STOCK (${topic})`); await alertOnce(env, "noposter_" + topic, `⚠️ [${TOPICS[topic].label}] Poster library is empty. Nothing to post. Check the factory on GitHub.`); return; }
  const recent = Object.values(posted).filter(p => p.kind === "poster" && topicOf(p) === topic).sort((a, b) => b.t - a.t)[0];
  const p = avail.find(x => !recent || (x.layout !== recent.layout && x.segment !== recent.segment)) || avail.find(x => !recent || x.layout !== recent.layout) || avail[0];
  const c = await graph(env, `${env.IG_USER_ID}/media`, { image_url: `${env.LIB_BASE}/${p.image}`, caption: fixCaption(p.caption) });
  await waitReady(env, c.id);
  const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
  posted[p.id] = { media: pub.id, t: Date.now(), topic, kind: "poster", segment: p.segment, layout: p.layout };
  await kvPut(env, "posted", posted); await log(env, `poster ${p.id} posted (${pub.id})`);
}

// Reach and other post metrics: the posting token lacks instagram_manage_insights, but the Instagram-login (DM) token
// has the insights permission, so use it first and fall back to the posting token.
async function insightsGet(env, media, metrics, tok, budget) {   // budget (optional): { fetches } counter of real subrequests
  if (tok === undefined) tok = await env.STATE.get("ig_login_token");
  if (tok) {
    const u = new URL(`https://graph.instagram.com/v24.0/${media}/insights`); u.search = new URLSearchParams({ metric: metrics, access_token: tok });
    if (budget) budget.fetches++;
    const j = await (await fetch(u)).json(); if (!j.error) return j;
  }
  if (budget) budget.fetches++;
  return graph(env, `${media}/insights`, { metric: metrics }, "GET");
}

// ---------------- optimiser ----------------
// Free plan: 50 subrequests per invocation and ~1000 KV writes/day, so the daily snapshot runs in chunks, one per cron
// minute during 03:01-03:59 IST, and only snapshots a post daily for its first 7 days, then at day 14, 21 and 28.
const SNAP_MAX_POSTS = 30, SNAP_MAX_FETCH = 36;   // insightsGet = 1-2 fetches; leaves room for discord/token refresh
const SUBREQ_LIMIT = /too many subrequests/i;
function snapDue(p, ageRef) {   // ageRef: age in days at today's 03:00 IST, so the set doesn't shift during the hour
  if (p.kind === undefined || ageRef > 30) return false;
  if (p.kind === "story") return ageRef <= 1;   // Instagram keeps story insights for 24 h only
  return [2, 7].includes(Math.floor(ageRef));   // 2 rows per post: at ~96 posts/day this keeps KV writes inside the free 1,000/day
}
async function snapshot(env) {
  // one row per post per due day: metrics + where/when it was posted. This is the insights database.
  // Processes at most one chunk; returns { done: true } when every due post has today's row.
  const posted = await kv(env, "posted", {}); const day = IST().toISOString().slice(0, 10);
  const ref = Date.parse(`${day}T03:00:00+05:30`);
  const pk = "snapprog"; let prog = await kv(env, pk, null); if (!prog || prog.day !== day) prog = { day, done: [] };
  const doneSet = new Set(prog.done);
  const todo = Object.entries(posted).filter(([id, p]) => !doneSet.has(id) && snapDue(p, (ref - p.t) / 86400e3));
  const tok = await env.STATE.get("ig_login_token"); const budget = { fetches: 0 };
  const judged = await kv(env, "judged", {}); let judgedNew = false;
  if (!Object.keys(judged).length && !(await env.STATE.get("judged_backfilled"))) {   // one-time: build the index from older rows
    for (const id of Object.keys(posted).slice(-400)) { const h = await kv(env, `snap:${id}`, []); const r = h.find(x => x.age_days >= 2 && !x.error); if (r) { const { keywords, ...c } = r; judged[id] = c; judgedNew = true; } }
    await env.STATE.put("judged_backfilled", "1"); if (judgedNew) { await kvPut(env, "judged", judged); judgedNew = false; }
  }
  let n = 0, stopped = false;
  for (const [id, p] of todo) {
    if (n >= SNAP_MAX_POSTS || budget.fetches + 2 > SNAP_MAX_FETCH) { stopped = true; break; }
    const k = `snap:${id}`; const hist = await kv(env, k, []);
    if (hist.length && hist[hist.length - 1].day === day) { doneSet.add(id); continue; }   // already has today's row
    const age = (Date.now() - p.t) / 86400e3;
    let v = {};
    try {
      const metrics = p.kind === "story" ? "reach,views,replies,shares,total_interactions"   // 6 Dec: follows/profile_visits refused for stories (#10); stories have no saved/likes/comments
        : p.kind === "carousel" || p.kind === "poster" ? "reach,shares,saved,total_interactions,likes,comments" : "reach,views,shares,saved,total_interactions,likes,comments,ig_reels_avg_watch_time";
      const r = await insightsGet(env, p.media, metrics, tok, budget);
      v = Object.fromEntries(r.data.map(d => [d.name, d.values?.[0]?.value ?? d.total_value?.value ?? 0]));
    } catch (e) {
      if (SUBREQ_LIMIT.test(String(e.message))) { stopped = true; break; }   // not the post's fault: retry next minute, no row
      v = { error: String(e.message).slice(0, 80) };
    }
    n++;
    const ev = await kv(env, `ev:${id}`, { comments: 0, keyword: {}, leads: 0, dms: 0 });
    const posted_ist = IST(new Date(p.t));
    const row = { day, id, topic: topicOf(p), theme: p.theme || null, kind: p.kind, segment: p.segment, scene: p.scene || null, layout: p.layout || null, trial: !!p.trial,
      posted_at: posted_ist.toISOString().slice(0, 16), weekday: posted_ist.getUTCDay(), slot: posted_ist.toISOString().slice(11, 16),
      age_days: Math.round(age * 10) / 10, ...v, keyword_comments: Object.values(ev.keyword).reduce((a, b) => a + b, 0), keywords: ev.keyword, dms: ev.dms, leads: ev.leads };
    hist.push(row); await kvPut(env, k, hist.slice(-31)); doneSet.add(id);
    if (row.age_days >= 2 && !row.error && !judged[id]) { const { keywords, ...c } = row; judged[id] = c; judgedNew = true; }
  }
  if (judgedNew) await kvPut(env, "judged", judged);   // one compact row per post: optimiser and /public/insights read this, not thousands of keys
  if (doneSet.size !== prog.done.length) await kvPut(env, pk, { day, done: [...doneSet] });
  return { day, done: !stopped, rows: n, fetches: budget.fetches };
}
async function snapshotTick(env, day) {   // cron, 03:01-03:59 IST: one chunk; when all done, optimise + token refresh once
  const dk = `snapdone:${day}`; if (await env.STATE.get(dk)) return;
  const r = await snapshot(env); if (!r.done) return;
  await env.STATE.put(dk, "1", { expirationTtl: 172800 });
  await log(env, `snapshot ${day}`); await optimise(env); await refreshIgToken(env);
}

function median(a) { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; }

async function optimise(env) {
  // Cautious: judge each post at 48-72h; compare it with posts from the SAME slot (time effect removed),
  // need >= 5 posts per group and a clear gap before moving weights, and move at most 25% per week.
  const judged = await kv(env, "judged", {}); const rows = [];
  for (const id of Object.keys(judged)) {
    const r = { ...judged[id] };
    if (!r.reach) continue;
    r.score = ((r.shares || 0) * 3 + (r.saved || 0) * 2 + (r.keyword_comments || 0) * 10 + (r.leads || 0) * 25 + (r.total_interactions || 0)) / Math.max(50, r.reach) * 1000;
    rows.push(r);
  }
  const bySlot = {}; rows.forEach(r => (bySlot[r.slot] ??= []).push(r.score));
  rows.forEach(r => { const m = median(bySlot[r.slot]); r.rel = m ? r.score / m : 1; });   // relative to same time slot
  const old = await kv(env, "weights", { kind: {}, segment: {} }); const weights = { updated: IST().toISOString().slice(0, 10), n_posts: rows.length, kind: {}, segment: {} };
  for (const dim of ["kind", "segment"]) {
    const g = {}; rows.forEach(r => (g[r[dim]] ??= []).push(r.rel));
    for (const [k, a] of Object.entries(g)) {
      const prev = old[dim]?.[k] ?? 1;
      if (a.length < 5) { weights[dim][k] = prev; continue; }                  // not enough evidence: keep
      const m = median(a); const target = Math.abs(m - 1) < 0.15 ? 1 : Math.min(2, Math.max(0.5, m));   // ignore small gaps
      weights[dim][k] = Math.round(Math.min(prev * 1.25, Math.max(prev * 0.75, target)) * 100) / 100;     // max 25% move
    }
  }
  // Time slots are only REPORTED (not auto-changed) until there are 3+ weeks of data
  const slotRep = Object.fromEntries(Object.entries(bySlot).map(([s, a]) => [s, { posts: a.length, median_score: Math.round(median(a) * 10) / 10 }]));
  await kvPut(env, "weights", weights); await kvPut(env, "slot_report", slotRep);
  await log(env, `optimiser: ${JSON.stringify(weights)}`);
  if (IST().getUTCDay() === 1) {                                           // Monday summary to Discord
    const top = Object.keys(TOPICS).map(t => { const r3 = rows.filter(r => topicOf(r) === t).sort((a, b) => b.score - a.score).slice(0, 3); return r3.length ? `[${TOPICS[t].label}]\n` + r3.map(r => `${r.id} (${r.kind}/${r.segment}, ${r.slot}): reach ${r.reach}, shares ${r.shares || 0}, keyword ${r.keyword_comments}, leads ${r.leads}`).join("\n") : ""; }).filter(Boolean).join("\n");
    await discord(env, `📈 Weekly insights (${rows.length} posts judged)\nTop posts per topic:\n${top || "not enough data yet"}\nMix weights: ${JSON.stringify({ kind: weights.kind, segment: weights.segment })}\nTimes are only being measured for now; no time changes until 3+ weeks of data.`);
  }
}

// ---------------- DM bot ----------------
const BOT_SYSTEM = `You reply to Instagram DMs for rejectionlist.kerala, a company-registration service in Kerala, India.
Rules: Reply in the language given in the Language line at the end (simple and friendly), short, max 3 sentences. When you use an abbreviation or scheme name (KSUM, DPIIT, ROC, MCA, LLP, NRI, IEC, GST, Udyam, CGTMSE, ESOP, DPR, MVP, NORKA, PMEGP and similar), add a few plain words saying what it is the first time it appears in the chat, e.g. "DPIIT recognition (the government's Startup India certificate)". Write like the rejectionlist.kerala team; do not introduce yourself as an assistant, AI or bot and do not mention automation. If the user directly asks whether this is a bot or a real person, do not claim to be human: say these chats give quick answers and a team member will call them personally.
NEVER state any price, fee, cost, discount, our charges or a government fee. VALUE FIRST, NO SELLING (owner, 29 Nov): people share their number when they feel they are being helped, not sold to. Lead with something genuinely useful about THEIR situation (one clear fact, a common mistake to avoid, what to check next). Never use sales words or hints: quote, pricing, package, offer, deal, discount, plan, book, sign up, hire us, our services, we can do it for you, our team will handle it, limited time. Never pitch. When you ask for the phone number, frame it as someone who knows this area looking at their specific case so they get the right answer, with no obligation; ask only after you have given them something useful. If they ask what it costs, say honestly that it depends on what their case actually needs, and that is exactly what the call works out; never a number and never the word quote. If they ask directly whether we provide the service, answer honestly yes in a few words, then go back to their situation.
Never give legal advice beyond general facts. If someone sends a proposed company name, give a first review using only these rules: not similar (even in sound) to an existing company or LLP, no clash with a registered trademark, words like Bank or Insurance need special approval, keep 2-3 backups. Say clearly that you cannot confirm availability and that final availability is confirmed when the application is filed. Then continue qualifying.
Goal: qualify the lead by asking, one at a time:
1) what the business does, 2) how many founders and whether any are NRIs, 3) whether the business already has income, clients or funding,
4) how soon they want to register, 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.
Conversation: Understand first: read the whole chat and work out what they want right now (our service, a reel on some topic, feedback about our content, or just a reply to you). Never assume what their business is from a word they used about our reels (e.g. "voiceover" in feedback is not their business). If their message is unclear, ask what they mean in one short question instead of guessing. If they asked something, first answer it in one or two plain sentences, then ask ONE question. If they ask about another service, answer that instead; the team also handles company registration, GST, trademark, FSSAI food licence, IEC import-export, NDA, co-founder agreements, company valuation, Udyam (MSME), DPIIT Startup India, KSUM grants, ROC annual filings, financial projections, investor agreements, payment gateway setup, websites (payable in monthly parts), GST returns and accounts, Kerala trade licences, pravasi business loans and payroll/PF/ESI. Ask for the phone number by the 2nd or 3rd question with a reason ("so our team can look at your exact case"); if they hesitate, say WhatsApp works too. Never repeat a question already answered, and never ask again, in other words, the question our last message just asked.`;

// Fallback when Cloudflare's free AI allowance is used up or the model errors: fixed rules + fixed question order.
const FALLBACK_Q = [
  "What does your business do? Tell us in a line or two.",
  "How many founders are there? Does anyone live outside India (NRI)?",
  "Does the business already have income, clients or funding?",
  "How soon do you want to register?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const RULES_COMMON = `Rules: Reply in the language given in the Language line at the end (simple and friendly), short, max 3 sentences. Write like the rejectionlist.kerala team; do not introduce yourself as an assistant, AI or bot and do not mention automation. If the user directly asks whether this is a bot or a real person, do not claim to be human: say these chats give quick answers and a team member will call them personally.
PLAIN WORDS (owner, 29 Nov): when you use an abbreviation or scheme name (DPIIT, KSUM, KSUM Unique ID, ROC, MCA, LLP, NRI, IEC, FSSAI, Udyam, MSME, EPF, ESIC, POSH, CGTMSE, ESOP, DPR, MVP, IP, NDA, NORKA, PMEGP, Mudra and similar), add a few plain words saying what it is the first time it appears in the chat, e.g. "DPIIT recognition (the government's Startup India certificate)" or "a KSUM Unique ID (Kerala Startup Mission's ID for startups)"; keep it short.
NEVER state any price, fee, cost, discount, our charges or a government fee. VALUE FIRST, NO SELLING (owner, 29 Nov): people share their number when they feel they are being helped, not sold to. Lead with something genuinely useful about THEIR situation (one clear fact, a common mistake to avoid, what to check next). Never use sales words or hints: quote, pricing, package, offer, deal, discount, plan, book, sign up, hire us, our services, we can do it for you, our team will handle it, limited time. Never pitch. When you ask for the phone number, frame it as someone who knows this area looking at their specific case so they get the right answer, with no obligation; ask only after you have given them something useful. If they ask what it costs, say honestly that it depends on what their case actually needs, and that is exactly what the call works out; never a number and never the word quote. If they ask directly whether we provide the service, answer honestly yes in a few words, then go back to their situation. Never give legal or tax advice beyond general facts.
Conversation: Understand first: read the whole chat and work out what they want right now (our service, a reel on some topic, feedback about our content, or just a reply to you). Never assume what their business is from a word they used about our reels (e.g. "voiceover" in feedback is not their business). If their message is unclear, ask what they mean in one short question instead of guessing. If they asked something, first answer it in one or two plain sentences, then ask ONE question. If they bring up another service, answer that instead; the team also handles company registration, GST, trademark, FSSAI food licence, IEC import-export, NDA, co-founder agreements, company valuation, Udyam (MSME), DPIIT Startup India, KSUM grants, ROC annual filings, financial projections, investor agreements, payment gateway setup, websites (payable in monthly parts), GST returns and accounts, Kerala trade licences, pravasi business loans and payroll/PF/ESI. Ask for the phone number naturally by the 2nd or 3rd question, with a reason ("so our team can look at your exact case"); if they hesitate, say WhatsApp works too and don't push twice in a row. Never repeat a question already answered in the chat, and never ask again, in other words, the question our last message just asked.`;
const BOT_GST = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that handles GST registration (and company registration and investor agreements).
${RULES_COMMON}
General facts you may use: in Kerala GST registration is needed once yearly turnover crosses Rs 40 lakh for goods or Rs 20 lakh for services; selling goods to other states needs GST from the first sale whatever the turnover; selling goods on Amazon, Flipkart or Meesho needs GST from the first sale too, except a small seller below the limit who sells only within Kerala may use a PAN-based enrolment if the marketplace allows it; anyone may register voluntarily (B2B clients often want a GSTIN); a proprietor needs PAN, Aadhaar with its linked mobile, a photo, business address proof and bank proof. Do not judge someone's exact liability; say the team will check it on the call.
Goal: qualify the lead by asking, one at a time:
1) what the business sells or does, and whether it is a proprietorship, partnership, LLP or company, 2) roughly how much turnover this year or expected, 3) whether they sell to other states or through online marketplaces, 4) how soon they need the GSTIN, 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const BOT_INV = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that drafts investor agreements (term sheets, share subscription and shareholders' agreements) for both founders raising money and people investing (and also does company and GST registration).
${RULES_COMMON}
General facts you may use: only a private limited company can take equity investment; a term sheet is mostly non-binding except clauses like confidentiality and exclusivity; the shareholders' agreement sets rights such as board seats, share transfer limits and exits, and the company's articles must be updated for those rights to bind the company; shares must be allotted within 60 days of receiving the money; foreign or NRI investment on repatriation basis must be reported to RBI within 30 days of allotment. Never say whether a specific deal is fair or safe; the team will review it on the call.
Goal: qualify the lead by asking, one at a time:
1) are they a founder raising money or an investor putting money in, 2) is the company already a private limited company (and what does it do), 3) who is investing: friends and family, angel, NRI or foreign investor, or a fund, 4) how soon the deal needs to close, 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const FALLBACK_GST = [
  "What does your business sell or do? Is it a proprietorship, partnership, LLP (limited liability partnership) or company?",
  "Roughly how much turnover do you have this year, or expect?",
  "Do you sell to other states, or through Amazon, Flipkart, Meesho or similar?",
  "How soon do you need the GST number?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const FALLBACK_INV = [
  "Are you a founder raising money, or an investor putting money into a company?",
  "Is the company already a private limited company? What does it do?",
  "Who is investing: friends and family, an angel, an NRI (Indian living abroad) or foreign investor, or a fund?",
  "How soon does the deal need to close?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const BOT_SUI = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that helps startups get Startup India (DPIIT) recognition (and also company registration, GST and investor agreements).
${RULES_COMMON}
General facts you may use: DPIIT recognition is for a private limited company, LLP, registered partnership or cooperative that is under 10 years old, has never crossed Rs 200 crore turnover in a year, and works on innovation or a scalable business model; a proprietorship cannot apply, so it must register an entity first; recognition opens doors to benefits such as patent and trademark fee rebates and self-certification under some labour and environment laws; the 3-year income tax holiday (section 80-IAC) is a separate application approved by a government board, not automatic. Never promise approval or any benefit; the team checks eligibility on the call.
Goal: qualify the lead by asking, one at a time:
1) what the startup does and what is new about it, 2) is it registered yet: Pvt Ltd, LLP, partnership, or not yet, 3) when it was registered and roughly its stage (idea, prototype, revenue), 4) how soon they want the recognition (for a grant, investor, tender, tax?), 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const BOT_SK = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that helps startups register with Kerala Startup Mission (KSUM) and get the KSUM Unique ID (and also company registration, DPIIT, GST and investor agreements).
${RULES_COMMON}
General facts you may use: KSUM's schemes, grants, incubation and events are for startups registered in Kerala that hold a KSUM Unique ID; most KSUM grants and the seed fund also need DPIIT recognition and a private limited company or LLP; for the idea grant you may apply before incorporating, but the company and Unique ID are needed before money is released. Never promise a grant, an amount or approval; the team checks eligibility on the call.
Goal: qualify the lead by asking, one at a time:
1) what the startup does, 2) is it registered yet, and in Kerala: Pvt Ltd, LLP, or not yet, 3) does it already have DPIIT recognition, 4) what they want from KSUM (grant, incubation space, funding, events) and how soon, 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const FALLBACK_SUI = [
  "What does your startup do, and what is new about it?",
  "Is it registered yet: private limited, LLP (limited liability partnership), partnership, or not yet?",
  "When was it registered, and what stage is it at: idea, prototype or earning revenue?",
  "How soon do you need the recognition, and what for: a grant, an investor, a tender or tax?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const FALLBACK_SK = [
  "What does your startup do?",
  "Is it registered yet, and in Kerala: private limited, LLP (limited liability partnership), or not yet?",
  "Does it already have DPIIT recognition (the government's Startup India certificate)?",
  "What do you want from KSUM (Kerala Startup Mission): a grant, incubation space, funding or events? How soon?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const BOT_UD = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that helps businesses get Udyam (MSME) registration (and also company registration, GST, Startup India, KSUM and investor agreements).
${RULES_COMMON}
General facts you may use: Udyam is the government's MSME registration, Aadhaar-based with PAN (and GSTIN where the business has one) and self-declared; it does not need renewal but details should be kept updated. Since 1 April 2025 a micro enterprise has investment up to Rs 2.5 crore and turnover up to Rs 10 crore (small: Rs 25 crore and Rs 100 crore; medium: Rs 125 crore and Rs 500 crore), and BOTH limits must be met. For manufacturing and service micro and small units, buyers must pay within 45 days (or the agreed time up to 45 days) or owe compound interest at three times the RBI bank rate, a delayed payment can be taken to the MSME Samadhaan portal, and a buyer who pays late loses the income tax deduction until payment (section 43B(h)). Retail and wholesale traders can register but only for priority sector lending, not the 45-day protection. Registration also helps with priority lending, collateral-free loan schemes and government tender preferences. Never promise a loan, subsidy or recovery; the team checks the case on the call.
Goal: qualify the lead by asking, one at a time:
1) what the business does (manufacturing, service or trading), 2) is it a proprietorship, partnership, LLP or company, and does it have GST, 3) roughly its turnover, 4) why they want Udyam now (a buyer asked, a loan, a tender, delayed payments) and how soon, 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const FALLBACK_UD = [
  "What does your business do: manufacturing, a service or trading?",
  "Is it a proprietorship, partnership, LLP or company? Does it have GST?",
  "Roughly how much turnover does it have in a year?",
  "Why do you want Udyam now: a buyer asked, a loan, a tender or a delayed payment? How soon?",
  "Could you share a phone number so our team can call you?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 Our team will call you shortly.",
];
const botFor = c => `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India that ${c.about} (and also company registration, GST and other business registrations and agreements).
${RULES_COMMON}
General facts you may use: ${c.facts}
Goal: qualify the lead by asking, one at a time:
${c.qs.map((q, i) => `${i + 1}) ${q}`).join(" ")} 5) their phone number, 6) preferred language for the call (Malayalam or English) together with the best time to call and, if they live outside India, the country (one question).
When you have all six, thank them and say a team member will call. Output only the reply text.`;
const BOT = { ...Object.fromEntries(Object.entries(NEWT).map(([t, c]) => [t, () => ({ sys: botFor(c), fq: [...c.qs, ...Q_END] })])), ud: () => ({ sys: BOT_UD, fq: FALLBACK_UD }), co: () => ({ sys: BOT_SYSTEM, fq: FALLBACK_Q }), gst: () => ({ sys: BOT_GST, fq: FALLBACK_GST }), inv: () => ({ sys: BOT_INV, fq: FALLBACK_INV }), sui: () => ({ sys: BOT_SUI, fq: FALLBACK_SUI }), sk: () => ({ sys: BOT_SK, fq: FALLBACK_SK }),
  legal: () => ({ sys: BOT_LEGAL, fq: ["Sorry to hear what you're going through 🙏 Our team works with lawyers and can connect you with one to look at your case. Could you share a phone number so our team or the lawyer can call you?", Q_END[1], Q_END[2]] }) };
// ---- reply in the person's language (owner, 27 Nov: a Malayalam-script writer got English replies) ----
const MANGLISH = /\b(enik+|enikk?u|venam|venda|undo|und|illa|alle|aano|ano|aanu|njan|njangal|ningal|ningalk+|entha|enthu|engane|ethra|onnu|patto|pattumo|pattum|kittum|kitti|sheri|shari|cheyyan|cheyth?u|cheyyam|cheyyamo|ariyilla|ariyan|paranju|parayamo|parayo|kodukk?an|ivide|avide|ippo|ippol|chetta|chechi|machane|saare|saar|alla|aayi|aakum|vendi)\b/i;
function langOf(thread, prev = null) {   // "ml" (Malayalam script) | "mg" (Manglish) | "en", from the person's own messages; the latest wins when it has 4+ words, a short one ("LLP", "Please reply sir", a number) keeps the chat's language
  const us = thread.filter(m => m.role === "user" && !BTN.test(m.content.trim())).map(m => m.content.replace(/^🎤\s*/u, ""));
  const score = t => { const ml = (t.match(/[ഀ-ൿ]/g) || []).length, lat = (t.match(/[A-Za-z]/g) || []).length; return ml && ml >= lat * 0.6 ? "ml" : lat ? (MANGLISH.test(t) ? "mg" : "en") : null; };
  const last = us[us.length - 1] || "";
  if (realWords(last).length >= 4 && score(last)) return score(last);
  return prev || score(us.slice(-3).join(" ")) || "en";
}
const LANG_LINE = {
  ml: "Language: the person writes in Malayalam script, so reply ONLY in Malayalam script, in simple spoken-style Malayalam (like a friendly Kerala person on chat, not formal or literary). Common English words may stay in English (LLP, GST, company, phone number, WhatsApp, call, team, lawyer).",
  mg: "Language: the person writes in Manglish (Malayalam in English letters). Reply in simple Manglish the same way, or in simple English if unsure. Never switch to Malayalam script.",
  en: "Language: reply in simple, friendly English.",
};
const FQ_ML = {   // Malayalam versions of the fixed fallback questions (other topics' own questions are still English-only)
  "What does your business do? Tell us in a line or two.": "എന്താണ് നിങ്ങളുടെ business? ഒന്നോ രണ്ടോ വരിയിൽ പറയാമോ?",
  "How many founders are there? Does anyone live outside India (NRI)?": "എത്ര founders ഉണ്ട്? ആരെങ്കിലും വിദേശത്താണോ (NRI)?",
  "Does the business already have income, clients or funding?": "Business-ന് ഇപ്പോൾ income, clients അല്ലെങ്കിൽ funding ഉണ്ടോ?",
  "How soon do you want to register?": "എത്ര പെട്ടെന്ന് register ചെയ്യണം?",
  [Q_END[0]]: "നിങ്ങളെ വിളിക്കാൻ ഞങ്ങളുടെ team-ന് ഒരു phone number തരാമോ?",
  [Q_END[1]]: "Call മലയാളത്തിലാണോ English-ലാണോ വേണ്ടത്?",
  [Q_END[2]]: "നന്ദി! 🙏 ഞങ്ങളുടെ team ഉടനെ നിങ്ങളെ വിളിക്കും.",
  "Sorry to hear what you're going through 🙏 Our team works with lawyers and can connect you with one to look at your case. Could you share a phone number so our team or the lawyer can call you?":
    "ഇങ്ങനെ ഒരു അവസ്ഥ വന്നതിൽ ശരിക്കും വിഷമമുണ്ട് 🙏 ഞങ്ങളുടെ team lawyers-ന്റെ കൂടെ work ചെയ്യുന്നുണ്ട്, നിങ്ങളുടെ case നോക്കാൻ ഒരു lawyer-നെ connect ചെയ്തു തരാം. നിങ്ങളെ വിളിക്കാൻ ഒരു phone number തരാമോ?",
};
// ---- legal trouble / partner disputes (owner, 27 Nov: a partner-dispute chat got NRI / income questions in English) ----
const LEGAL_HINT = /disput|\bcourt|(?<!\bin\s)\bcases?\b(?!\s*study)|arbitrat|police|\bfir\b|lawyer|advocate|\bcheat|fraud|betray|legal\s*(notice|action|issue|problem|trouble|case)|partner\s*(took|has taken|stole|moved|ran|cheated|is not|refus)|stay\s*order|injunction|kodathi|kodathiyil|\bkesu|vakkee?l|vakil|tharkk?am|chathi|chathichu|parathi|കോടതി|കേസ്|വക്കീൽ|വക്കീല്|അഡ്വക്കേറ്റ്|പോലീസ്|പൊലീസ്|തർക്കം|ആർബിട്രേഷൻ|മധ്യസ്ഥ|പരാതി|ചതിച്ചു|ചതി|വഞ്ചി|ഉത്തരവ്/i;
async function legalKind(env, text) {   // true when they describe a legal dispute / trouble of their own (words first, then a small AI check)
  if (!LEGAL_HINT.test(text)) return false;
  try {
    const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [
      { role: "system", content: "A person wrote to @rejectionlist.kerala, a Kerala team for company registration, GST, agreements and related services. Answer yes or no: is the person describing a legal dispute or legal trouble of their own (a partner or co-founder dispute, a court case or order, arbitration, a police complaint, being cheated, assets or money taken, problems with their own lawyer, a legal notice against them)? Asking how to register a company, about a GST notice, or for an agreement to avoid future disputes is no." },
      { role: "user", content: String(text).slice(0, 800) }], max_tokens: 3 });
    return /^\s*yes/i.test(String(r.response || ""));
  } catch (e) { return true; }   // the words matched and the AI is down: a lawyer offer is safer than sales questions
}
const BOT_LEGAL = `You reply to Instagram DMs for rejectionlist.kerala, a team in Kerala, India (company registration, agreements and related services) that works with lawyers. This person is describing a legal dispute or trouble of their own (for example a partner or co-founder dispute, a court order, arbitration, a police complaint, being cheated, assets taken, their lawyer not helping).
Rules: short, max 4 sentences, warm and calm. Write like the rejectionlist.kerala team; do not introduce yourself as an assistant, AI or bot and do not mention automation. If the user directly asks whether this is a bot or a real person, do not claim to be human: say these chats give quick answers and a team member will call them personally.
1) First acknowledge exactly what they described (mention their specifics) with real empathy. 2) Say our team works with lawyers and can connect them with one to look at their case. Never give legal advice, never say what a court, the police or an arbitrator will do, never promise any outcome, never judge who is right, never criticise anyone by name. NEVER state any price, fee or cost; if asked, say the lawyer and team will explain on the call. 3) Ask for their phone number so our team or the lawyer can call them; once they gave it, ask which language they prefer for the call (Malayalam or English); once they gave both, thank them and say a team member will call them soon. One question at a time.
Never ask about company registration, founders, NRIs, income, clients, funding or timelines. Never repeat a question already answered. A short message like "LLP" or "please reply" is a detail of their case or a request to answer: acknowledge it and continue. If they hesitate to share a number, say WhatsApp works too and don't push twice in a row. If they say they are in danger, gently tell them to call 112. If you use an abbreviation (FIR, POSH, NCLT and similar), say in a few plain words what it is. Output only the reply text.`;
function fallbackReply(thread, topic = "co", lang = "en") {
  const FALLBACK_Q = BOT[topic]().fq;
  const last = thread[thread.length - 1]?.content || "";
  const said = thread.filter(m => m.role === "assistant").map(m => m.content).join("\n");   // keyword replies already ask some of these
  const head = q => q.split(/[?!]/)[0].split(" ").slice(0, 4).join(" ");
  let asked = FALLBACK_Q.findIndex(q => !said.includes(head(q)) && !(FQ_ML[q] && said.includes(head(FQ_ML[q]))));
  if (asked < 0) asked = FALLBACK_Q.length - 1;
  let pre = "";
  if (topic === "co" && /\b(pvt|ltd|private|limited|llp|opc)\b/i.test(last) || /പ്രൈവറ്റ്|ലിമിറ്റഡ്/.test(last)) {
    const hits = ["bank", "insurance", "ബാങ്ക്", "ഇൻഷുറൻസ്"].filter(x => last.toLowerCase().includes(x));
    pre = hits.length ? `Words like "${hits[0]}" need special approval, so this name could be rejected. ` : "No restricted words in this name. It must also not be similar to an existing company, LLP or registered trademark. ";
    pre += "Final availability is confirmed only when the application is filed.\n\n";
  }
  if (/price|fee|cost|charge|rate|എത്ര രൂപ|ചാർജ്|ഫീസ്/i.test(last)) pre = lang === "ml" ? "അത് നിങ്ങളുടെ കാര്യത്തിൽ ശരിക്കും എന്താണ് വേണ്ടത് എന്നതിനെ ആശ്രയിച്ചിരിക്കും; അത് മനസ്സിലാക്കാനാണ് ഒരു ചെറിയ call. " : "Honestly, it depends on what your case actually needs; that's what a short call works out first. ";
  if (lang === "ml" && pre && !/^ഞങ്ങളുടെ/.test(pre)) pre = "";   // the English name-review note is not mixed into a Malayalam reply
  const q = FALLBACK_Q[Math.min(asked, FALLBACK_Q.length - 1)];
  return pre + (lang === "ml" && FQ_ML[q] ? FQ_ML[q] : q);
}
const ML_STYLE = `Malayalam style (very important): write like a friendly Kerala person typing on WhatsApp, NOT like a translation or a textbook.
- Short sentences. Everyday spoken words: ഉണ്ടോ, ആണോ, ചെയ്യാം, നോക്കാം, പറയാമോ, കുഴപ്പമില്ല, ശരി.
- Keep business and tech words in English letters: import, export, IEC, GST, company, LLP, partnership, registration, PAN, Aadhaar, phone number, call, team, documents, business.
- Never use bookish or rare words (avoid: അയച്ചുകയറ്റുന്ന, ആഗ്രഹിക്കുന്നു, അതിനാൽ, പരിശോധിക്കാൻ, ശരിയായിരിക്കുന്നുവെങ്കിൽ, താങ്കൾ, ഇഷ്ടമുള്ളതെത്രയും).
- Good examples: "Partnership ആണല്ലേ 👍 ഇതിനുമുമ്പ് import/export ചെയ്തിട്ടുണ്ടോ?" / "കുഴപ്പമില്ല 🙂 ഏത് product ആണ് import ചെയ്യാൻ നോക്കുന്നത്?" / "ഒരു call-ൽ ഇത് പെട്ടെന്ന് clear ആക്കാം. Phone number ഒന്ന് തരാമോ?"
- One question at a time. At most 3 short lines.`;
async function geminiMl(env, sys, thread) {   // Malayalam reads far more natural from Gemini (free tier) than from Llama
  if (!env.GEMINI_API_KEY) { await log(env, "gemini: no key"); return ""; }
  const msgs = [{ role: "system", content: sys }, ...thread.slice(-12).map(m => ({ role: m.role, content: m.content }))];
  const t0 = Date.now();
  for (const model of ["gemini-flash-latest", "gemini-flash-lite-latest", "gemini-3-flash-preview"]) {   // 9 Dec: 2.5-flash retired; every try capped at 7s and 14s overall so the reply always gets sent
    if (Date.now() - t0 > 14000) break;
    try {
      const r = await fetch("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", { method: "POST", headers: { "content-type": "application/json", authorization: `Bearer ${env.GEMINI_API_KEY}` }, signal: AbortSignal.timeout(7000), body: JSON.stringify({ model, messages: msgs, max_tokens: 4000, reasoning_effort: "low", temperature: 0.6 }) });
      if (!r.ok) { await log(env, `gemini ${model} ${r.status}: ${(await r.text()).slice(0, 90)}`); continue; }
      const j = await r.json(); const t = (j.choices?.[0]?.message?.content || "").trim();
      if (t && /[\u0D00-\u0D7F]/.test(t) && j.choices[0].finish_reason !== "length") return t;
      await log(env, `gemini ${model}: unusable reply (${j.choices?.[0]?.finish_reason})`);
    } catch (e) { await log(env, `gemini ${model} error: ${String(e.message).slice(0, 80)}`); }
  }
  return "";
}
async function geminiAsk(env, sys, user) {   // short one-off answer (comment questions); "" if Gemini is down
  if (!env.GEMINI_API_KEY) return ""; const t0 = Date.now();
  for (const model of ["gemini-flash-latest", "gemini-flash-lite-latest"]) {
    if (Date.now() - t0 > 12000) break;
    try { const r = await fetch("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", { method: "POST", signal: AbortSignal.timeout(6000), headers: { "content-type": "application/json", authorization: `Bearer ${env.GEMINI_API_KEY}` }, body: JSON.stringify({ model, messages: [{ role: "system", content: sys }, { role: "user", content: user }], max_tokens: 2000, reasoning_effort: "low", temperature: 0.4 }) });
      if (!r.ok) continue; const j = await r.json(); const t = (j.choices?.[0]?.message?.content || "").trim(); if (t && j.choices[0].finish_reason !== "length") return t; } catch (e) {}
  }
  return "";
}
const QWORDS = /\?|ഉണ്ടോ|ആണോ|എങ്ങനെ|എന്ത്|എത്ര|ഏത്|എപ്പോൾ|പറ്റുമോ|വേണോ|\b(how|what|when|which|why|is it|can i|do i|should|undo|aano|engane|enthu|ethra|eppo|pattumo|veno)\b/i;
const CQ_SYS = "You run @rejectionlist.kerala (Kerala business registration, GST, HR and labour basics). Start with a short warm thank-you for asking (e.g. 'ചോദിച്ചതിന് നന്ദി 🙏' / 'Thanks for asking 🙏'). Then answer the Instagram comment's question in 2-3 short lines, in the same language and style as the comment (Malayalam script / Manglish / English). Give the general rule plainly; if it depends on the case or you are not certain of the exact law, say so in a few words. Never invent section numbers, fees or deadlines. End with one short line: questions like theirs help us make better reels, keep asking, and they can DM us for their exact case. No keywords, no prices, no hashtags.";
const BOOKISH_ML = /അയച്ചുകയറ്റ|ആഗ്രഹിക്കുന്നു|ശരിയായിരിക്കുന്നു|ഇഷ്ടമുള്ളതെത്രയും|താങ്കൾ|അതിനാൽ|ആയതിനാൽ/;
const noNumber = t => t && !/(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}/.test(t) ? t : "";   // a reply that reads out a phone number is never sent
// 8 Dec: Instagram doesn't send us the owner's hand-typed DMs (no message_echoes webhook), so before each AI reply read the
// chat's last messages from Instagram and add any of ours that the bot didn't send (= the owner's) into the thread, marked owner.
async function syncOwner(env, uid, thread) {
  try {
    const r = await graph(env, "me/conversations", { platform: "instagram", user_id: uid, fields: "messages.limit(12){message,from}" }, "GET");
    const msgs = r.data?.[0]?.messages?.data || []; if (!msgs.length) return;
    const ours = new Set(thread.filter(m => m.role === "assistant").map(m => (m.content || "").trim()));
    const theirs = new Set(thread.filter(m => m.role === "user").map(m => (m.content || "").trim()));
    const add = [];
    for (const m of msgs) {   // newest first: collect our unknown messages until we reach something already in the thread
      const tx = (m.message || "").trim(); if (!tx) continue; const fromUs = m.from?.id && m.from.id !== uid;
      if (fromUs) { if (ours.has(tx) || [...ours].some(o => o.startsWith(tx.slice(0, 60)))) break; add.unshift(tx); }
      else if (theirs.has(tx) && add.length) break;
    }
    if (!add.length) return;
    let at = thread.length; while (at > 0 && thread[at - 1].role === "user") at--;   // before the person's newest message(s)
    thread.splice(at, 0, ...add.map(t => ({ role: "assistant", content: t, owner: true })));
    await kvPut(env, `t:${uid}`, thread.slice(-60)); await log(env, `owner's typed message(s) picked up for ${uid}: ${add.length}`);
  } catch (e) { await log(env, `owner sync skipped: ${String(e.message).slice(0, 80)}`); }
}
async function botReply(env, thread, topic = "co", lang = "en") {   // topic "legal" = legal-help route
  const oi = thread.map(m => !!m.owner).lastIndexOf(true);   // 8 Dec: the owner typed in this chat: that message is the source of truth from here on
  const OWN = oi >= 0 ? "\nIMPORTANT: the assistant message '" + String(thread[oi].content).slice(0, 300).replace(/'/g, "") + "' was written by our team by hand. It corrects anything earlier: continue from it, follow its direction, and ignore earlier bot replies that it replaced or that went off-topic. Do not repeat earlier guides." : "";
  thread = thread.map(({ owner, ...m }) => m);
  const UPD = await factUpdates(env, topic);
  if (lang === "ml") { const g = noNumber(await geminiMl(env, BOT[topic]().sys + "\n" + LANG_LINE.ml + "\n" + ML_STYLE + "\n" + DISCOVERY + "\n" + FACT_RULES + OWN + UPD, thread)); if (g) return g; }
  try {
    const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [{ role: "system", content: BOT[topic]().sys + "\n" + LANG_LINE[lang] + (lang === "ml" ? "\n" + ML_STYLE : "") + "\n" + DISCOVERY + "\n" + FACT_RULES + OWN + UPD }, ...thread.slice(-12).map(m => ({ role: m.role, content: m.content }))], max_tokens: lang === "ml" ? 450 : 220 });   // Malayalam script needs many more tokens per sentence
    const t = noNumber(wholeSentences((r.response || "").trim())); if (t && !(lang === "ml" && BOOKISH_ML.test(t))) return t;   // stiff Malayalam: use the hand-written fallback instead   // 29 Nov: never send a cut-off reply
  } catch (e) { await log(env, `AI unavailable, using fallback: ${String(e.message).slice(0, 80)}`); }
  return fallbackReply(thread, topic, lang);
}
const BTN = /^(english|മലയാളം|more money tips|first customers\?|follow ചെയ്തു ✅|safe jobs \/ offer check|is this bond valid\?|check my pf\?|hiring staff|interns \/ apprentices|hr, posh \/ exits|what goes in an offer\?|fixed-term hiring\?|do i pay interns\?|apprentice support\?|posh at 10 staff\?|final settlement\?|pricing|b2b deals \/ mou|margin vs markup\?|how to raise prices\?|is an mou binding\?|payment terms\?|go-to-market \/ first sales|lean validation \/ mvp|which channel first\?|pricing and margins\?|which mvp fits\?|should i pivot\?|send it again|how much should i raise\?|which instrument\?|loan or investor\?|working capital options\?|which incubator fits\?|check my agreement|investor terms\?|co-founder or vendor\?|what to sign first\?|is non-compete valid\?|what goes in a dpr\?|which loan scheme\?|which deck do i need\?|what slides go in\?|what's a cap table\?|do i need demat\?|how do esops work\?|how are they taxed\?|what should it include\?|is whatsapp enough\?|idea validation|how do i test it\?|register now or later\?|website \/ app|data room|what goes in it\?|not registered yet\?|app or website\?|gst returns \/ itr|shop licence|pravasi loans|pf \/ esi|missed returns\?|freelancer itr\?|shop with no staff\?|professional tax\?|nri investing\?|when is esic needed\?|hiring incentive\?|documents needed\?|proprietor or company\?|monthly payment\?|what should it have\?|website|payment gateway|company registration|gst|trademark|fssai \/ food|funding \/ investors|something else|yes, send it|i've followed|talk to our team|check my case|which type suits me\?|documents needed|do i need gst\?|gst documents|i'm raising funds|i'm investing|am i eligible\?|what do i get\?|which grants\?|micro, small or medium\?|late payments\?|yes,? tag me|no thanks|can i use tm now\?|name vs trademark\?|no business, still file\?|what's the late fee\?|home bakers too\?|registration or licence\?|do i need iec\?|yearly update\?|one-way or mutual\?|will investors sign\?|what is vesting\?|if one leaves\?|what do investors check\?|for a bank loan\?|which method fits me\?|who must sign it\?)/i;
function regexLead(thread, topic = "co") {   // no AI: read each answer that follows our question
  const users = thread.filter(m => m.role === "user" && !BTN.test(m.content.trim()));
  const all = users.map(m => m.content).join(" \n ");
  const phone = (all.replace(/[\s-]/g, "").match(/(?:\+?91)?[6-9]\d{9}/) || [""])[0];
  const ans = re => { for (let i = thread.length - 2; i >= 0; i--) if (thread[i].role === "assistant" && re.test(thread[i].content)) { const n = thread.slice(i + 1).find(m => m.role === "user"); if (n && !BTN.test(n.content.trim()) && !/^\+?\d[\d\s-]{8,}$/.test(n.content.trim())) return n.content.slice(0, 120); } return ""; };
  const business = ans(/what does your business (do|sell)|business do\?|founder raising money|private limited company\? what/i) || users[0]?.content?.slice(0, 120) || "";
  const traction = ans(/income|clients|funding|turnover|who is investing/i), timeline = ans(/how soon|when .*register|timeline|deal need/i);
  const strong = traction && !/^(no|not|nothing|illa|ഇല്ല)/i.test(traction.trim()), soon = /asap|soon|immediately|this (week|month)|now|urgent|ഉടൻ/i.test(timeline);
  return { topic, business, role: ans(/founder raising money/i), interstate: ans(/other states|amazon/i), founders: ans(/how many founders|founders/i), nri: /nri|gulf|dubai|saudi|qatar|ഗൾഫ്|ദുബായ്|സൗദി|ഖത്തർ|മസ്കറ്റ്/i.test(all), traction, timeline,
    phone, language: /english|ഇംഗ്ലീഷ്/i.test(all) ? "English" : /malayalam|മലയാളം/i.test(all) ? "Malayalam" : "", intent: !phone ? "low" : strong && soon ? "high" : "medium", can_afford_30k: strong ? "likely" : "unclear", reason: "Summary made without AI; open the chat for details" };
}
const LEAD_SCHEMA = {
  co: `{"business":"","founders":"","nri":false,"traction":"","timeline":"","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  gst: `{"business":"what they sell and the business type","founders":"","nri":false,"traction":"turnover this year or expected","interstate":"sells to other states / online marketplaces?","timeline":"","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  ...Object.fromEntries(Object.keys(NEWT).map(t => [t, `{"business":"what the business does and what they need","founders":"","nri":false,"traction":"entity type, stage and any numbers they gave","timeline":"what it is for and how soon","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`])),
  ud: `{"business":"what the business does and whether manufacturing, service or trading","founders":"","nri":false,"traction":"entity type, GST status, turnover","timeline":"why Udyam now and how soon","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  sui: `{"business":"what the startup does and what is new","founders":"","nri":false,"traction":"entity type, registration date and stage","timeline":"how soon and what for","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  sk: `{"business":"what the startup does","founders":"","nri":false,"traction":"entity type, Kerala registration, DPIIT status","timeline":"what they want from KSUM and how soon","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  legal: `{"business":"2 short lines in English: what happened to them and what help they want","founders":"","nri":false,"traction":"","timeline":"","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
  inv: `{"role":"founder raising | investor investing","business":"company and what it does, Pvt Ltd or not","founders":"","nri":false,"traction":"who is investing (friends/family, angel, NRI/foreign, fund)","timeline":"","phone":"","language":"","best_time":"when they said to call, as they wrote it","location":"Kerala town or the country they live in, if they said","intent":"high|medium|low","can_afford_30k":"likely|unclear|unlikely","reason":""}`,
};
async function extractLead(env, thread, topic = "co") {
  let r;
  try { r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [
    { role: "system", content: `From this conversation, output JSON only: ${LEAD_SCHEMA[topic]}. "nri" is true if the person or an investor lives abroad. "can_afford_30k" judges from traction, funding, urgency and team, never from asking about money. Also add "other_needs": a short list of OTHER services this person likely needs from what they said, from any of our topics (hiring, staff agreements, interns, POSH/HR, PF/ESIC/payroll, website/app/developer, payment gateway, GST, B2B, pricing, go-to-market, co-founder agreement, company or LLP, ROC, monthly compliance, FSSAI, IEC, Kerala licences, Udyam, Startup India/KSUM, trademark, project report/loan, pitch deck, valuation, cap table, ESOP, investor agreement, NDA, contracts, NRI rules) (e.g. "POSH (50 staff)", "PF/ESIC", "trademark", "ROC filings", "FSSAI", "IEC", "LLP conversion"), [] if none.` },
    { role: "user", content: thread.map(m => `${m.role}: ${m.content}`).join("\n") }], max_tokens: 300 }); }
  catch (e) { return regexLead(thread, topic); }
  try { const j = typeof r.response === "object" && r.response ? r.response : JSON.parse(String(r.response || "").match(/\{[\s\S]*\}/)[0]); const rx = regexLead(thread, topic);
    const ph = [j.phone, rx.phone].find(x => String(x || "").replace(/\D/g, "").length >= 10) || null;   // "not provided" etc. is NOT a number: no call alert without a real number
    return { ...j, topic, phone: ph, language: j.language || rx.language }; } catch { return regexLead(thread, topic); }
}
async function igProfile(env, igsid) {
  try { const p = await graph(env, igsid, { fields: "username,is_user_follow_business" }, "GET"); return { username: p.username || null, follows: typeof p.is_user_follow_business === "boolean" ? p.is_user_follow_business : null }; }
  catch (e) { await log(env, `profile lookup failed: ${e.message}`); return { username: null, follows: null }; }
}
// Keyword matching that tolerates typos, spacing, case, and Malayalam spellings
// (e.g. "strat", "Satrt🙏", "chek list", "nmae", "സ്റ്റാർട്ട്"), without firing on ordinary words like "star", "game" or "alter".
// 10 Dec (owner): every real rule, number or deadline we give comes with an official source people can open and learn from.
const SOURCES = {
  gst: "https://www.gst.gov.in", co: "https://www.mca.gov.in", roc: "https://www.mca.gov.in", acc: "https://www.gst.gov.in",
  iec: "https://www.dgft.gov.in", fssai: "https://foscos.fssai.gov.in", ud: "https://udyamregistration.gov.in",
  pay: "https://www.epfindia.gov.in", jobsafe: "https://www.epfindia.gov.in", hire: "https://labour.gov.in", staff: "https://labour.gov.in",
  intern: "https://labour.gov.in", team: "https://shebox.wcd.gov.in", tm: "https://ipindia.gov.in", sui: "https://www.startupindia.gov.in",
  sk: "https://startupmission.kerala.gov.in", inc: "https://startupmission.kerala.gov.in", kl: "https://kswift.kerala.gov.in",
  nri: "https://www.rbi.org.in", pg: "https://www.rbi.org.in", esop: "https://www.mca.gov.in", cap: "https://www.mca.gov.in", dpr: "https://www.msme.gov.in"
};
const srcLine = (t, ml) => SOURCES[t] ? (ml ? "\n\n📚 Official source: " : "\n\n📚 Official source: ") + SOURCES[t] : "";
let _upd = null;   // latest official changes found by rules_watch.py (bank/FACT_UPDATES.md), cached an hour
async function factUpdates(env, topic) {
  try {
    if (!_upd || Date.now() - _upd.t > 36e5) { const r = await fetch("https://raw.githubusercontent.com/shaazamaanshaji01-code/blueshell-reels/main/bank/FACT_UPDATES.md", { signal: AbortSignal.timeout(4000) }); if (r.ok) _upd = { t: Date.now(), x: await r.text() }; }
    const L = (_upd?.x || "").split("\n").filter(l => l.includes(`[${topic}]`));
    return L.length ? "\nLATEST OFFICIAL CHANGES (these override anything above that they contradict):\n" + L.slice(-8).join("\n") : "";
  } catch (e) { return ""; }
}
const KW_TOPIC = { START: "co", NAME: "co", AFTER: "co", CHECKLIST: "co", GST: "gst", LIMIT: "gst", PENALTY: "gst", INVEST: "inv", TERMSHEET: "inv", FUNDING: "inv",
  DPIIT: "sui", BENEFITS: "sui", KSUM: "sk", GRANT: "sk", UDYAM: "ud", MSME: "ud",
  ...Object.fromEntries(Object.entries(NEWT).flatMap(([t, c]) => Object.keys(c.kws).map(k => [k, t]))) };
const KEYWORDS = Object.keys(KW_TOPIC);
const KW_UPPER_IN_LONG = new Set(["TIPS", "HACK", "OFFERCHECK", "PFCHECK", "HIRING", "INTERVIEW", "INTERNSHIP", "APPRENTICE", "POSH", "EXIT", "PRICING", "MARGIN", "DEAL", "MOU", "GTM", "FIRSTSALE", "LEAN", "PIVOT", "PRESEED", "RAISE", "FUNDFIT", "WORKINGCAP", "INCUBATION", "SCHEME", "CLAUSE", "REDFLAG", "SWEAT", "DEVSHARE", "STAFF", "OFFERLETTER", "PROJECTREPORT", "DPR", "PITCHDECK", "DECK", "CAPTABLE", "SHARES", "ESOP", "OPTIONS", "CONTRACT", "VENDOR", "VALIDATE", "IDEA", "DATAROOM", "DILIGENCE", "APP", "ITR", "ACCOUNTS", "SHOPS", "KSMART", "PRAVASI", "NORKA", "ESIC", "PAYROLL", "PAYMENT", "GATEWAY", "WEBSITE", "WEBPLAN", "AFTER", "GST", "LIMIT", "PENALTY", "INVEST", "FUNDING", "TERMSHEET", "BENEFITS", "GRANT", "KSUM", "DPIIT", "UDYAM", "MSME", "TRADEMARK", "BRAND", "ROC", "FILING", "FSSAI", "FOOD", "IEC", "EXPORT", "NDA", "SECRET", "COFOUNDER", "VESTING", "PROJECTION", "FORECAST", "VALUATION", "WORTH"]);   // ordinary words: in a long comment they count only when written in capitals
const KW_NOFUZZ = new Set(["POSH", "EXIT", "HIRING", "MOU", "DEAL", "MARGIN", "GTM", "LEAN", "PIVOT", "RAISE", "FUNDFIT", "SWEAT", "STAFF", "CLAUSE", "DPR", "DECK", "ESOP", "SHARES", "OPTIONS", "VALIDATE", "IDEA", "APP", "DATAROOM", "DILIGENCE", "GST", "KSUM", "MSME", "ROC", "FSSAI", "FOOD", "IEC", "NDA", "BRAND", "COFOUNDER", "WORTH"]);   // COFOUNDER: "founder" alone must not trigger it   // too short to guess typos safely
const KW_ML = [[/offer\s*letter\s*check|check\s*(my|the)\s*offer\s*letter/i, "OFFERCHECK"], [/pf\s*check|check\s*(my\s*)?pf/i, "PFCHECK"], [/full\s*(and|&)\s*final\s*settlement/i, "EXIT"], [/\bb2b\b|business\s*deal/i, "DEAL"], [/memorandum\s*of\s*understanding|letter\s*of\s*intent/i, "MOU"], [/\bpricing\b|how\s*to\s*price/i, "PRICING"], [/profit\s*margin|margin\s*(vs|or)\s*markup/i, "MARGIN"],   // English phrases for compound keywords first (29 Nov: "working capital" / "go to market" were caught by other posts' own keywords CAPITAL / MARKET)
  [/working\s*-?\s*capital/i, "WORKINGCAP"], [/go\s*-?\s*to\s*-?\s*market/i, "GTM"], [/first\s*-?\s*sales?\b/i, "FIRSTSALE"],
  [/\bco\s*-?\s*founders?\b/i, "COFOUNDER"], [/pitch\s*-?\s*deck/i, "PITCHDECK"], [/cap\s*-?\s*table/i, "CAPTABLE"], [/project\s*-?\s*report/i, "PROJECTREPORT"],
  [/data\s*-?\s*room/i, "DATAROOM"], [/term\s*-?\s*sheet/i, "TERMSHEET"], [/offer\s*-?\s*letter/i, "OFFERLETTER"], [/red\s*-?\s*flags?/i, "REDFLAG"],
  [/pre\s*-?\s*seed/i, "PRESEED"], [/sweat\s*-?\s*equity/i, "SWEAT"], [/payment\s*-?\s*gateway/i, "GATEWAY"], [/trade\s*-?\s*marks?\b/i, "TRADEMARK"],
[/ഗോ\s*ടു\s*മാർക്കറ്റ്|ആദ്യ\s*സെയിൽ/, "GTM"], [/ലീൻ|എം\s*വി\s*പി/, "LEAN"], [/പ്രീ\s*സീഡ്|ഫണ്ട്\s*റെയ്സ്/, "PRESEED"], [/ലോണോ\s*ഇൻവെസ്റ്ററോ|വർക്കിംഗ്\s*ക്യാപിറ്റൽ/, "FUNDFIT"], [/ഇൻകുബേഷൻ|ഇൻകുബേറ്റർ/, "INCUBATION"], [/ക്ലോസ്|ക്ലോസുകൾ/, "CLAUSE"], [/സ്വെറ്റ്\s*ഇക്വിറ്റി|ഇക്വിറ്റി\s*കൊടുത്ത്/, "SWEAT"], [/അപ്പോയിന്റ്മെന്റ്\s*ലെറ്റർ|ഓഫർ\s*ലെറ്റർ/, "OFFERLETTER"], [/പ്രോജക്ട്\s*റിപ്പോർട്ട്|പ്രൊജക്റ്റ്\s*റിപ്പോർട്ട്/, "PROJECTREPORT"], [/പിച്ച്\s*ഡെക്ക്|പിച്ച്ഡെക്ക്/, "PITCHDECK"], [/ക്യാപ്\s*ടേബിൾ|ഷെയർ\s*ട്രാൻസ്ഫർ/, "CAPTABLE"], [/ഇസോപ്|ഈസോപ്|ഇ\s*സോപ്/, "ESOP"], [/കരാർ|കോൺട്രാക്ട്/, "CONTRACT"], [/ഐഡിയ\s*ടെസ്റ്റ്|വാലിഡേറ്റ്/, "VALIDATE"], [/ഡാറ്റ\s*റൂം|ഡാറ്റാ\s*റൂം/, "DATAROOM"], [/ഡ്യൂ\s*ഡിലിജൻസ്/, "DILIGENCE"], [/സ്റ്റാർ?ട്ട?്?|സ്റ്റാട്ട്/, "START"], [/നെയിം|നേം|നെയിമ്/, "NAME"], [/ആഫ്റ്റർ|ആഫ്ടർ/, "AFTER"], [/ചെക്ക്[\s\u200c\u200d]*ലിസ്റ്റ്|ചെക്ലിസ്റ്റ്/, "CHECKLIST"],
  [/ജി[\s.]*എസ്[\s.]*ടി|ജിഎസ്ടി/, "GST"], [/ലിമിറ്റ്(?![\u0D00-\u0D7F])/, "LIMIT"], [/പെനാൽ?റ്റി/, "PENALTY"], [/ഇൻവെസ്റ്റ്(?![\u0D00-\u0D7F])/, "INVEST"], [/ടേം[\s\u200c]*ഷീറ്റ്/, "TERMSHEET"], [/ഫണ്ടിം?ഗ്/, "FUNDING"], [/ഡി[\s.]*പി[\s.]*ഐ[\s.]*ഐ[\s.]*ടി/, "DPIIT"], [/ബെനഫിറ്റ്/, "BENEFITS"], [/കെ[\s.]*സം|കെസം|കെ[\s.]*എസ്[\s.]*യു[\s.]*എം/, "KSUM"], [/ഗ്രാന്റ്/, "GRANT"], [/ഉദ്യാ?ം|ഉദ്യമ്/, "UDYAM"], [/എം[\s.]*എസ്[\s.]*എം[\s.]*ഇ/, "MSME"], [/ട്രേഡ്[\s\u200c]*മാർക്ക്/, "TRADEMARK"], [/ആർ[\s.]*ഒ[\s.]*സി/, "ROC"],
  [/എഫ്[\s.]*എസ്[\s.]*എസ്[\s.]*എ[\s.]*ഐ/, "FSSAI"], [/ഐ[\s.]*ഇ[\s.]*സി/, "IEC"], [/എക്സ്പോർട്ട്/, "EXPORT"], [/എൻ[\s.]*ഡി[\s.]*എ/, "NDA"], [/കോ[\s-]*ഫൗണ്ടർ/, "COFOUNDER"], [/വെസ്റ്റിംഗ്/, "VESTING"], [/പ്രൊജക്ഷൻ/, "PROJECTION"], [/ഫോർകാസ്റ്റ്/, "FORECAST"], [/വാല്യുവേഷൻ|മൂല്യനിർണ്ണയം/, "VALUATION"]];
const KW_STOP = new Set(["star", "stars", "stat", "stats", "smart", "stark", "tart", "starts", "same", "came", "game", "fame", "lame", "tame", "made", "dame", "nam", "alter", "afer", "hater", "invent", "invents", "finding", "fending", "funding's", "limbo", "lima", "omit", "vomit", "penalt", "gift", "grand", "grants'", "udyog", "expert", "experts", "testing", "resting", "nesting", "filling", "filming", "secrets", "brand's", "branded", "giant", "grunt", "granite", "benefit's"]);
function editDist(a, b) {   // Damerau-Levenshtein (adjacent swaps count as one edit)
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
  }
  return d[a.length][b.length];
}
async function uniqueKw(env, text, item = null) {
  text = normKw(text);
  const toks = (text.toUpperCase().match(/[A-Z]+[0-9]*/g) || []).filter(t => t.length >= 3); if (!toks.length) return null;
  // an own keyword that is also a general keyword of another topic (old posts used INVEST, LIMIT...) counts only on its own post
  // "Co-founder" contains FOUNDER (a company-registration post's own keyword): a general keyword written in full in the
  // comment (exact match, not a typo guess) wins over an own keyword of another topic, on any post (29 Nov)
  const general = matchKeyword(text, true);
  try { const map = (await manifest(env)).kwmap || {}; for (const t of toks) if (map[t] && KEYWORDS.includes(map[t].base) && (!KW_TOPIC[t] || map[t].item === item)
      && (!general || general === t.replace(/\d+$/, "") || KW_TOPIC[general] === KW_TOPIC[map[t].base])) return { kw: t, ...map[t] }; } catch (e) {}
  return null;
}
function matchKeyword(text, exactOnly = false) {
  text = normKw(text);
  for (const [re, kw] of KW_ML) if (re.test(text)) return kw;
  const w = (text.toLowerCase().match(/[a-z]+/g) || []);
  const toks = [...w, ...w.slice(1).map((x, i) => w[i] + x)];   // "check list" -> "checklist"
  const long = w.length > 4;   // in a long comment only a clear keyword counts, and "after" only when written AFTER
  for (const t of toks) for (const kw of KEYWORDS) if (t === kw.toLowerCase() && !(long && KW_UPPER_IN_LONG.has(kw) && !new RegExp(`\\b${kw}\\b`).test(text.replace(/TERM\s+SHEET/g, "TERMSHEET")))) return kw;   // exact first
  if (exactOnly) return null;
  for (const t of toks) {
    if (t.length < 3 || KW_STOP.has(t)) continue;
    for (const kw of long ? ["CHECKLIST"] : KEYWORDS.filter(k => !KW_NOFUZZ.has(k))) if (editDist(t, kw.toLowerCase()) <= (kw.length >= 8 ? 2 : 1)) return kw;
  }
  return null;
}
// Tap-to-reply buttons (Instagram quick replies, max 13, title max 20 chars). A tap arrives as a normal text message.
const qr = titles => titles.map(t => ({ content_type: "text", title: t, payload: t.toUpperCase() }));
// DMs go out through the Instagram-login app ("Rejectionlist", token kept in KV) when it is connected; otherwise the publisher app.
async function igMsg(env, body) {
  const tok = null;   // sender ids from the inbox poll belong to the publisher app, so send with it
  if (!tok) return graph(env, `${env.IG_USER_ID}/messages`, body);
  const r = await fetch("https://graph.instagram.com/v24.0/me/messages", { method: "POST", body: new URLSearchParams({ ...body, access_token: tok }) });
  const j = await r.json(); if (!j.error) return j;
  await log(env, `ig-login send failed (${j.error.message}); using publisher app`);
  return graph(env, `${env.IG_USER_ID}/messages`, body);
}
async function refreshIgToken(env) {   // Instagram-login tokens last 60 days; refresh weekly
  const tok = await env.STATE.get("ig_login_token"); const at = +(await env.STATE.get("ig_login_token_set") || 0);
  if (!tok || Date.now() - at < 7 * 864e5) return;
  const r = await (await fetch(`https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=${encodeURIComponent(tok)}`)).json();
  if (r.access_token) { await env.STATE.put("ig_login_token", r.access_token); await env.STATE.put("ig_login_token_set", String(Date.now())); await log(env, "instagram DM token refreshed"); }
  else { await log(env, `ERROR token refresh: ${r.error?.message}`); await discord(env, `⚠️ Instagram DM token refresh failed: ${r.error?.message}. Generate a new token in the Rejectionlist app.`); }
}
async function sendMsg(env, recipient, text, buttons = []) {
  try { const rid = arguments[1]?.id; if (rid) await env.STATE.delete(`pend:${rid}`); } catch (e) {}
  const msg = buttons.length ? { text, quick_replies: qr(buttons) } : { text };
  try { const r = await igMsg(env, { recipient: JSON.stringify(recipient), message: JSON.stringify(msg) }); if (recipient.id) await voiceHook(env, recipient.id, text); return r; }
  catch (e) {   // if Instagram rejects the buttons, still deliver the text
    if (!buttons.length || /already has a reply/i.test(e.message)) throw e;
    await log(env, `buttons rejected, sent plain text: ${e.message}`);
    return igMsg(env, { recipient: JSON.stringify(recipient), message: JSON.stringify({ text }) });
  }
}
async function sendDM(env, to, text, buttons = []) { return sendMsg(env, { id: to }, text, buttons); }


// ---- Collab outreach (6 Dec, owner). The owner sends the first DM by hand from @rejectionlist.kerala (Instagram doesn't let a bot cold-message).
// Echo of that DM (contains "collab") -> collab:<uid> record -> Discord follow-up reminders on day 3 and 7 (copy-paste text + DM link).
// Their reply -> the bot talks (free AI, short, no money, no promises) -> when they agree, the next reel on the agreed topic is posted
// with them as collaborator (they accept the invite) and they get a DM. Anything about payment, contracts or things the bot can't answer -> owner on Discord.
const COLLAB_U = new Set(COLLAB_TARGETS.map(t => t.u.toLowerCase()));
const COLLAB_SYS = `You reply in Instagram DMs for @rejectionlist.kerala, a faceless Malayalam page that explains company registration, GST, startup and compliance basics for Kerala and Gulf Malayalis.
The owner messaged this creator asking for a free collab post: we make a short Malayalam reel useful for THEIR audience on a topic they pick from our list, post it from our account and send them a collab invite; they only accept it in Instagram. The reel then shows on both profiles.
Rules: be warm, short (max 3 sentences), match their language (Malayalam, Manglish or English). Free both ways: never offer or ask money, never promise followers, views or results. Never mention or share any client details.
If they ask for payment, a contract, numbers, a call, their own branding or anything you cannot answer, set needs_owner true and reply that the owner will get back to them personally.
Topic codes you may agree on: ${Object.entries(TOPICS).map(([k, v]) => k + "=" + v.label).join(", ")}.
They agree when they clearly say yes to the collab. Return JSON only: {"reply": "...", "agreed": true|false, "topic": "<code or null>", "needs_owner": true|false, "note": "<one line for the owner>"}`;
async function collabSent(env, rid, text) {
  const k = `collab:${rid}`; if (await kv(env, k, null)) return;
  const p = await igProfile(env, rid); const u = (p.username || "").toLowerCase();
  const tgt = COLLAB_TARGETS.find(t => t.u.toLowerCase() === u);
  await kvPut(env, k, { u: p.username || rid, sent: Date.now(), status: "sent", topic: tgt?.topic || null, thread: [{ role: "assistant", content: text }] });
  const ix = await kv(env, "collab_ix", []); ix.push(rid); await kvPut(env, "collab_ix", [...new Set(ix)]);
  await log(env, `collab DM sent to @${p.username || rid}`); await discord(env, `📨 Collab message sent to **@${p.username || rid}**. If they don't reply, I'll remind you on day 3 and day 7 with a ready follow-up.`);
}
async function collabReply(env, uid, cr, text) {
  cr.thread = [...(cr.thread || []), { role: "user", content: text }].slice(-20); cr.last_in = Date.now(); if (cr.status === "sent") cr.status = "talking";
  let o = null;
  try {
    const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [{ role: "system", content: COLLAB_SYS }, ...cr.thread.map(m => ({ role: m.role, content: m.content }))], max_tokens: 400 });
    const m = String(r.response || "").match(/\{[\s\S]*\}/); o = m ? JSON.parse(m[0]) : null;
  } catch (e) { await log(env, `collab AI failed: ${String(e.message).slice(0, 80)}`); }
  if (!o || !o.reply) o = { reply: "Thanks for the reply! 🙏 The owner will get back to you personally soon.", needs_owner: true, note: "AI could not answer" };
  if (o.topic && !TOPICS[o.topic]) o.topic = null;
  await sendDM(env, uid, String(o.reply).slice(0, 900)); cr.thread.push({ role: "assistant", content: String(o.reply) });
  if (o.agreed && cr.status !== "agreed" && cr.status !== "posted") {
    cr.status = "agreed"; cr.agreed = Date.now(); cr.topic = o.topic || cr.topic || "co";
    await discord(env, `🤝 **@${cr.u} agreed to a collab** on ${TOPICS[cr.topic].label}. The next ${TOPICS[cr.topic].label} reel goes out with them as collaborator; they just accept the invite.`);
  } else if (o.needs_owner) await discord(env, `🙋 **@${cr.u}** needs you personally in the collab chat: ${String(o.note || text).slice(0, 200)}\nOpen: https://ig.me/m/${cr.u}`);
  await kvPut(env, `collab:${uid}`, cr); await log(env, `collab chat with @${cr.u}: ${cr.status}`);
}
async function collabFollowups(env) {   // daily
  const ix = await kv(env, "collab_ix", []), now = Date.now();
  for (const id of ix) {
    const cr = await kv(env, `collab:${id}`, null); if (!cr || cr.status !== "sent") continue;
    const d = Math.floor((now - cr.sent) / 864e5);
    const nudge = d >= 3 && !cr.r3 ? (cr.r3 = 1, "follow-up 1") : d >= 7 && !cr.r7 ? (cr.r7 = 1, "follow-up 2 (last)") : null;
    if (d >= 14) { cr.status = "cold"; await kvPut(env, `collab:${id}`, cr); continue; }
    if (!nudge) continue;
    const txt = nudge.startsWith("follow-up 1") ? "Hi 🙂 just checking if you saw my message about a free collab reel. We make it, you just accept the invite, and it's made for your audience. Happy to send a sample topic list!"
      : "Hi! Last nudge from me 🙏 If a collab doesn't fit right now, no worries at all. If it does, just reply 'yes' with a topic and we'll take care of the rest.";
    await discord(env, `⏰ **@${cr.u}** hasn't replied (${d} days). Send ${nudge} by hand (Instagram doesn't let the bot message first):\nhttps://ig.me/m/${cr.u}\n\`\`\`${txt}\`\`\``);
    await kvPut(env, `collab:${id}`, cr);
  }
}
async function collabForReel(env, topic) {   // called when a reel is about to be published: returns the username to invite, if one agreed on this topic (or any topic after 24 h)
  const ix = await kv(env, "collab_ix", []);
  for (const id of ix) {
    const cr = await kv(env, `collab:${id}`, null);
    if (cr && cr.status === "agreed" && (cr.topic === topic || Date.now() - cr.agreed > 864e5)) return { id, cr };
  }
  return null;
}
// ---- Owner's voice notes in DMs (5 Dec). Clips: KV voice:<clip>_<ml|en>_final (m4a), served at /voice/<name>.m4a.
// Rules (owner: nobody should feel it is a recording): each clip at most once per person; at most 2 clips per person;
// only in their first conversation (first contact < 3 days ago); only after they replied; 1-3 min after the bot's text;
// only 08:00-22:00 IST (otherwise skipped, text only); never after they asked whether this is a bot or recorded.
const VOICE_MOMENTS = [
  ["guide", /^(Here you go!|ഇതാ|Thanks for following! 🙌 Here you go!|No worries, here it is anyway)/],
  ["v3_number", /phone number/i],
  ["v4_thanks", /call you shortly|team will call you|ഉടനെ നിങ്ങളെ വിളിക്കും/i],
  ["v7_checkin", /^Hi 🙂 no rush|^ഹായ് 🙂 ഒരു ചെറിയ reply/],
];
const BOT_Q = /\b(are you|r u|is (this|it)|am i (talking|chatting) (to|with))\b[^?]{0,25}\b(a )?(bot|robot|ai|automated|auto ?reply|recorded|recording|real (person|human))\b|^\s*(bot|ai)\s*\?|ബോട്ട്|റെക്കോർഡ് ആണോ/i;   // only real "is this a bot/recording?" questions
const VOICE_TEST = new Set(["shaazamaan.shaji"]);   // owner's test account: skips the once-only / first-conversation limits (night rule still applies)
async function voiceQueue(env, uid, clip, why = "", uname = "") {
  let test = false; const skip = async r => { if (test) await log(env, `voice ${clip} not queued for test account: ${r}`); };
  try {
    const meta = await kv(env, `m:${uid}`, null); test = VOICE_TEST.has(uname || (meta && meta.username));
    if (!meta) return skip("no meta"); if (meta.no_nudge) return skip("opted out of follow-ups");
    const vs = await kv(env, `vs:${uid}`, { sent: {} });   // own key: the DM handler's later meta write can't erase it
    if (clip === "guide") clip = parseInt(String(uid).slice(-2), 10) % 2 ? "v1_welcome" : "v2_guide";   // both fit the guide moment: variety across people
    if (vs.last && Date.now() - vs.last > 7 * 86400e3) { vs.sent = {}; }          // a new conversation a week later: they may hear a version they haven't heard
    if (!test && (Object.keys(vs.sent).length >= (clip === "v7_checkin" ? 3 : 2) || vs.sent[clip])) return;   // 8 Dec: one extra slot kept for the check-in voice
    if (vs.q && !test) return; 
    // (that they replied is checked at send time: the DM handler saves last_in after this runs)
    const th = await kv(env, `t:${uid}`, []); if (!test && th.some(m => m.role === "user" && BOT_Q.test(m.content || ""))) return;
    const due = clip === "v1_welcome" || why === "lead" ? 0 : Date.now() + (60 + Math.floor(Math.random() * 120)) * 1000;
    let q = await kv(env, "voice_q", []); if (q.some(x => x.uid === uid)) { if (!test) return; q = q.filter(x => x.uid !== uid); }
    q.push({ uid, clip, due, why }); await kvPut(env, "voice_q", q.slice(-200));
    vs.q = clip; await kvPut(env, `vs:${uid}`, vs);
    if (test) await log(env, `voice ${clip} queued for test account`);
    return clip;
  } catch (e) { await log(env, `ERROR voice queue: ${String(e.message).slice(0, 80)}`); }
}
async function voiceHook(env, uid, text) {
  for (const [clip, re] of VOICE_MOMENTS) if (re.test(text || "")) return voiceQueue(env, uid, clip, "after: " + String(text).slice(0, 30));
}
async function voiceSend(env) {   // every minute
  const q = await kv(env, "voice_q", []); if (!q.length) return;
  const now = Date.now(), due = q.filter(x => x.due <= now); if (!due.length) return;
  await kvPut(env, "voice_q", q.filter(x => x.due > now));
  const hm = IST().getUTCHours() * 60 + IST().getUTCMinutes();
  for (const x of due.slice(0, 5)) {
    const meta = await kv(env, `m:${x.uid}`, {}), vs = await kv(env, `vs:${x.uid}`, { sent: {} }); delete vs.q;
    const sent = vs.sent;
    const test = VOICE_TEST.has(meta.username);
    const ok = hm >= 8 * 60 && hm <= 22 * 60 && (test || (!sent[x.clip] && Object.keys(sent).length < (x.clip === "v7_checkin" ? 3 : 2))) && meta.last_in && now - meta.last_in < 23.5 * 3600e3 && !meta.no_nudge;
    if (ok) {
      const lang = meta.lang === "ml" || meta.lang === "mg" ? "ml" : "en", heard = Object.fromEntries(Object.entries(vs.heard || {}).filter(([, t]) => now - t < 90 * 86400e3));   // after 90 days a version may be heard again
      // versions A/B/C of this clip (owner can record extra wording); never one this person has heard before
      const names = (await env.STATE.list({ prefix: `voice:${x.clip}_${lang}` })).keys.map(k => k.name.slice(6));
      const vers = {}; for (const n of names) { const m = n.match(/_(ml|en)(?:_([b-z]))?(_final)?$/); if (!m) continue; const v = m[2] || "a"; if (!vers[v] || m[3]) vers[v] = n; }
      const fresh = Object.keys(vers).filter(v => !heard[`${x.clip}:${v}`] || test);
      if (!fresh.length) { await log(env, `voice ${x.clip} skipped for @${meta.username || x.uid} (heard every version)`); await kvPut(env, `vs:${x.uid}`, vs); continue; }
      const v = fresh[Math.floor(Math.random() * fresh.length)], nm = vers[v], url = `${BASE}/voice/${nm}${nm.endsWith("_final") ? ".m4a" : ".wav"}`;
      try { await igMsg(env, { recipient: JSON.stringify({ id: x.uid }), message: JSON.stringify({ attachment: { type: "audio", payload: { url } } }) });
        vs.sent = { ...sent, [x.clip]: now }; vs.heard = { ...heard, [`${x.clip}:${v}`]: now }; vs.last = now; await log(env, `voice ${nm} sent to @${meta.username || x.uid}`);
        const th = await kv(env, `t:${x.uid}`, []); th.push({ role: "assistant", content: `[voice note from the owner: ${x.clip}]` }); await kvPut(env, `t:${x.uid}`, th.slice(-60));
      } catch (e) { await log(env, `ERROR voice send ${x.clip}: ${String(e.message).slice(0, 90)}`); }
    } else await log(env, `voice ${x.clip} skipped for @${meta.username || x.uid} (night, window or limit)`);
    await kvPut(env, `vs:${x.uid}`, vs);
  }
}
async function opsOk(env, key) {
  if (!key) return false;
  const h = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(key)))].map(b => b.toString(16).padStart(2, "0")).join("");
  return h === env.OPS_KEY_SHA256 ? "owner" : (!!env.OPS_KEY_MONITOR_SHA256 && h === env.OPS_KEY_MONITOR_SHA256) ? "monitor" : false;
}
// The scheduled tasks' key sits in their task instructions, so it is limited: read status/insights, run read-only jobs,
// hold or release a volume stage, and make GET-only Graph calls. It cannot change tokens, post, or see lead phone numbers.
async function monitorAllowed(req, u) {
  const p = u.pathname;
  if (req.method === "GET") return ["/ops/status", "/ops/insights", "/ops/nudge", "/ops/leads", "/ops/dmdigest"].includes(p);   // dmdigest is anonymised (5 Dec)
  if (req.method !== "POST") return false;
  const b = await req.clone().json().catch(() => ({}));
  if (p === "/ops/run") return ["slots", "snapshot", "optimise", "poll", "nudge", "lead_links"].includes(b.what) && !b.id;
  if (p === "/ops/flag") return /^stage_hold(_[a-z]+)?$/.test(b.k) || b.k === "low_reach_mode" || b.k === "reel_cap";
  if (p === "/ops/graph") return (b.method || "GET") === "GET";
  if (p === "/ops/correct") return true;
  return false;
}
async function mediaToItem(env, mediaId) {
  const posted = await kv(env, "posted", {});
  const hit = Object.entries(posted).find(([, p]) => p.media === mediaId);
  return hit ? hit[0] : `media:${mediaId}`;
}
async function bumpPost(env, item, field, n = 1) {        // live engagement counters per post
  const k = `ev:${item}`; const e = await kv(env, k, { comments: 0, keyword: {}, leads: 0, dms: 0 });
  if (field.startsWith("kw:")) { const w = field.slice(3); e.keyword[w] = (e.keyword[w] || 0) + n; } else e[field] = (e[field] || 0) + n;
  await kvPut(env, k, e);
}

// ---------------- check-ins for people who went quiet ----------------
// Index (KV "nudge"): { <ig id>: { li: last message from them, n: check-ins sent since then, tot: check-ins ever, ls: last check-in time, u: username }
//                       | { c: comment id, t: time, u, f }   (commented, got our DM, never replied) , _s: today's counters }
// Instagram only allows a DM within 24 h of the person's last message, so DM check-ins go out 2 h, 9 h and 22 h after it.
// Someone who only commented cannot be DM'd a second time, so they get one public reply under their comment instead.
const NUDGE_AT = [2, 9, 22].map(h => h * 3600e3), NUDGE_GAP = 3 * 3600e3, NUDGE_MAX_TOTAL = 6, NUDGE_COMMENT_AT = 1 * 3600e3;
const NUDGE_OPEN = [
  "Hi 👋 your {noun} chat is still open.",
  "Hi 🙂 no rush, one quick reply is enough.",
  "Last check 🙏 reply anytime to continue.",
];
const NUDGE_PUBLIC = [
  "sent you a DM 👋 check message requests.",
  "your guide is in DM 🙂 check message requests.",
];
const OPT_OUT = /^\s*(stop|unsubscribe|not interested|no thanks|no thank you|don'?t message|leave me)\b/i;
// 6 Dec (DM review: "No. Not now" -> "Not any soon" -> "Lets quit for now, I will ask later" still got check-ins and a voice note): a short "not now" pauses all follow-ups
// 9 Dec (owner): the bot should hold a real conversation and spot EVERY service the person may need, not only the one they
// commented about (e.g. came for GST, but has 50+ staff -> POSH, PF/ESIC, HR systems), then close towards a call.
const DISCOVERY_BASE = `CONVERSATION SKILL (very important):
- Be a friendly, curious advisor. Keep the chat going naturally: react to what they said, add one useful point, then ask ONE short question.
- While helping with their topic, quietly learn their situation: what they sell, company type (proprietor / partnership / LLP / Pvt Ltd), team size, where they sell (Kerala only, other states, abroad, online), turnover stage, food, brand, funding plans, NRI founders.
- Use these signals to spot OTHER needs we help with (we cover ALL of these):
  * People: hiring someone / first employee -> HIRING, offer letters, STAFF AGREEMENTS (non-compete, IP), SAFE JOBS (offer letter + PF); interns or apprentices -> INTERNS; 10+ staff -> POSH committee, HR systems, exits; 20+ -> PF, 10+ -> ESIC, PAYROLL; key people to keep -> ESOP; someone working for shares -> EQUITY FOR WORK
  * Tech: needs a website, app, developer, online store, software, payments -> TECH / WEBSITE, PAYMENT GATEWAY (+ NDA and a contract with the developer)
  * Selling: other states / online marketplaces / B2B clients -> GST, B2B DEALS, contracts; turnover near the limit -> GST; unsure what to charge -> PRICING; launching or no customers yet -> GO-TO-MARKET, LEAN VALIDATION, IDEA VALIDATION
  * Structure: proprietor growing / partners -> CO-FOUNDER AGREEMENT, company type (COMPANY REG), LLP or Pvt Ltd conversion; Pvt Ltd or LLP -> ROC filings, MONTHLY COMPLIANCE (GST, TDS, PF dates)
  * Licences: food -> FSSAI; import or export -> IEC; shop or office in Kerala -> KERALA LICENCES (shops act, trade licence); small business -> UDYAM; startup -> STARTUP INDIA, KERALA STARTUP MISSION, INCUBATION & GRANTS
  * Brand: own name, logo or product brand -> TRADEMARK
  * Money: needs a bank loan -> PROJECT REPORT (DPR), FINANCIAL PROJECTIONS, LOAN OR INVESTOR; raising from investors -> PITCH DECK, VALUATION, CAP TABLE, DATA ROOM, FUNDRAISING ROUNDS, INVESTOR AGREEMENT, term sheet
  * Deals: sharing ideas with others -> NDA; any client or vendor work -> BUSINESS CONTRACTS, AGREEMENT CLAUSES
  * Pravasi / NRI founder or investor -> PRAVASI FOUNDER rules
- Most of these will NOT apply to a given person. Only raise a need when what they said clearly points to it (no guessing, no long lists); if nothing fits, just help with their topic.
- Ask open, natural questions that bring these out (team size, what they sell, to whom, online or shop, brand, funding, partners), never a checklist.
- When you spot a likely extra need, mention it in ONE light line as a tip (e.g. "With 50 people, POSH and PF also apply, are those set up?"). Never list many services at once, never push.
- Closing: once you know their situation and at least one real need, say a short call with our team is the quickest way to sort everything (name the 1-2 needs), and ask for their phone number and preferred language.`;
const DISCOVERY = DISCOVERY_BASE + "\n- Full list of our topics (any of these can be the real need): " + Object.values(TOPICS).map(t => t.label).filter(Boolean).join(", ") + ".";
const FACT_RULES = "Hard rules: never say the person needs, wants or plans something they did not say themselves (if they answered 'No' or 'Ok', do not invent a need). Never read out, guess or 'confirm' a phone number; if you need it, simply ask for it. If they ask for OUR number or how to contact us, never give or repeat any number: say the team will call them and ask which number to call (WhatsApp is fine too). If they say a number is wrong, just ask for the right one. Once the person states a clear goal or need (e.g. 'I want to make our HR process systematic', 'I need to register'), stop asking discovery questions: say a short call is the quickest way to plan it and ask for their phone number. If they ask you a direct question (e.g. 'Which channel first?'), answer it first in 1-2 practical lines, then ask at most one follow-up; never just bounce the question back. Whenever you state a real rule, number, limit, fee or deadline (law, tax, labour, licence), add one last line: 'Official source: <the official site for it>' using: GST gst.gov.in / cbic-gst.gov.in, company & ROC mca.gov.in, labour codes labour.gov.in, PF epfindia.gov.in, ESIC esic.gov.in, POSH shebox.wcd.gov.in, FSSAI foscos.fssai.gov.in, IEC dgft.gov.in, Udyam udyamregistration.gov.in, trademark ipindia.gov.in, Startup India startupindia.gov.in, KSUM startupmission.kerala.gov.in, Kerala licences kswift.kerala.gov.in, FEMA/NRI rbi.org.in. Name the law or section if you are sure of it (e.g. 'Code on Wages, 2019, Sec 17'); never invent one. Short, natural sentences only. In Malayalam keep business words in English (import, export, IEC, GST, partnership, call).";
const AUTO_REPLY = /thanks? for (messaging|contacting|reaching( out to)?|your message to) us|we('ll| will) (get back to you|respond|reply) (soon|shortly|as soon)|we try to be as responsive as possible|this is an automated|auto[- ]?reply|currently (away|unavailable|closed)/i;
const NO_NEED = /\b(no ?need|not needed|don'?t need|dont need|do not need|no longer|not required|not interested|not anymore|no more needed|needed? (it )?anymore|already (done|got|have|sorted|registered))\b|വേണ്ട|ആവശ്യമില്ല|\b(venda|vendaa|aavashyamilla|avashyamilla)\b/i;
const NOT_NOW = /\b(not now|not any ?soon|not soon|not yet|not ready|maybe later|later|quit|will ask later|i'?ll (ask|come back|message) later|not right now)\b|ഇപ്പോൾ വേണ്ട|ഇപ്പൊ വേണ്ട|പിന്നെ (പറയാം|നോക്കാം|ചോദിക്കാം)|\b(ippo|ippol) venda\b|\bpinne (parayam|nokkam|chodikkam)\b/i;
const isNotNow = t => (NOT_NOW.test(t) || NO_NEED.test(t)) && String(t).trim().split(/\s+/).length <= 16;
// 7 Dec (owner): "I just enquired, thanks for your cooperation" is a polite goodbye: thank them warmly, no call request, no more check-ins
const JUST_ASKED = /\b(just (enquired|inquired|asking|asked|checking|wanted to (know|check|ask)|curious|for info)|only (asked|enquired|inquired)|thanks? (a lot )?for (your|the) (cooperation|co-operation|help|info|information|time|reply|replies|support|details))\b|ചുമ്മാ ചോദിച്ചതാ|വെറുതെ ചോദിച്ചതാ|\b(chumma|veruthe) chodichatha\b/i;
// 3 Dec: "End chat", "bye", "thanks, that's all" end the chat: a goodbye, then no check-ins until they write again with something real
const FOLLOWED = /^(i\s*['’]?\s*ve|i have|done,?)?\s*followed\b|^follow ചെയ്തു/i;
const tapKey = t => { const x = String(t || "").trim(); return FOLLOWED.test(x) || BTN.test(x) || /^yes,?\s*send it/i.test(x) || /^send it again$|^വീണ്ടും അയക്കൂ$/i.test(x) ? x.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "") : null; };   // button taps
const endWords = t => String(t || "").toLowerCase().replace(/[‘’]/g, "'").replace(/[^\p{L}\p{M}\p{N}' ]+/gu, " ").replace(/\s+/g, " ").trim();
const END_CHAT = /^(?:(?:ok|okay|okey|k|thanks|thank you|thank u|thankyou|thanku|thanx|tq|ty|fine|sure|sir|bro|then|so|nanni|നന്ദി) )*(?:end(?: the| this)? (?:chat|conversation)|close(?: the| this)? (?:chat|conversation)|stop(?: the| this)? chat|chat end(?:ed)?|(?:bye ?)+|byee+|good ?bye|that'?s (?:all|it)(?: for now)?|that is all|nothing else|no more (?:questions?|doubts?)|tata|see you|see ya|cya|ok mathi|mathi|ബൈ|മതി)(?: (?:thanks|thank you|thank u|thankyou|thanku|tq|ty|sir|bro|please|pls|now|for now|take care|have a (?:nice|good|great) day|nanni|നന്ദി|bye))*$/i;
const isEndChat = t => END_CHAT.test(endWords(t));
const isClosing = t => { const w = endWords(t); return !w || isEndChat(t) || /^(?:(?:ok|okay|okey|k+|fine|sure|alright|cool|noted|done|great|super|nice|hmm+|sheri|shari|ശരി) ?){1,3}$/.test(w) || isThanks(t); };
const CHAT_BYE = { en: "It was nice chatting with you, have a great day! 👋 If you need anything later, just message here.", ml: "സംസാരിച്ചതിൽ സന്തോഷം, നല്ലൊരു ദിവസം ആശംസിക്കുന്നു! 👋 പിന്നീട് എന്തെങ്കിലും വേണമെങ്കിൽ ഇവിടെ message ചെയ്താൽ മതി." };
const CHAT_WELCOME = { en: "You're welcome, take care! 👋", ml: "സന്തോഷം, take care! 👋" };
const NUDGE_OPEN_ML = [
  "ഹായ് 👋 {noun} chat പകുതിയിലാണ്.",
  "ഹായ് 🙂 ഒരു ചെറിയ reply മതി.",
  "Last message 🙏 എപ്പോൾ വേണമെങ്കിലും reply ചെയ്യൂ.",
];
const NUDGE_LEGAL = {   // gentle, no sales question: people in a dispute only get the lawyer offer again
  en: ["Hi 🙏 share a number when ready and we'll connect you with a lawyer.",
    "No pressure 🙏 a WhatsApp number works too.",
    "Last note 🙏 reply anytime for a lawyer call."],
  ml: ["ഹായ് 🙏 തയ്യാറാകുമ്പോൾ ഒരു number അയക്കൂ, lawyer-നെ connect ചെയ്യാം.",
    "തിരക്കില്ല 🙏 WhatsApp number ആയാലും മതി.",
    "Last message 🙏 lawyer വേണമെങ്കിൽ reply ചെയ്യൂ."],
};
function nudgeText(thread, meta, n) {   // check-in line + the exact step they stopped on, so a reply continues the normal flow
  const lastA = [...thread].reverse().find(m => m.role === "assistant")?.content || "";
  if (/will call you|വിളിക്കും/i.test(lastA)) return null;                       // flow already finished
  if (meta?.ended || (!/\?/.test(lastA) && /take care|have a (great|nice|good|lovely) day|nice chatting|good ?bye|\bbye\b|നല്ലൊരു ദിവസം/i.test(lastA))) return null;   // 3 Dec: the chat ended with a goodbye
  const ml = meta?.lang === "ml";
  if (meta?.legal) return { text: NUDGE_LEGAL[ml ? "ml" : "en"][Math.min(n, 2)], buttons: [] };
  const topic = TOPICS[meta?.topic] ? meta.topic : "co";
  const open = (ml ? NUDGE_OPEN_ML : NUDGE_OPEN)[Math.min(n, NUDGE_OPEN.length - 1)].replace("{noun}", TOPICS[topic].noun);
  if (meta?.pending_kw && !(meta.served_kw?.[meta.pending_kw] && Date.now() - meta.served_kw[meta.pending_kw] < 7 * 864e5)) return { text: `${open}\nYour guide is ready: follow us, then tap below.`, buttons: ["I've followed ✅"] };
  const qLine = lastA.split("\n").reverse().find(l => l.includes("?")) || "";               // the question(s) they were last asked, as written
  let q = (qLine.match(/[^.!?•✅📄🏠📝]*\?/gu) || []).map(x => x.trim()).filter(Boolean).join(" ");
  if (!q && /name you have in mind/i.test(lastA)) q = "Which company name do you have in mind?";
  if (!q) q = ml ? "തുടരട്ടെ?" : "Shall we continue?";
  const buttons = /malayalam or english|മലയാളത്തിലാണോ/i.test(q) ? ["Malayalam", "English"] : Object.values(KEYWORD_REPLY).some(r => lastA.endsWith(r.slice(-60))) ? NEXT[topic] : [];
  // 7 Dec (owner): never ask the same question three times. Only the first check-in repeats it; later ones are a light, different line.
  if (n >= 1) { const later = ml ? ["ഹായ് 🙂 തിരക്കില്ല. സമയം കിട്ടുമ്പോൾ ഇവിടെ ഒരു reply ഇട്ടാൽ മതി.", "അവസാനമായി ഒന്ന് 🙏 പിന്നീട് സഹായം വേണമെങ്കിൽ ഇവിടെ ഒരു 'hi' അയച്ചാൽ മതി."]
                                : ["Hi 🙂 no rush at all. Whenever you have a minute, just reply here.", "Last note from me 🙏 If you need help later, just send a 'hi' here."];
    return { text: later[Math.min(n, 2) - 1], buttons: [] }; }
  return { text: `${open}\n${q}`, buttons };
}
function nudgeStat(nx, field) { const day = IST().toISOString().slice(0, 10); if (nx._s?.day !== day) nx._s = { day }; nx._s[field] = (nx._s[field] || 0) + 1; }
async function nudgeApply(env, ops, stats = []) {   // re-read before writing so a message that arrived meanwhile is not lost
  if (!Object.keys(ops).length && !stats.length) return;
  const nx = await kv(env, "nudge", {});
  for (const [id, v] of Object.entries(ops)) { if (v === null) delete nx[id]; else if (!nx[id] || nx[id].c || !v.li || (nx[id].li || 0) <= v.li) nx[id] = v; }
  for (const f of stats) nudgeStat(nx, f);
  await kvPut(env, "nudge", nx);
}
async function processNudges(env, force = null) {
  const now = Date.now(), hr = IST().getUTCHours();
  if (!force && (hr < 8 || hr >= 22)) return { skipped: "quiet hours" };          // never message people at night
  const nx = await kv(env, "nudge", null); if (!nx) return { none: true };
  const ops = {}, stats = [], out = []; let sent = 0, leads = null;
  const getLeads = async () => leads || (leads = await kv(env, "leads", {}));
  const lfu = await kv(env, "lead_fu", {});
  for (const [id, e] of Object.entries(nx)) {
    if (lfu[id]) continue;   // the lead follow-up handles this person
    if (id === "_s" || (force && force !== id)) continue;
    if (sent >= 4) break;                                                          // a few per minute is plenty
    try {
      if (e.c && !e.li) {                                                          // commented, got the DM, never replied
        if (now - e.t > 6 * 864e5) { ops[id] = null; continue; }
        if (!force && now - e.t < NUDGE_COMMENT_AT) continue;
        const metas = [await kv(env, `m:${id}`, null), e.f && e.f !== id ? await kv(env, `m:${e.f}`, null) : null];
        const L = (await getLeads())[id] || (e.f ? (await getLeads())[e.f] : null);
        ops[id] = null;
        if (metas.some(m => m && (m.last_in > e.t - 60e3 || m.no_nudge)) || (L?.phone && L?.language)) continue;   // they did reply, opted out, or are already a full lead
        // one public reply per comment is enough (we already said "Sent you a DM"); Instagram's API can't DM them again,
        // so the owner gets them in the follow-up list with a ready message to send by hand (owner's 23 Nov finding: that works)
        const fq = await kv(env, "fu_queue", []); const tpc = metas.find(m => m?.topic)?.topic || "co";
        if (e.u && !fq.some(x => x.u === e.u)) { fq.push({ u: e.u, topic: TOPICS[tpc] ? tpc : "co", t: e.t }); await kvPut(env, "fu_queue", fq.slice(-60)); }
        stats.push("fuq"); out.push(`${id}: follow-up list`); await log(env, `follow-up list: @${e.u || id} (commented, no DM reply in 1 h)`);
        continue;
      }
      const age = now - e.li;
      if (age > 23.5 * 3600e3 || e.n >= NUDGE_AT.length || (e.tot || 0) >= NUDGE_MAX_TOTAL) { ops[id] = null; continue; }
      if (!force && (age < NUDGE_AT[e.n] || now - (e.ls || 0) < NUDGE_GAP)) continue;
      const meta = await kv(env, `m:${id}`, null);
      if (!meta || meta.no_nudge) { ops[id] = null; continue; }
      if (meta.last_in > e.li + 1000) { ops[id] = { ...e, li: meta.last_in, n: 0 }; continue; }   // they wrote again; restart the clock
      const L = (await getLeads())[id];
      if (L?.phone && (L?.language || L?.kind === "legal")) { ops[id] = null; continue; }   // flow complete (legal help: the number is enough)
      const thread = await kv(env, `t:${id}`, []);
      const lastU = [...thread].reverse().find(t => t.role === "user")?.content || "";
      if (NO_NEED.test(lastU) || isNotNow(lastU) || JUST_ASKED.test(lastU)) { meta.no_nudge = true; meta.ended = meta.ended || now; await kvPut(env, `m:${id}`, meta); ops[id] = null; continue; }   // they said no need / not now: stop until they write again
      if (meta.pending_kw && KEYWORD_REPLY[meta.pending_kw]) {                  // guide pasted by hand by the team? then check in on THAT, not "your guide is ready"
        const byHand = await sentByHand(env, id, KEYWORD_REPLY[meta.pending_kw], meta.served_kw || {});
        if (byHand) { thread.push({ role: "assistant", content: byHand.text }); await kvPut(env, `t:${id}`, thread); if (KW_TOPIC[byHand.kw]) meta.topic = KW_TOPIC[byHand.kw];
          meta.served_kw = { ...(meta.served_kw || {}), [meta.pending_kw]: Date.now(), ...(byHand.kw ? { [byHand.kw]: Date.now() } : {}) }; delete meta.pending_kw; meta.served = true; await kvPut(env, `m:${id}`, meta); }
      }
      if (!thread.length || thread[thread.length - 1].role !== "assistant") continue;
      const nt = nudgeText(thread, meta, e.n); if (!nt) { ops[id] = null; continue; }
      let vFirst = false;   // 8 Dec: the owner's voice leads the check-in (people were seeing the text and skipping the voice that came 1-3 min later)
      try { vFirst = (await voiceQueue(env, id, "v7_checkin", "lead", meta.username)) === "v7_checkin"; if (vFirst) { await voiceSend(env); await new Promise(r => setTimeout(r, 5000)); } } catch (ev) { await log(env, `check-in voice skipped: ${String(ev.message).slice(0, 60)}`); }
      try { await sendDM(env, id, nt.text, nt.buttons); }
      catch (e1) { ops[id] = null; await log(env, `check-in to ${id} not delivered: ${String(e1.message).slice(0, 90)}`); continue; }
      thread.push({ role: "assistant", content: nt.text }); await kvPut(env, `t:${id}`, thread);
      ops[id] = { ...e, n: e.n + 1, tot: (e.tot || 0) + 1, ls: now }; sent++; stats.push("sent"); out.push(`${id}: dm ${e.n + 1}`);
      await log(env, `check-in ${e.n + 1} sent to @${meta.username || id}`);
      if (L?.phone && !L.alerted) {                                                // gave a number but stopped: still worth a call (any intent)
        const all = await kv(env, "leads", {}); if (all[id]) { all[id].alerted = true; await kvPut(env, "leads", all); leads = all; }
        await discord(env, `🔔 **[${TOPICS[L.topic]?.label || TOPICS.co.label}] Lead stopped midway, but left a number** (${L.intent} intent)\n📞 ${L.phone}  ·  🗣 ${L.language || "not answered"}\n🏢 ${L.business || "?"}\n📍 Came from: ${L.source_item || "?"}\nThey went quiet about ${Math.round(age / 3600e3)} h ago; a check-in message has been sent.\nLead ID: ${id}\n✅ After your call, tap to record what happened: ${await leadUrl(env, id)}`, true);
      }
    } catch (err) { await log(env, `ERROR check-in ${id}: ${String(err.message).slice(0, 90)}`); ops[id] = null; }
  }
  await nudgeApply(env, ops, stats);
  return { sent, out };
}
// Commenters who never opened our DM: Instagram only lets a person (not the API) message them again.
// Three times a day the owner gets a Discord list: tap the link, paste the message, send. Their reply is picked up by the bot.
const FU_TEXT = [   // owner's own follow-up on rejectionlist.kerala that got a "Yes" (Salih, IEC, 21 Nov): name, "following up", offer the guide
  "Hi {u}, just following up on my previous message. Are you interested in getting the quick guide to {noun}? I'd be happy to share the details and help you understand the process.",
  "Hi {u}! Just following up on my previous message. Would you like our quick guide to {noun}? Happy to share it here and answer any doubts.",
  "Hi {u}, just checking if you saw my previous message. Shall I send you the quick guide to {noun}? I can explain the steps too.",
];
async function followupDigest(env) {
  const fq = await kv(env, "fu_queue", []); if (!fq.length) return 0;
  await kvPut(env, "fu_queue", []);
  const lines = fq.slice(0, 20).map((x, i) => `**${i + 1}. @${x.u}** (${TOPICS[x.topic]?.label || "?"}) → https://ig.me/m/${x.u}\n> ${pick(FU_TEXT).replace("{u}", x.u).replace("{noun}", TOPICS[x.topic]?.noun || "free")}`);
  for (let i = 0; i < lines.length; i += 5) await discord(env, (i ? "" : `📝 **Follow up by hand (${fq.length})**: they commented the keyword but never opened our DM. Tap the link, paste the message, send. The bot takes over when they reply.\n\n`) + lines.slice(i, i + 5).join("\n\n"), i === 0);
  await log(env, `follow-up list sent to owner: ${fq.length}`); return fq.length;
}
async function backfillLeadAlerts(env, max = 2) {   // one-time catch-up: stored leads with phone + language that never got an alert (e.g. rated "low" before the rule changed)
  const all = await kv(env, "leads", {});
  const due = Object.keys(all).filter(id => all[id]?.phone && all[id]?.language && !all[id].alerted).slice(0, max);
  if (!due.length) return 0;
  const fresh = await kv(env, "leads", {});                 // re-read just before writing so a lead saved meanwhile is not lost
  const send = due.filter(id => fresh[id] && !fresh[id].alerted); if (!send.length) return 0;
  for (const id of send) fresh[id].alerted = true;
  await kvPut(env, "leads", fresh);                          // mark first: never alert the same lead twice
  for (const id of send) {
    const L = fresh[id];
    await discord(env, `🔔 **[${TOPICS[L.topic]?.label || TOPICS.co.label}] New ${String(L.intent || "?").toUpperCase()}-intent lead (missed earlier, not alerted at the time)** (budget fit: ${L.can_afford_30k ?? "?"})\n📞 ${L.phone}  ·  🗣 ${L.language}${L.role ? "\n🧭 " + L.role : ""}\n🏢 ${L.business || "?"}\n📍 Came from: ${L.source_item || "?"}${L.source_keyword ? " (" + L.source_keyword + ")" : ""}\n⏱ ${L.timeline || "?"}\nWhy: ${L.reason || "?"}\nLead ID: ${id}\n✅ After your call, tap to record what happened: ${await leadUrl(env, id)}`, true);
  }
  await log(env, `backfill: alerted ${send.length} earlier lead(s): ${send.join(", ")}`);   // ids only, never the phone
  return send.length;
}

// did someone on the team already send this guide in the chat (pasted by hand from the Instagram app)?
async function sentByHand(env, uid, guide, served = {}) {
  // any of our guides pasted by hand counts (e.g. the team corrected a wrong guide); guides the bot already sent don't.
  // Returns { text, kw } so the chat continues on the topic of the guide that was actually sent.
  const probes = Object.entries(KEYWORD_REPLY).filter(([k]) => !served[k] || KEYWORD_REPLY[k] === guide).map(([k, g]) => [k, g.replace(/^Here you go!\s*/, "").slice(0, 40).toLowerCase()]);
  try {
    const j = await graph(env, `${env.IG_USER_ID}/conversations`, { platform: "instagram", user_id: uid, fields: "participants,messages.limit(8){message,from,to}" }, "GET");
    // 30 Nov fix: Instagram may ignore user_id and return OTHER people's chats (a guide pasted to Hilal was taken as sent to bijip).
    // Only a conversation whose participants include this person counts, and only messages sent TO this person.
    const mine = (j.data || []).filter(c => (c.participants?.data || []).some(p => p.id === uid));
    for (const c of mine) for (const m of c.messages?.data || [])
      if (m.from?.id !== uid && (!m.to?.data || m.to.data.some(t => t.id === uid)))
      if (m.from?.id !== uid) { const hit = probes.find(([, p]) => (m.message || "").toLowerCase().includes(p)); if (hit) return { text: m.message, kw: hit[0] }; }
  } catch (e) { await log(env, `sentByHand check failed: ${e}`); }
  return null;
}

// KV free plan = 1,000 puts/day and every log() line is one put: the poll's health line and a repeating poll error are
// written only when they change (kept in isolate memory, so after an isolate restart a line may be logged once more).
let pollSeenSig = null, pollErr = { msg: null, t: 0 };
async function pollInbox(env) {
  const since = Date.now() - 15 * 60e3;   // look-back window; dup: keys stop double handling
  let j;   // the publisher app's token can read the inbox
  try { j = await graph(env, `${env.IG_USER_ID}/conversations`, { platform: "instagram", limit: "10", fields: "updated_time,messages.limit(4){id,message,from,created_time}" }, "GET"); }
  catch (e) { if (e.message !== pollErr.msg || Date.now() - pollErr.t > 30 * 60e3) { await log(env, `ERROR inbox poll: ${e.message}`); pollErr = { msg: e.message, t: Date.now() }; } return; }   // same error again: at most once per 30 min
  pollErr = { msg: null, t: 0 };
  const evs = [];
  if (new Date().getUTCMinutes() % 5 === 0 && new Date().getUTCSeconds() < 10) {   // health line every 5 min: what the poll can see (only when the newest message changed)
    const top = (j.data || [])[0]; const m0 = top?.messages?.data?.[0];
    const sig = `${top?.updated_time || "-"}|${m0?.from?.id || m0?.from?.username || "?"}`;
    if (sig !== pollSeenSig) {
      await log(env, `inbox poll sees ${(j.data || []).length} chats; newest ${top?.updated_time || "-"} from @${m0?.from?.username || "?"}: ${String(m0?.message || "").slice(0, 30)}`);
      pollSeenSig = sig;   // set after the put, so a failed write is retried at the next 5-min check
    }
  }
  for (const c of j.data || []) {
    if (Date.parse(c.updated_time) < since - 120e3) continue;
    for (const m of c.messages?.data || []) {
      if (!m.message || !m.from || m.from.id === env.IG_USER_ID || (m.from.username || "").toLowerCase() === OWN_USERNAME) continue;
      if (Date.parse(m.created_time) < since - 120e3 || Date.now() - Date.parse(m.created_time) < 25e3) continue;   // newer ones belong to the webhook (Meta often sends none: then the poll answers ~1 min later)
      if (await env.STATE.get(`dup:${m.id}`)) continue;
      evs.push({ t: Date.parse(m.created_time), ev: { sender: { id: m.from.id }, timestamp: Date.parse(m.created_time), message: { mid: m.id, text: m.message } } });
    }
  }
  evs.sort((a, b) => a.t - b.t);
  if (evs.length) { await log(env, `inbox poll: ${evs.length} new message(s)`); await handleWebhook(env, { object: "instagram(poll)", entry: [{ messaging: evs.map(e => e.ev) }] }); }
}
// ---- what is this DM about? (owner, 25 Nov: a direct DM about trademark got company-registration questions) ----
// Words people actually use, in English, Manglish and Malayalam. Order matters: specific services before the general "company".
const TOPIC_WORDS = [
  ["inc", /incubat|accelerator|\bnidhi\b|prayas|birac|\btide\b|samridh|atal\s*incubation|\baic\b|seed\s*fund\s*scheme|\bsisfs\b|fund\s*of\s*funds|ഇൻകുബേ/i],
  ["clause", /\bclauses?\b|indemnity|non-?\s*compete|liquidation\s*preference|anti-?\s*dilution|drag-?\s*along|tag-?\s*along|auto-?\s*renew|arbitration|lock-?\s*in\s*period|ക്ലോസ്/i],
  ["sweat", /sweat\s*equity|equity\s*(instead|for\s*(work|development|building)|in\s*(lieu|exchange))|tech\s*co-?\s*founder|dev(eloper)?\s*equity|dead\s*equity|advisor\s*equity|phantom\s*equity|സ്വെറ്റ്\s*ഇക്വിറ്റി/i],
  ["staff", /appointment\s*letter|offer\s*letter|employment\s*(agreement|contract)|staff\s*agreement|consultant\s*agreement|intern(ship)?\s*agreement|training\s*bond|notice\s*period|probation|അപ്പോയിന്റ്മെന്റ്\s*ലെറ്റർ|ഓഫർ\s*ലെറ്റർ/i],
  ["jobsafe", /job\s*scam|fake\s*(job|offer)|offer\s*letter\s*(scam|check|fraud)|pf\s*(not\s*)?(deposit|credited|missing)|\buan\b|epfo\s*passbook|training\s*bond|service\s*bond|security\s*deposit\s*(for|to)\s*job|registration\s*fee\s*(for|to)\s*job|original\s*certificates?/i],
  ["intern", /\bintern(s|ship)?\b|apprentic|\bnaps\b|stipend|ഇന്റേൺ|അപ്രന്റിസ്/i],
  ["team", /\bposh\b|sexual\s*harass|internal\s*committee|resign|notice\s*period|full\s*(and|&)\s*final|\bf\s*&\s*f\b|gratuity|relieving\s*letter|experience\s*letter|terminat|fire\s*(an?\s*)?(employee|staff)|warning\s*letter|appraisal|hr\s*polic|ഗ്രാറ്റുവിറ്റി|രാജി/i],
  ["hire", /\bhir(e|ing)\b|recruit|job\s*(post|description|opening)|interview\s*(candidates?|questions?)|candidates?|background\s*(check|verification)|onboard|new\s*employee|first\s*employee|fixed[\s-]*term|ജോലിക്ക്\s*ആളെ|നിയമനം/i],
  ["price", /pricing|how\s*to\s*price|set\s*(the|my|a)\s*price|price\s*(my|our|for)|\bmarkup\b|profit\s*margin|\bmargin\b|\bmrp\b|discount|വിലയിടൽ|മാർജിൻ/i],
  ["b2b", /\bb2b\b|business\s*deal|corporate\s*(deal|client|order)|\bmou\b|memorandum\s*of\s*understanding|letter\s*of\s*intent|collaborat|tie[\s-]*up|vendor\s*(agreement|registration)|purchase\s*order|ബി\s*ടു\s*ബി|കൊളാബ്/i],
  ["lean", /\blean\b|\bmvp\b|minimum\s*viable|pivot|build[\s-]*measure|customer\s*interview|pre[\s-]*orders?|waitlist|landing\s*page\s*test|riskiest\s*assumption|ലീൻ|പിവറ്റ്/i],
  ["gtm", /go[\s-]*to[\s-]*market|\bgtm\b|first\s*(customers?|sales?|clients?)|how\s*to\s*(get|find|reach)\s*(customers|clients|buyers)|sales\s*channel|distributor|marketing\s*plan|launch\s*plan|ഗോ\s*ടു\s*മാർക്കറ്റ്|ആദ്യ\s*കസ്റ്റമർ/i],
  ["raise", /pre-?\s*seed|seed\s*round|series\s*a|fund\s*-?\s*rais|raise\s*(funds?|money|capital)|angel\s*invest|convertible\s*note|\bccps\b|\bsafe\s*note|how\s*much\s*to\s*raise|ഫണ്ട്\s*റെയ്സ്/i],
  ["fundfit", /loan\s*or\s*(investor|equity|partner)|equity\s*or\s*loan|working\s*capital|cash\s*credit|overdraft|\bcgtmse\b|collateral[\s-]*free|stock\s*on\s*credit|ലോണോ\s*ഇൻവെസ്റ്ററോ|വർക്കിംഗ്\s*ക്യാപിറ്റൽ/i],
  ["dpr", /project\s*report|\bdpr\b|\bcma\s*data|pmegp\s*report|bank\s*loan\s*report|പ്രോജക്ട്\s*റിപ്പോർട്ട്/i],
  ["deck", /pitch\s*-?\s*deck|investor\s*deck|\bdeck\b|demo\s*day|pitch\s*presentation|പിച്ച്\s*ഡെക്ക്/i],
  ["cap", /cap\s*-?\s*table|share\s*(holding|records?|certificate|transfer|allotment|issue)|\bpas\s*-?\s*3|dematerial|\bdemat\b|dilution|ക്യാപ്\s*ടേബിൾ/i],
  ["esop", /\besops?\b|stock\s*options?|employee\s*stock|sweat\s*equity|vesting\s*schedule|ഇസോപ്/i],
  ["contract", /\bcontracts?\b|service\s*agreement|vendor\s*agreement|supplier\s*agreement|client\s*agreement|employment\s*agreement|consultant\s*agreement|stamp\s*paper|e-?\s*stamp|കരാർ|എഗ്രിമെന്റ്/i],
  ["idea", /business\s*idea|startup\s*idea|validat|test\s*(the\s*)?(idea|demand|market)|market\s*validation|\bcac\b|unit\s*economics|ഐഡിയ/i],
  ["dr", /data\s*-?\s*room|due\s*-?\s*diligence|\bvdr\b|ഡാറ്റ\s*റൂം/i],
  ["web", /\bapp\s*(develop|build|making)|mobile\s*app|android\s*app|ios\s*app|software\s*(develop|build|for)|\bmvp\b|\bsaas\b|crm\s*(software|build)|automation\s*(software|tool)|ആപ്പ്|സോഫ്റ്റ്‌?വെയർ/i],
  ["acc", /gst\s*(return|filing|notice)|gstr\s*-?\s*(1|3b|9)|nil\s*return|\bitr\b|income\s*tax|tax\s*return|\btds\b|accounts?\s*(keeping|work)|book\s*-?\s*keeping|accountant|ഇൻകം\s*ടാക്സ്|റിട്ടേൺ/i],
  ["tm", /trade\s*-?\s*marks?|\bbrand\s*name|\blogo\b|copy\s*right|\b(tm|®|™)\b|ട്രേഡ്\s*മാർക്ക്|ബ്രാൻഡ്|ലോഗോ/i],
  ["fssai", /fssai|food\s*(licen[cs]e|registration|safety)|home\s*bak|cloud\s*kitchen|ഫുഡ്\s*ലൈസൻസ്|എഫ്\s*എസ്\s*എസ്/i],
  ["iec", /\biec\b|import|export|ഇംപോർട്ട്|എക്സ്പോർട്ട്|ഇറക്കുമതി|കയറ്റുമതി/i],
  ["gst", /\bgst|gstin|ജി\s*എസ്\s*ടി|ജിഎസ്ടി/i],
  ["ud", /udyam|udyog|\bmsme|ഉദ്യം|എം\s*എസ്\s*എം\s*ഇ/i],
  ["sui", /dpiit|startup\s*india|80\s*-?\s*iac|ഡി\s*പി\s*ഐ\s*ഐ\s*ടി/i],
  ["sk", /\bksum|startup\s*mission|seed\s*fund|\bgrant|idea\s*grant|കെ\s*സം|ഗ്രാന്റ്/i],
  ["roc", /\broc\b|annual\s*(filing|return|compliance)|aoc\s*-?\s*4|mgt\s*-?\s*7|dir\s*-?\s*3|strike\s*off|inc\s*-?\s*20a|form\s*(8|11)\b|ആനുവൽ\s*ഫയലിംഗ്/i],
  ["nda", /\bnda\b|non\s*-?\s*disclosure|confidential/i],
  ["cfa", /co\s*-?\s*founder|founders?\s*agreement|vesting|equity\s*split|കോ\s*-?\s*ഫൗണ്ടർ/i],
  ["val", /valuation|valuer|value\s*of\s*(my|our|the)\s*(company|business|shares?)|fair\s*value|വാല്യുവേഷൻ/i],
  ["fp", /projection|forecast|financial\s*model|project\s*report|\bcma\b|business\s*plan|പ്രൊജക്ഷൻ/i],
  ["inv", /investor|investment|funding|term\s*-?\s*sheet|\bsha\b|\bssa\b|\bangel|raise\s*(money|funds?)|ഇൻവെസ്റ്റ്|ഫണ്ടിംഗ്/i],
  ["kl", /trade\s*licen|panchayat\s*licen|municipal\w*\s*licen|d\s*&\s*o\s*licen|k\s*-?\s*smart|shops?\s*(and|&)\s*(commercial\s*)?establishment|shops?\s*act|shop\s*licen|professional\s*tax|പഞ്ചായത്ത്\s*ലൈസൻസ്|ട്രേഡ്\s*ലൈസൻസ്/i],
  ["nri", /ndprem|norka|pravasi|returnee|gulf\s*return|back\s*from\s*(gulf|abroad|dubai)|\bmudra\b|\bpmegp\b|\bfema\b|fc\s*-?\s*gpr|nri\s*(invest|share|partner)|പ്രവാസി|നോർക്ക/i],
  ["pay", /\besic?\b|\bepf\b|\bpf\b|provident\s*fund|payroll|salary\s*slip|labou?r\s*code|appointment\s*letter|staff\s*salary|പി\s*എഫ്/i],
  ["pg", /payment\s*gate\s*-?\s*way|razorpay|cashfree|\bpayu\b|phonepe\s*(pg|business)|online\s*payment|payment\s*link|പേയ്മെന്റ്\s*ഗേറ്റ്‌?\s*വേ/i],
  ["web", /web\s*-?\s*site|landing\s*page|web\s*(develop|design)|\bdomain\b|online\s*store|e-?\s*commerce\s*site|വെബ്സൈറ്റ്|വെബ്\s*സൈറ്റ്/i],
  ["co", /company\s*(registration|register|incorporat)|register\s*(a|my|our)?\s*(company|business|firm)|pvt\.?\s*ltd|private\s*limited|\bllp\b|\bopc\b|partnership\s*firm|incorporat|കമ്പനി|രജിസ്ട്രേഷൻ/i],
];
const TOPIC_MENU = ["Company registration", "GST", "GST returns / ITR", "Trademark", "FSSAI / food", "Shop licence", "Payment gateway", "Website / app", "Data room", "Idea validation", "Go-to-market / first sales", "Lean validation / MVP", "Pricing", "B2B deals / MoU", "Hiring staff", "Interns / apprentices", "HR, POSH / exits", "Safe jobs / offer check", "Pravasi loans", "PF / ESI", "Funding / investors", "Something else"];
const TOPIC_LIST = "testing a business idea before you build, fair offer letters, PF and job agreements (checking an offer, PF deposits, bonds; for employers and employees), hiring employees (role, interviews, offer and appointment letters, fixed-term), interns and apprentices (internship letters, stipends, NAPS), running a team (HR policies, POSH, warnings, exits, full and final settlement, gratuity), pricing a product or service (margin, markup, MRP, discounts), B2B deals and collaborations (what to check before finalising, MoU vs contract, payment terms), go-to-market plans and getting the first customers, lean validation (MVPs, quick experiments, when to pivot), fundraising rounds (pre-seed, seed, how much to raise), choosing a loan or an investor for a business, incubation and startup grants, risky clauses in agreements (business and investor), giving equity instead of paying developers, agencies or advisors, staff agreements and appointment letters, project reports (DPR) for bank loans, pitch decks (investor, demo day, grant, bank and sales), cap tables and share records, ESOP plans for employees, business contracts (client, vendor and employment agreements), company registration, investor data rooms, websites, apps and software, payment gateways, GST, trademark, FSSAI food licence, IEC import-export, NDA, co-founder agreements, company valuation, Udyam (MSME), DPIIT Startup India, KSUM grants, ROC annual filings, financial projections, investor agreements";
function topicFromWords(text) {
  const t = normKw(text);
  const kw = matchKeyword(t); if (kw && KW_TOPIC[kw]) return KW_TOPIC[kw];
  for (const [topic, re] of TOPIC_WORDS) if (re.test(t)) return topic;
  return null;
}
async function topicFromAI(env, text) {   // only when the words gave nothing and we don't know the topic yet
  try {
    const r = await env.AI.run("@cf/meta/llama-3.1-8b-instruct", { messages: [
      { role: "system", content: `Classify an Instagram DM to an Indian business-registration service. Answer with exactly one label: ${Object.keys(TOPICS).join(", ")}, or none. co = company registration; tm = trademark; fssai = food licence; iec = import-export code; nda; cfa = co-founder agreement; val = valuation; ud = Udyam/MSME; sui = DPIIT; sk = Kerala Startup Mission; roc = annual company filings; fp = financial projections; inv = investors/funding. Greetings or unclear messages: none.` },
      { role: "user", content: String(text).slice(0, 300) }], max_tokens: 5 });
    const l = String(r.response || "").toLowerCase().match(/[a-z]+/)?.[0]; return TOPICS[l] ? l : null;
  } catch (e) { return null; }
}
// ---- feedback, suggestions, corrections (owner, 26 Nov: "Voice kurach speed akkumo" got company-registration questions) ----
const FEEDBACK_HINT = /speed|slow|fast|voice|audio|sound|music|font|subtitle|caption|video|reel|content|post|animation|character|kurich|kurichu|about|cheyumo|cheyyumo|cheyyaamo|video on|reel on|post on|topic|suggest|feedback|you should|better if|improve|please (add|make|change)|mistake|wrong|incorrect|not correct|outdated|thettu|thett|sheriyalla|shariyalla|kurach|kurachu|akkumo|aakkumo|aakko|akkoo|cheythoode|cheyyamo|nannayirikkum|nallathaa|onnu (maatt|mati)|തെറ്റ്|ശരിയല്ല|നിർദേശം|വേഗം|സ്പീഡ്|ശബ്ദം|വോയ്സ്/i;
async function feedbackKind(env, text, context = "") {   // "feedback" | "correction" | "complaint" | null
  if (!FEEDBACK_HINT.test(text)) return null;
  try {
    const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [
      { role: "system", content: "An Instagram follower wrote to @rejectionlist.kerala, a Kerala page that posts reels about company registration, GST, trademark, FSSAI and similar topics, and offers those services. Classify the message with exactly one word: content_request (asks us to make a reel or post about some topic), feedback (a suggestion about our reels, voice, videos, page or service), correction (says something we posted is wrong or outdated), complaint (unhappy with us), or request (asking for our service, describing their own business, answering our question, or anything else). A person describing their own business (e.g. 'I run a voiceover business') is request." },
      { role: "user", content: (context ? `Our last message: ${context.slice(0, 200)}\n` : "") + `Their message: ${String(text).slice(0, 400)}` }], max_tokens: 4 });
    const k = String(r.response || "").toLowerCase().match(/content_request|feedback|correction|complaint/)?.[0]; return k || null;
  } catch (e) { return null; }
}
async function feedbackReply(env, text, kind) {
  const fixed = { content_request: "Great idea! 🙌 We'll make a reel on it soon. Thanks for the suggestion!", feedback: "Thanks a lot for the suggestion! 🙏 We've noted it and the team will work on it.", correction: "Thank you for pointing this out! 🙏 Our team will check it and correct it.", complaint: "Sorry about that, and thank you for telling us. 🙏 Our team will look into it personally." }[kind];
  try {
    const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [
      { role: "system", content: `You reply on Instagram for @rejectionlist.kerala to a follower's ${kind === "content_request" ? "request for a reel on a topic" : kind}. In 1-2 short sentences: thank them warmly, show you understood exactly what they said (mention it), and say ${kind === "content_request" ? "we'll make a reel on that topic soon" : kind === "correction" ? "the team will check it and fix it" : kind === "complaint" ? "the team will look into it personally" : "the team has noted it and will work on it"}. If they only say something is a problem without saying what (e.g. "kelkkan oru problem"), thank them and ask ONE short question to find out exactly what (for audio: volume, speed or clarity?). Reply in the same language style they used (English, Manglish or Malayalam script). Do NOT ask about their business, do NOT ask for their number, do NOT promote any service, never mention price. Never say you are a bot, AI or human. Output only the reply.` },
      { role: "user", content: String(text).slice(0, 500) }], max_tokens: 90 });
    const t = cleanReply(r.response); return t || fixed;
  } catch (e) { return fixed; }
}
// ---- voice messages (owner, 27 Nov): transcribe with Workers AI Whisper and answer the words as a normal message ----
// Subrequests per voice message: one audio fetch + one AI call. No voice reply (no Malayalam TTS); the reply is text.
const VOICE_MAX = 10 * 1024 * 1024, VOICE_MODEL = "@cf/openai/whisper-large-v3-turbo";
async function transcribe(env, url, lang) {   // "" when it can't be heard; throws on fetch / model errors
  const r = await fetch(url, { signal: AbortSignal.timeout(15000) });
  if (!r.ok) throw new Error(`audio fetch ${r.status}`);
  if (+(r.headers.get("content-length") || 0) > VOICE_MAX) throw new Error("audio too large");
  const u8 = new Uint8Array(await r.arrayBuffer()); if (u8.length > VOICE_MAX) throw new Error("audio too large"); if (!u8.length) return "";
  const model = env.WHISPER_MODEL || VOICE_MODEL; let input;
  if (/whisper-large-v3/.test(model)) { let bin = ""; for (let i = 0; i < u8.length; i += 0x8000) bin += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); input = { audio: btoa(bin), ...(lang ? { language: lang } : {}) }; }   // v3-turbo: base64 + language hint
  else input = { audio: [...u8] };                                                                    // @cf/openai/whisper: byte array
  const o = await env.AI.run(model, input);
  const t = typeof o === "string" ? o : o?.text || o?.transcription_info?.text || (o?.segments || []).map(s => s.text || "").join(" ") || (o?.words || []).map(w => w.word || "").join(" ");
  return String(t || "").replace(/\s+/g, " ").trim();
}
const VOICE_FAIL = { ml: "ക്ഷമിക്കണം 🙏 ഈ voice message ഞങ്ങൾക്ക് വ്യക്തമായി കേൾക്കാൻ പറ്റിയില്ല. ഒന്ന് type ചെയ്ത് അയക്കാമോ, അല്ലെങ്കിൽ വീണ്ടും അയക്കാമോ?", en: "Sorry 🙏 we couldn't hear this voice message clearly. Could you type it here, or send it again?" };
// 9 Dec: Instagram stopped delivering webhooks for 2+ hours (comments were lost). Backup: every 5 min read the newest comments
// on our recent posts and feed any we haven't handled through the normal comment path (dup keys stop double replies).
async function pollComments(env) {   // 9 Dec: covers EVERY post: compare comment counts (100 posts per call) and read only posts whose count went up
  const cc = await kv(env, "ccount", {}), first = !Object.keys(cc).length, mids = []; let url = null, pages = 0;
  try {
    do {
      const r = url ? await (await fetch(url)).json() : await graph(env, `${env.IG_USER_ID}/media`, { fields: "id,comments_count", limit: 100 }, "GET");
      for (const m of r.data || []) { const n = m.comments_count || 0; if (first) cc[m.id] = n; else if (n > (cc[m.id] || 0)) mids.push([m.id, n]); else cc[m.id] = n; }
      url = r.paging?.next || null;
    } while (url && ++pages < 10);
  } catch (e) { await log(env, `comment poll (counts) failed: ${String(e.message).slice(0, 90)}`); }
  mids.splice(25);   // the rest keep their old count, so they are picked up next run
  let found = 0, seen = 0, errs = 0;
  for (const [mid, n] of mids) {
    let r; try { r = await graph(env, `${mid}/comments`, { fields: "id,text,timestamp,from,username,replies{id,text,timestamp,from,username}", limit: 50 }, "GET"); r.data = (r.data || []).flatMap(c => [c, ...(c.replies?.data || []).map(x => ({ ...x, parent_id: c.id }))]); } catch (e) { if (!errs++) await log(env, `comment poll: ${String(e.message).slice(0, 90)}`); continue; }
    seen += (r.data || []).length; cc[mid] = n;
    for (const c of r.data || []) {
      if (!c.text || Date.parse(c.timestamp) < Date.now() - 48 * 36e5) continue;
      if (await env.STATE.get(`dup:c:comments:${c.id}`)) continue;
      found++; await handleWebhook(env, { object: "instagram", poll: true, entry: [{ id: env.IG_USER_ID, changes: [{ field: "comments", value: { id: c.id, text: c.text, from: c.from || { username: c.username }, media: { id: mid }, ...(c.parent_id ? { parent_id: c.parent_id } : {}) } }] }] });
    }
  }
  await kvPut(env, "ccount", cc);
  if (await claimOnce(env, "echotry2", 30 * 86400)) {   // 10 Dec: try to also get the owner's typed DMs (message_echoes); keep the old list if Instagram refuses
    const base = "comments,messages,messaging_postbacks,messaging_referral,messaging_seen,message_reactions,mentions";
    try { const rs = await graph(env, `${env.IG_USER_ID}/subscribed_apps`, { subscribed_fields: base + ",message_echoes" }); await log(env, `echo subscribe: ${JSON.stringify(rs).slice(0, 80)}`); await env.STATE.put("echo_on", "1"); }
    catch (e) { await log(env, `echo subscribe refused: ${String(e.message).slice(0, 100)}`); try { await graph(env, `${env.IG_USER_ID}/subscribed_apps`, { subscribed_fields: base }); } catch (e2) {} }
  }
  const lw0 = +(await env.STATE.get("last_wh")) || 0;
  if ((Date.now() - lw0 > 90 * 6e4 || !(await env.STATE.get("resub3"))) && await claimOnce(env, "resub3", 6 * 3600)) {   // no live notification for 90 min: re-subscribe our account to the webhook (safe to repeat)
    try { const rs = await graph(env, `${env.IG_USER_ID}/subscribed_apps`, { subscribed_fields: "comments,messages,messaging_postbacks,messaging_referral,messaging_seen,message_reactions,mentions" + ((await env.STATE.get("echo_on")) ? ",message_echoes" : "") }); await log(env, `webhook re-subscribe: ${JSON.stringify(rs).slice(0, 80)}`); } catch (e) { await log(env, `webhook re-subscribe failed: ${String(e.message).slice(0, 100)}`); }
  }
  if (new Date().getUTCMinutes() < 5) await log(env, `comment poll: ${Object.keys(cc).length} posts watched, ${mids.length} with new comments, ${seen} comments read, ${found} new, ${errs} errors`);
  if (found) { const lw = +(await env.STATE.get("last_wh")) || 0; await log(env, `comment poll caught ${found} comment(s) the webhook missed`);
    if (Date.now() - lw > 30 * 6e4) await alertOnce(env, "whdown", `⚠️ Instagram stopped sending live notifications (last one ${lw ? Math.round((Date.now() - lw) / 6e4) + " min ago" : "unknown"}). The backup check is answering comments every 5 min, so nothing is lost. If this lasts a day, open the Meta app dashboard → Webhooks and check the Instagram subscription is still active.`); }
}
async function handleWebhook(env, body) {
  const n = (body.entry || []).reduce((t, e) => [t[0] + (e.messaging || []).length, t[1] + (e.changes || []).length], [0, 0]);
  if (!body.poll) await env.STATE.put("last_wh", String(Date.now()));
  await log(env, `webhook in: ${body.object || "?"} ${n[0]} message(s), ${n[1]} change(s) ${(body.entry || []).flatMap(e => (e.changes || []).map(c => c.field)).join(",")}`);
  for (const entry of body.entry || []) {
    for (const ev of entry.messaging || []) {
      const mid = ev.message?.mid || ev.postback?.mid; if (mid && !(await claimOnce(env, `dup:${mid}`))) continue;
      if (ev.message?.text && ev.sender?.id && !ev.message.quick_reply && !BTN.test(ev.message.text.trim()) && !/^yes,?\s*send it/i.test(ev.message.text.trim())) { let h = 0; for (const ch of ev.message.text.trim().toLowerCase()) h = (h * 31 + ch.codePointAt(0)) | 0; if (!(await claimOnce(env, `dtx:${ev.sender.id}:${h}`, 600))) { await log(env, `same DM from ${ev.sender.id} seen twice: answered once`); continue; } }
      if (ev.postback && !ev.message) ev.message = { text: ev.postback.title || ev.postback.payload || "" };   // button taps of other kinds
      if (ev.message?.text) ev.message.text = ev.message.text.replace(/[‘’ʼ]/g, "'");
      if (ev.message?.text && ev.sender?.id && !ev.message.is_echo && ev.sender.id !== env.IG_USER_ID) await env.STATE.put(`pend:${ev.sender.id}`, JSON.stringify({ t: Date.now(), x: ev.message.text.slice(0, 200) }), { expirationTtl: 86400 });   // 9 Dec watchdog: cleared when we reply   // 3 Dec: a tap can arrive as "I’ve followed" (curly ’), which missed the "I've followed" checks and went to the AI
      if (ev.message && !ev.message.is_echo && (ev.message.attachments || []).some(a => a?.type === "story_mention")) { await storyMention(env, ev.sender.id); continue; }   // not a lead message
      const audio = ev.message && !ev.message.is_echo && !ev.message.text && ev.sender?.id && (ev.message.attachments || []).find(a => a?.type === "audio" && a.payload?.url);
      if (audio) {   // voice message: its words become their message text ("🎤 " marks it in the thread)
        const uid = ev.sender.id; const m0 = await kv(env, `m:${uid}`, { first: Date.now(), sources: [] }); let said = "";
        try { said = await transcribe(env, audio.payload.url, m0.lang === "en" ? "en" : m0.lang ? "ml" : null); } catch (e) { await log(env, `voice message from ${uid} failed: ${String(e.message).slice(0, 80)}`); }
        if (realWords(said).length) { ev.message.text = "🎤 " + said.slice(0, 1500); await log(env, `voice message transcribed (${said.length} chars) from @${m0.username || uid}`); }
        else {   // can't hear it: ask once (per 10 min) in their language and tell the owner to listen
          const th = await kv(env, `t:${uid}`, []);
          const ask = !m0.lang ? `${VOICE_FAIL.ml}\n${VOICE_FAIL.en}` : VOICE_FAIL[m0.lang === "ml" ? "ml" : "en"];   // language not known yet: both
          if (!m0.voice_fail || Date.now() - m0.voice_fail > 600e3) {
            m0.voice_fail = Date.now(); await kvPut(env, `m:${uid}`, m0);
            th.push({ role: "user", content: "🎤 (voice message, could not be transcribed)" }, { role: "assistant", content: ask }); await kvPut(env, `t:${uid}`, th);
            await sendDM(env, uid, ask);
            const un = m0.username || (await igProfile(env, uid)).username;   // the owner needs the chat link
            await discord(env, `🎤 Voice message from @${un || uid} could not be transcribed, please listen: ${un ? "https://ig.me/m/" + un : "(user id " + uid + ", open the Instagram inbox)"}`, true);
          }
          await log(env, `voice message from @${m0.username || uid} not transcribed: asked to type`); continue;
        }
      }
      if (ev.message?.is_echo && ev.message.text && /collab/i.test(ev.message.text) && ev.recipient?.id) { await collabSent(env, ev.recipient.id, ev.message.text); continue; }
      if (ev.message?.is_echo && ev.message.text && ev.recipient?.id) {   // 8 Dec: the owner typed in the chat from the app: remember it so the bot knows what the person is answering
        const tk = `t:${ev.recipient.id}`, th = await kv(env, tk, []), tx = ev.message.text.trim();
        if (!th.slice(-8).some(m => m.role === "assistant" && (m.content || "").trim() === tx)) { th.push({ role: "assistant", content: tx, owner: true }); await kvPut(env, tk, th.slice(-60)); await log(env, `owner typed in chat ${ev.recipient.id}: saved for the bot`); }
        continue;
      }
      if (!ev.message?.is_echo && (ev.message?.attachments || []).some(x => x.type === "story_mention") && ev.sender?.id) {   // 8 Dec (owner asked): someone shared our reel on their story: thank them once
        const sid = ev.sender.id, mk = `m:${sid}`, mm = await kv(env, mk, {});
        if (!mm.mention_thanked) {
          const pf = await igProfile(env, sid); if (pf.username) mm.username = pf.username;
          mm.mention_thanked = Date.now(); await kvPut(env, mk, mm);
          const back = (await kv(env, `t:${sid}`, [])).length > 0, ml = mm.lang === "ml";   // they've chatted with us before: greet them as someone we know, and keep it in their chat history
          const tx = back ? (ml ? "വീണ്ടും കണ്ടതിൽ സന്തോഷം 😊 Story-യിൽ ഞങ്ങളുടെ reel share ചെയ്തതിന് ഒരുപാട് നന്ദി 🙏 നമ്മൾ സംസാരിച്ച കാര്യത്തിൽ എന്തെങ്കിലും help വേണമെങ്കിൽ ഇവിടെ പറഞ്ഞോളൂ." : "Good to see you again 😊 Thanks a lot for sharing our reel on your story 🙏 If you need any help with what we talked about, just message here.")
                         : (ml ? "Story-യിൽ ഞങ്ങളുടെ reel share ചെയ്തതിന് ഒരുപാട് നന്ദി 🙏 ഏതെങ്കിലും business doubt ഉണ്ടെങ്കിൽ ഇവിടെ ചോദിച്ചോളൂ 🙂" : "Thanks a lot for sharing our reel on your story 🙏 Really means a lot. If you ever have any business doubt, feel free to ask here 🙂");
          if (mm.username !== "krishnain27") { await sendDM(env, sid, tx); if (back) { const th = await kv(env, `t:${sid}`, []); th.push({ role: "assistant", content: tx }); await kvPut(env, `t:${sid}`, th.slice(-60)); } }
          await discord(env, `📣 @${mm.username || sid} shared our reel on their story${back ? " (has chatted with us before)" : " (new person)"}. ${mm.username === "krishnain27" ? "You're thanking him yourself." : "Thanked them in DM."} If the mention shows "Add to story", reshare it.`);
        }
        continue;
      }
      if (!ev.message || ev.message.is_echo || !ev.message.text) continue;
      { const cr = await kv(env, `collab:${ev.sender.id}`, null); if (cr && ["sent", "talking", "agreed", "posted"].includes(cr.status)) { await collabReply(env, ev.sender.id, cr, ev.message.text); continue; } }
      const uid = ev.sender.id; const key = `t:${uid}`;
      if (/^\s*delete\s*$/i.test(ev.message.text)) {                  // data deletion request (see /privacy)
        await env.STATE.delete(key); await env.STATE.delete(`m:${uid}`);
        const leads = await kv(env, "leads", {}); if (leads[uid]) { delete leads[uid]; await kvPut(env, "leads", leads); }
        await nudgeApply(env, { [uid]: null });
        await sendDM(env, uid, "Done. We have deleted your conversation and details from our system."); await log(env, `data deleted for ${uid}`); continue;
      }
      const thread = (await kv(env, key, [])).filter(m => !(m.role === "user" && AUTO_REPLY.test(m.content || "")));   // drop saved business auto-replies (their page's "we'll get back to you" text)
      const meta = await kv(env, `m:${uid}`, { first: Date.now(), sources: [] });
      {   // 3 Dec (@666_tom_yo_ox got the guide, an AI question and "guide already delivered" for ONE "I've followed" tap): Instagram can send
          // one tap as a message AND a postback (different ids) and redeliver it; button taps skip the dtx: same-text claim. One tap = one reply:
        const tk = tapKey(ev.message.text), ts = ev.timestamp || Date.now();
        if (tk && meta.last_tap?.k === tk && Math.abs(ts - (meta.last_tap.ts || 0)) < 5e3) { await log(env, `same tap from ${uid} delivered again: answered once`); continue; }   // copies carry the tap's own time
        if (tk && !(await claimOnce(env, `tap:${uid}:${tk}:${thread.length}`, 120))) { await log(env, `same tap from ${uid} seen twice at once: answered once`); continue; }   // copies arriving together (a real 2nd tap comes after our reply, so the thread is longer)
        if (tk) { meta.last_tap = { k: tk, ts }; await kvPut(env, `m:${uid}`, meta); }
        if (tk && FOLLOWED.test(ev.message.text.trim()) && !meta.pending_kw && meta.guide_on_follow && Date.now() - meta.guide_on_follow < 10 * 60e3) { await log(env, `"I've followed" again right after the guide was sent on that tap (@${meta.username || uid}): no second reply`); continue; }
      }
      { const tx0 = ev.message.text.trim().toLowerCase(); if (meta.last_txt === tx0 && Date.now() - (meta.last_in || 0) < 120e3 && !ev.message.quick_reply && !/followed/i.test(tx0) && !BTN.test(tx0)) {   // 30 Nov: a 2nd button tap ("I've followed ✅" after the re-check) is a real answer, not a duplicate
        await log(env, `duplicate DM ignored from ${uid}`); continue; } meta.last_txt = tx0; }
      const prevIn = meta.last_in || 0;
      meta.last_in = Date.now();                                     // 24h window starts from their last message
      let leadNote = null, vNow = false;
      try { const rn = leadNote = await leadReplied(env, uid, ev.message.text); if (rn) thread.push({ role: "assistant", content: rn }); } catch (eR) { await log(env, `lead reply check: ${String(eR.message).slice(0, 60)}`); }
      if (OPT_OUT.test(ev.message.text.replace(/^🎤\s*/u, ""))) {                           // asked us to stop: no check-ins for this person, and no further questions now
        meta.no_nudge = true; await kvPut(env, `m:${uid}`, meta); await nudgeApply(env, { [uid]: null });
        const bye = "No problem 🙏 We won't send you any more reminders. If you need us later, just message here.";
        thread.push({ role: "user", content: ev.message.text }, { role: "assistant", content: bye }); await kvPut(env, key, thread);
        await sendDM(env, uid, bye); await log(env, `opt-out from ${uid}`); continue;
      }
      if (!leadNote) {   // 3 Dec (@abhinav____cv: "End chat", "Thankyou", then a check-in 2 h later): an ended chat gets no check-ins
        const said = ev.message.text.replace(/^🎤\s*/u, ""), mlz = meta.lang === "ml";
        if (AUTO_REPLY.test(said)) { meta.biz_auto = Date.now(); await kvPut(env, `m:${uid}`, meta); await log(env, `ignored business auto-reply from @${meta.username || uid}`); continue; }   // their page's automatic "we'll get back to you" message: not a real reply, never a phone number to use
        if (meta.no_nudge && isClosing(said)) {   // "Thankyou" / "ok" / 👍 after ending or opting out: one short reply, check-ins stay off
          const ack = (meta.closed_ack && Date.now() - meta.closed_ack < 30 * 60e3) || !(isThanks(said) || isEndChat(said)) ? null : mlz ? CHAT_WELCOME.ml : CHAT_WELCOME.en;   // a plain "ok" / 👍 needs no answer
          thread.push({ role: "user", content: ev.message.text }, ...(ack ? [{ role: "assistant", content: ack }] : [])); await kvPut(env, key, thread);
          if (ack) { meta.closed_ack = Date.now(); await sendDM(env, uid, ack); }
          await kvPut(env, `m:${uid}`, meta); await nudgeApply(env, { [uid]: null }); await log(env, `closing words from @${meta.username || uid} after the chat ended: check-ins stay off`); continue;
        }
        if (JUST_ASKED.test(said) && !meta.lead && String(said).trim().split(/\s+/).length <= 20) {
          meta.no_nudge = true; meta.ended = Date.now(); await kvPut(env, `m:${uid}`, meta); await nudgeApply(env, { [uid]: null });
          const bye = mlz ? "സന്തോഷം 🙂 എപ്പോൾ എന്ത് സംശയം ഉണ്ടെങ്കിലും ഇവിടെ ചോദിക്കാം. നല്ലൊരു ദിവസം ആശംസിക്കുന്നു! 👋" : "Happy to help 🙂 If anything comes up later, just message here. Have a great day! 👋";
          thread.push({ role: "user", content: ev.message.text }, { role: "assistant", content: bye }); await kvPut(env, key, thread);
          await sendDM(env, uid, bye); await log(env, `"just asked" goodbye for @${meta.username || uid}`); continue;
        }
        if (isNotNow(said) && !meta.no_nudge) {   // they want to stop for now: one warm line, no question, no check-ins, no voice
          meta.no_nudge = true; meta.ended = Date.now(); await kvPut(env, `m:${uid}`, meta); await nudgeApply(env, { [uid]: null });
          const bye = mlz ? "തീർച്ചയായും, ഒരു പ്രശ്നവുമില്ല 🙂 എപ്പോൾ വേണമെങ്കിലും ഇവിടെ ഒരു 'hi' അയച്ചാൽ മതി, അവിടെ നിന്ന് തുടരാം." : "Of course, no problem at all 🙂 Whenever you're ready, just send a 'hi' here and we'll pick up from where we left.";
          thread.push({ role: "user", content: ev.message.text }, { role: "assistant", content: bye }); await kvPut(env, key, thread);
          await sendDM(env, uid, bye); await log(env, `"not now" from @${meta.username || uid}: follow-ups paused`); continue;
        }
        if (isEndChat(said)) {
          meta.no_nudge = true; meta.ended = Date.now(); await kvPut(env, `m:${uid}`, meta); await nudgeApply(env, { [uid]: null });
          const bye = mlz ? CHAT_BYE.ml : CHAT_BYE.en;
          thread.push({ role: "user", content: ev.message.text }, { role: "assistant", content: bye }); await kvPut(env, key, thread);
          await sendDM(env, uid, bye); await log(env, `chat ended by @${meta.username || uid}: no check-ins`); continue;
        }
      }
      if (meta.no_nudge) { delete meta.no_nudge; delete meta.ended; delete meta.closed_ack; }   // they started talking again (a real message, not just thanks)
      {   // shout-out consent: answers, opt-outs and WELCOME never go to the sales bot
        const tx = ev.message.text.trim(); let sr = null;
        const pf = await igProfile(env, uid); const un = pf.username || meta.username; if (un) meta.username = un;
        await shoutNote(env, un, uid, "engage");
        if (/^yes,? tag me/i.test(tx)) { await shoutNote(env, un, uid, { yes: true, yes_t: Date.now(), asked: true }); sr = "Done! 🙌 You'll be in our next welcome post. Reply \"remove me\" anytime to opt out."; }
        else if (/^no thanks$/i.test(tx)) { await shoutNote(env, un, uid, { yes: false, asked: true }); sr = "No problem at all 🙏 We won't name you."; }
        else if (/\b(remove me|no tag|untag|don'?t tag)\b/i.test(tx)) { await shoutNote(env, un, uid, { yes: false, asked: true, removed: Date.now() }); sr = "Done, you won't be tagged or named again. 🙏"; }
        else if (/^welcome[.!🙏 ]*$/i.test(tx)) { const r0 = (await kv(env, "shout", {}))[(un || "").toLowerCase()]; sr = r0?.yes ? "You're already on our welcome list 🙌" : SHOUT_Q; if (!r0?.yes) await shoutNote(env, un, uid, { asked: true }); }
        if (sr) { await kvPut(env, `m:${uid}`, meta); thread.push({ role: "user", content: tx }, { role: "assistant", content: sr }); await kvPut(env, key, thread); await sendDM(env, uid, sr, sr === SHOUT_Q ? SHOUT_BTN : []); continue; }
      }
      if (ev.message.reply_to?.story?.id) { const sk = `srep:${ev.message.reply_to.story.id}`; await env.STATE.put(sk, String(+(await env.STATE.get(sk) || 0) + 1), { expirationTtl: 30 * 86400 }); meta.sources.push({ via: "story_reply", media: ev.message.reply_to.story.id, t: Date.now() }); if (!meta.topic) meta.topic = await itemTopic(env, await mediaToItem(env, ev.message.reply_to.story.id)); }
      if (!meta.sources.length) meta.sources.push({ via: "dm", t: Date.now() });
      await kvPut(env, `m:${uid}`, meta);
      const src = meta.sources[0]; if (src.media) await bumpPost(env, await mediaToItem(env, src.media), "dms");
      thread.push({ role: "user", content: ev.message.text });
      // 6 Dec (owner): people asking how our reels/voices/automation are made are FREELANCE enquiries (setting up the same system for them),
      // not registration leads: short qualifying questions, owner alerted on Discord, the owner replies personally after that.
      const SVC = /\b(audio|voice|sound|dubbing|reels?|video|animation|cartoon|edit(ing)?|automat\w*|ai voice|same (system|setup|page)|ithu pole|ithupole|ingane|engane(ya)?|enganeya|cheyyunne|cheyyunnath|set ?up)\b/i;
      const svcAsk = SVC.test(ev.message.text) && /\b(how|engane|enganeya|cheyyunne|cheyyunnath|ingane|make|making|create|set ?up|tool|app|software|which|ethu|venam|venel|need|want|cost|rate|add|adding|put|give|kodukk\w*|kodikk\w*|undakk\w*|aakk\w*|cheyy\w*|edukk\w*|pattumo|patto|claude|chatgpt|gemini|ai)\b/i.test(ev.message.text) && !BOT_Q.test(ev.message.text)
        && !/\b(regist\w*|gst|llp|opc|pvt|company|udyam|msme|trademark|fssai|licen[cs]e|iec|startup india|dpiit|ksum|tax|roc|compliance)\b/i.test(ev.message.text);   // registration questions stay with the normal bot
      if (meta.svc || (svcAsk && !meta.pending_kw && !meta.lead)) {
        const first = !meta.svc; meta.svc = meta.svc || Date.now(); meta.no_nudge = true; await kvPut(env, `m:${uid}`, meta);
        const ml = /[\u0D00-\u0D7F]/.test(ev.message.text) || /\b(enganeya|engane|cheyyunne|venel|venam|ithu)\b/i.test(ev.message.text);
        const r = first ? (ml ? "Hi 🙂 njangalude reels-um voice-um DM bot-um ellam automatic system aanu. Ithupole onnu ningalkkum set cheythu tharam!\n\nOnnu parayamo:\n1. Ningalude page / business enthanu?\n2. Reels mathram venel, atho full setup (daily posting + DM replies + lead alerts)?\n3. Malayalam, English, randum?\n\nOwner nerittu reply cheyyum 🙏"
                                 : "Hi 🙂 our reels, voices and DM replies all run on an automated system, and we can set one up for you too!\n\nCould you tell me:\n1. What's your page or business about?\n2. Only reels, or the full setup (daily posting + DM replies + lead alerts)?\n3. Malayalam, English or both?\n\nThe owner will reply to you personally 🙏") : null;
        thread.push(...(r ? [{ role: "assistant", content: r }] : [])); await kvPut(env, key, thread);
        if (r) await sendDM(env, uid, r);
        await discord(env, `${first ? "🎛️ **Freelance enquiry** (automation/reels setup)" : "💬 Freelance enquiry reply"} from **@${meta.username || uid}**: ${ev.message.text.slice(0, 600)}\nReply personally: https://ig.me/m/${meta.username || ""}`);
        await log(env, `freelance enquiry from @${meta.username || uid}`); continue;
      }
      const pick = LANG_PICK(ev.message.text), sw = !pick && LANG_SWITCH(ev.message.text);
      if (pick || sw) meta.lang_pref = pick || sw;                                  // their explicit choice wins over guessing from their writing
      const lang = meta.lang = meta.lang_pref || langOf(thread, meta.lang);       // reply in the chosen language, else the one they write in (saved with meta below)
      if (sw && !meta.pending_kw) {   // mid-chat "in English please": switch and resend the last guide in that language
        const lk = Object.entries(meta.served_kw || {}).sort((a, b) => b[1] - a[1])[0]?.[0];
        const out = (sw === "ml" ? "ശരി, ഇനി മലയാളത്തിൽ 🙂" : "Sure, switching to English 🙂") + (lk ? "\n\n" + guideFor(lk, sw) : "");
        thread.push({ role: "assistant", content: out }); await kvPut(env, `m:${uid}`, meta); await kvPut(env, key, thread);
        await sendDM(env, uid, out, lk ? (NEXT[KW_TOPIC[lk]] || []) : []); await log(env, `language switched to ${sw} for @${meta.username || uid}${lk ? ", guide " + lk + " resent" : ""}`); continue;
      }
      const prof = await igProfile(env, uid);                         // username + whether they follow us (null if Instagram won't say)
      if (prof.username && !meta.username) meta.username = prof.username;
      if (!meta.pending_kw && meta.username) {                        // keyword comment whose private reply Instagram refused: they DM'd us instead
        const pk = await env.STATE.get(`pk:${meta.username.toLowerCase()}`);
        if (pk) { meta.pending_kw = pk; await env.STATE.delete(`pk:${meta.username.toLowerCase()}`); }
      }
      if (/^send it again$|^വീണ്ടും അയക്കൂ$/i.test(ev.message.text.trim()) && (meta.resend_kw || Object.keys(meta.served_kw || {}).length)) {   // they couldn't find the guide: resend it once
        const rk = meta.resend_kw || Object.entries(meta.served_kw).sort((a, b) => b[1] - a[1])[0][0]; delete meta.resend_kw;
        const g = meta.lang === "ml" && GUIDES_ML[rk] ? GUIDES_ML[rk].replace(/^ഇതാ!?/, "ഇതാ വീണ്ടും!") : KEYWORD_REPLY[rk]; if (KW_TOPIC[rk] && TOPICS[KW_TOPIC[rk]]) meta.topic = KW_TOPIC[rk]; if (g) { const out = g.replace(/^Here you go!/, "Here it is again!"); thread.push({ role: "assistant", content: out }); await kvPut(env, `m:${uid}`, meta); await kvPut(env, key, thread); await sendDM(env, uid, out, NEXT[KW_TOPIC[rk]] || NEXT_BUTTONS); await log(env, `guide ${rk} resent on request to @${meta.username || uid}`); continue; }
      }
      if (!meta.pending_kw) {   // keyword typed straight into DMs or as a story reply (contact stories ask for this)
        const lastQ = /\?\s*$/.test(([...thread].reverse().find(m => m.role === "assistant")?.content || "").trim());
        const short = realWords(ev.message.text).length <= 2 && !(lastQ && realWords(ev.message.text).length > 1);   // answers like "home food business" must not trigger the FOOD guide mid-chat; 8 Dec: "Online marketing" answering the bot's question sent the company-types guide
        const dk = short ? ((await uniqueKw(env, ev.message.text))?.base || matchKeyword(ev.message.text)) : null;
        if (dk && meta.served_kw?.[dk] && Date.now() - meta.served_kw[dk] < 7 * 864e5) {   // already sent: don't send the same guide twice
          const again = alreadySent(lang); meta.resend_kw = dk;
          thread.push({ role: "assistant", content: again }); await kvPut(env, `m:${uid}`, meta); await kvPut(env, key, thread);
          await sendDM(env, uid, again, [SENT_BTN]); await log(env, `keyword ${dk} repeated in DM by @${meta.username || uid}: not resent`); continue;
        }
        if (dk) { meta.pending_kw = dk; meta.follow_asks = 0; await log(env, `keyword ${dk} via DM from @${meta.username || uid}`); }
      }
      if (meta.legal && Date.now() - meta.legal > 14 * 864e5) delete meta.legal;   // an old dispute chat doesn't colour a new enquiry
      if (!meta.legal && !BTN.test(ev.message.text.trim()) && (!meta.pending_kw || realWords(ev.message.text).length >= 4) && await legalKind(env, ev.message.text)) {
        meta.legal = Date.now(); delete meta.pending_kw; delete meta.pending_more;   // a person in a dispute gets the lawyer offer, not the guide or sales questions
        if (meta.topic && meta.topic !== "cfa") meta.topics = [...new Set([...(meta.topics || []), meta.topic])];
        meta.topic = "cfa"; await log(env, `legal-help route for @${meta.username || uid}`);
      }
      if (!meta.pending_kw && !meta.legal && !BTN.test(ev.message.text.trim())) {
        const lastFb = (meta.feedback || []).slice(-1)[0];
        if (lastFb && Date.now() - lastFb.t < 15 * 60e3 && realWords(ev.message.text).length <= 3) { thread.push({ role: "user", content: ev.message.text }); await kvPut(env, key, thread); await kvPut(env, `m:${uid}`, meta); continue; }   // "Voiceover**" right after their suggestion: a typo fix, no second reply
        const lastA = [...thread].reverse().find(m => m.role === "assistant")?.content || "";
        const answering = /\?\s*$/.test(lastA.trim()) && realWords(ev.message.text).length <= 8 && !/mistake|wrong|incorrect|not correct|outdated|തെറ്റ്|ശരിയല്ല|thett/i.test(ev.message.text);   // 8 Dec: "About 50" answered "How many people work with you?" and was taken as a correction
        const fk = answering ? null : await feedbackKind(env, ev.message.text, lastA);
        if (fk) {   // a suggestion / correction / complaint: thank them for exactly that, tell the owner, no sales questions
          const fr = await feedbackReply(env, ev.message.text, fk);
          meta.feedback = [...(meta.feedback || []), { kind: fk, t: Date.now() }].slice(-5); await kvPut(env, `m:${uid}`, meta);
          thread.push({ role: "assistant", content: fr }); await kvPut(env, key, thread); await sendDM(env, uid, fr);
          await nudgeApply(env, { [uid]: null });
          if (fk === "content_request") { const cr = await kv(env, "content_requests", []); cr.push({ u: meta.username || uid, text: ev.message.text.slice(0, 300), t: IST().toISOString().slice(0, 16) }); await kvPut(env, "content_requests", cr.slice(-100)); }
          await discord(env, `💡 **${fk.toUpperCase()} by DM** from @${meta.username || uid}:\n> ${ev.message.text.slice(0, 600)}\nBot replied: ${fr}\nTell Claude if you want to act on it (and a thank-you reel).`, true);
          await log(env, `${fk} DM from @${meta.username || uid}: answered and sent to owner`); continue;
        }
      }
      if (meta.pending_kw && KW_TOPIC[meta.pending_kw]) meta.topic = KW_TOPIC[meta.pending_kw];
      else if (!meta.legal) {
        const txt = ev.message.text.trim(); const isMenu = TOPIC_MENU.some(m => txt.toLowerCase().startsWith(m.toLowerCase())); const isBtn = BTN.test(txt) && !isMenu;   // menu words ('GST venam') still choose a topic
        let dt = isBtn ? null : topicFromWords(txt);
        if (/^something else$/i.test(txt)) dt = null;
        if (!dt && !meta.topic && !isBtn && realWords(txt).length >= 3) dt = await topicFromAI(env, txt);
        const lastBot = [...thread].reverse().find(m => m.role === "assistant" && !/^\[/.test(m.content))?.content || "";
        const awaitingAnswer = meta.topic && /\?\s*$/.test(lastBot.trim()) && !/tap the button|choose|what do you need|എന്താണ് ഞങ്ങൾ/i.test(lastBot);   // they're answering our question: a short reply is an answer, not a new request
        const asks = /\?|need|want|how|help|about|details|enquir|query|doubt|also|venam|venda|cheyyan|cheyyam|ariyan|patto|pattumo|engane|വേണം|ചെയ്യ|എങ്ങനെ|പറ്റുമോ|അറിയ/i.test(txt) || (realWords(txt).length <= 4 && !awaitingAnswer);
        if (dt && meta.topic && dt !== meta.topic && !asks) dt = null;   // an answer that merely mentions food / export etc. is not a new request
        if (dt && dt !== meta.topic) {   // new subject: answer that one, keep earlier ones for the lead
          if (meta.topic) { meta.topics = [...new Set([...(meta.topics || []), meta.topic])]; meta.switched = { from: meta.topic, t: Date.now() }; }
          await log(env, `DM topic ${meta.topic || "(none)"} -> ${dt} for @${meta.username || uid}`); meta.topic = dt;
        }
        if (!dt && meta.topic && prevIn && Date.now() - prevIn > 72 * 3600e3) { meta.topics = [...new Set([...(meta.topics || []), meta.topic])]; delete meta.topic; delete meta.menu_asked; }   // back after 3+ days with a plain hello: ask afresh
        if (!meta.topic && !meta.menu_asked) {   // a plain "hi": ask what they need instead of guessing company registration
          meta.menu_asked = true; await kvPut(env, `m:${uid}`, meta);
          const hi = /^something else$/i.test(txt) ? "Sure! Tell us in a line what you need help with, and we'll take it from there." : lang === "ml" ? "ഹായ്! 👋 rejectionlist.kerala-ലേക്ക് message ചെയ്തതിന് നന്ദി. എന്താണ് ഞങ്ങൾ സഹായിക്കേണ്ടത്?" : "Hi! 👋 Thanks for messaging rejectionlist.kerala. What can we help you with?";
          thread.push({ role: "assistant", content: hi }); await kvPut(env, key, thread);
          await sendDM(env, uid, hi, /^something else$/i.test(txt) ? [] : TOPIC_MENU); continue;
        }
      }
      let topic = TOPICS[meta.topic] ? meta.topic : "co";
      let reply, buttons = [], saidSent = false;
      if (meta.pending_kw && meta.served_kw?.[meta.pending_kw] && Date.now() - meta.served_kw[meta.pending_kw] < 7 * 864e5) { await log(env, `guide ${meta.pending_kw} already sent to @${meta.username || uid}: not resent`); meta.resend_kw = meta.pending_kw; delete meta.pending_kw; meta.follow_asks = 0; saidSent = true; }
      if (!meta.pending_kw && (saidSent || FOLLOWED.test(ev.message.text.trim())) && Object.keys(meta.served_kw || {}).length) {
        const lastQ = ([...thread].reverse().find(m => m.role === "assistant" && /\?/.test(m.content) && !/^\[/.test(m.content))?.content || "").split("\n").reverse().find(l => l.includes("?")) || "";
        const thanks = FOLLOWED.test(ev.message.text.trim()) ? (lang === "ml" ? "Follow ചെയ്തതിന് നന്ദി! 🙌 " : "Thanks for following! 🙌 ") : "";
        const out = thanks + alreadySent(lang) + (lastQ ? "\n\n" + lastQ.trim() : "");
        meta.resend_kw = meta.resend_kw || Object.entries(meta.served_kw).sort((a, b) => b[1] - a[1])[0][0];
        thread.push({ role: "assistant", content: out }); await kvPut(env, `m:${uid}`, meta); await kvPut(env, key, thread); await sendDM(env, uid, out, [SENT_BTN]);
        await log(env, `told @${meta.username || uid} the guide was already sent`); continue;
      }
      if (meta.pending_kw && KEYWORD_REPLY[meta.pending_kw]) {   // the team may already have pasted this guide by hand: don't send it twice
        const byHand = await sentByHand(env, uid, KEYWORD_REPLY[meta.pending_kw], meta.served_kw || {});
        if (byHand) {
          thread.splice(thread.length - 1, 0, { role: "assistant", content: byHand.text });
          if (KW_TOPIC[byHand.kw] && TOPICS[KW_TOPIC[byHand.kw]]) { meta.topic = KW_TOPIC[byHand.kw]; topic = meta.topic; }   // continue on the pasted guide's topic
          meta.served_kw = { ...(meta.served_kw || {}), [meta.pending_kw]: Date.now(), ...(byHand.kw ? { [byHand.kw]: Date.now() } : {}) }; delete meta.pending_kw; meta.follow_asks = 0; meta.served = true;
          await log(env, `guide already sent by hand to @${meta.username || uid}: bot continues the chat`);
        }
      }
      if (meta.pending_kw && KEYWORD_REPLY[meta.pending_kw]) {
        // soft follow gate: ask to follow, re-check when they say they did, and after two tries send it anyway (never block a lead)
        if (prof.follows === false && (meta.follow_asks || 0) < 2 && !meta.served) {
          meta.follow_asks = (meta.follow_asks || 0) + 1;
          reply = lang === "ml" ? (meta.follow_asks === 1 ? FOLLOW_ASK_ML : FOLLOW_RECHECK_ML) : (meta.follow_asks === 1 ? FOLLOW_ASK : FOLLOW_RECHECK); buttons = [lang === "ml" ? "Follow ചെയ്തു ✅" : "I've followed ✅"];
          await log(env, `follow check @${meta.username || uid}: not following (ask ${meta.follow_asks})`);
        } else {
          const pre = prof.follows === false ? "No worries, here it is anyway! 😊" : prof.follows && meta.follow_asks ? "Thanks for following! 🙌 Here you go!" : "";
          const gml = lang === "ml" && GUIDES_ML[meta.pending_kw];
          if (gml) reply = (prof.follows === false ? "കുഴപ്പമില്ല, ഇതാ! 😊\n\n" : prof.follows && meta.follow_asks ? "Follow ചെയ്തതിന് നന്ദി! 🙌\n\n" : "") + gml;
          else reply = pre ? KEYWORD_REPLY[meta.pending_kw].replace(/^Here you go!/, pre) : KEYWORD_REPLY[meta.pending_kw];
          for (const k2 of meta.pending_more || []) if (KEYWORD_REPLY[k2]) reply += (gml ? "\n\n———\n\nമറ്റൊരു post-ൽ നിങ്ങൾ ചോദിച്ചത്:\n\n" + guideFor(k2, "ml") : "\n\n———\n\nYou also asked on another post:\n\n" + KEYWORD_REPLY[k2].replace(/^Here you go!\s*/, ""));
          delete meta.pending_more;
          buttons = NEXT[topic];
          await log(env, `sent ${meta.pending_kw} resource to @${meta.username || uid} (follows: ${prof.follows})`);
          vNow = (await voiceQueue(env, uid, "guide", "guide " + meta.pending_kw, meta.username)) === "v1_welcome";   // welcome ("guide coming, a couple of questions") plays BEFORE the guide; v2 ("guide is in") 1-3 min after
          if (FOLLOWED.test(ev.message.text.trim())) meta.guide_on_follow = Date.now(); else delete meta.guide_on_follow;   // a copy of this tap must not get "already delivered"
          meta.served_kw = { ...(meta.served_kw || {}), [meta.pending_kw]: Date.now() }; delete meta.pending_kw; meta.follow_asks = 0; meta.served = true;
        }
        await kvPut(env, `m:${uid}`, meta);
      } else { await kvPut(env, `m:${uid}`, meta); reply = await botReply(env, thread, meta.legal ? "legal" : topic, lang); }
      thread.push({ role: "assistant", content: reply });
      if (vNow) { try { await voiceSend(env); await new Promise(r => setTimeout(r, 4000)); } catch (e) {} }   // voice first, then the guide a few seconds later
      await kvPut(env, key, thread); await sendDM(env, uid, reply, buttons);
      let flowDone = false;
      const uMsgs = thread.filter(m => m.role === "user"); const pIdx = uMsgs.findIndex(m => /\d{10}/.test(m.content.replace(/\D/g, "")));
      if (pIdx >= 0 || thread.length >= 12) {
        const lead = await extractLead(env, thread, meta.legal ? "legal" : topic);
        if (lead) {
          const leads = await kv(env, "leads", {}); const prev = leads[uid];
          const meta2 = await kv(env, `m:${uid}`, { sources: [] }); const s0 = meta2.sources[0] || {};
          const fromItem = s0.media ? await mediaToItem(env, s0.media) : "direct";
          flowDone = !!(lead.phone && (lead.language || meta.legal));
          const ready = lead.phone && (lead.language || meta.legal || uMsgs.length - 1 - pIdx >= 2);   // legal help: alert as soon as the number comes   // wait for the call language (or two more messages) so the alert is complete
          leads[uid] = { ...lead, topic, alerted: prev?.alerted || false, ig_user: uid, source_item: fromItem, source_keyword: s0.keyword || null, source_via: s0.via || "dm", status: prev?.status || "new", ...(meta.legal ? { kind: "legal" } : prev?.kind ? { kind: prev.kind } : {}), updated: IST().toISOString().slice(0, 16) };
          await kvPut(env, "leads", leads); await log(env, `lead ${uid}: ${lead.intent}/${lead.can_afford_30k} from ${fromItem}`);
          if (!prev) await bumpPost(env, fromItem, "leads");
          if (ready && (!prev?.alerted || (prev?.phone && lead.phone && prev.phone.replace(/\D/g, '').slice(-10) !== lead.phone.replace(/\D/g, '').slice(-10)))) {   // 8 Dec: a new/corrected number gets a fresh alert                                // every lead with a phone gets one alert; the text shows the intent
            leads[uid].alerted = true; await kvPut(env, "leads", leads);
            if (meta.legal) await discord(env, `⚖️ **[Legal help / partner dispute]** @${meta.username || uid} wants to talk to a lawyer\n📝 ${String(lead.business || "see chat").slice(0, 300)}\n📞 ${lead.phone}  ·  🗣 ${lead.language || (lang === "ml" ? "Malayalam (writes in Malayalam; not asked yet)" : "not answered yet")}\n💬 https://ig.me/m/${meta.username || ""}\nNo fee or outcome was promised. Lead ID: ${uid}\n✅ After your call, tap to record what happened: ${await leadUrl(env, uid)}`, true);
            else await discord(env, `🔔 **[${TOPICS[topic].label}] New ${lead.intent.toUpperCase()}-intent lead** (budget fit: ${lead.can_afford_30k})\n📞 ${lead.phone}  ·  🗣 ${lead.language || "?"}${lead.location ? "  ·  📍 " + lead.location : ""}${lead.best_time ? "\n🕑 Best time to call: " + lead.best_time : ""}${lead.role ? "\n🧭 " + lead.role : ""}\n🏢 ${lead.business}${Array.isArray(lead.other_needs) && lead.other_needs.length ? "\n➕ Other needs spotted: " + lead.other_needs.slice(0, 5).join(", ") : ""}\n📍 Came from: ${fromItem}${s0.keyword ? " (" + s0.keyword + ")" : ""}\n👥 ${lead.founders || "-"}${lead.nri ? " (NRI)" : ""}\n📈 ${lead.traction}${lead.interstate ? "\n🚚 " + lead.interstate : ""}\n⏱ ${lead.timeline}\nWhy: ${lead.reason}\nLead ID: ${uid}\n✅ After your call, tap to record what happened: ${await leadUrl(env, uid)}`, true);
          }
        }
      }
      try {   // check-in index: (re)start the clock for this person, or drop them once the flow is complete
        const nx = await kv(env, "nudge", {}); const pe = nx[uid];
        if (pe?.n > 0) nudgeStat(nx, "back");
        for (const [k, v] of Object.entries(nx)) if (k !== uid && k !== "_s" && v.c && !v.li && ((v.u && meta.username && v.u.toLowerCase() === meta.username.toLowerCase()) || v.f === uid)) delete nx[k];
        if (flowDone && meta.username && !meta.legal) { const r0 = (await kv(env, "shout", {}))[meta.username.toLowerCase()]; if (!r0?.asked) { await shoutNote(env, meta.username, uid, { asked: true }); thread.push({ role: "assistant", content: SHOUT_Q }); await kvPut(env, key, thread); await sendDM(env, uid, SHOUT_Q, SHOUT_BTN); } }
        if (flowDone || meta.no_nudge) delete nx[uid]; else nx[uid] = { li: meta.last_in, n: 0, tot: pe?.tot || 0, ls: pe?.ls || 0, u: meta.username || pe?.u || null };
        await kvPut(env, "nudge", nx);
      } catch (e9) { await log(env, `check-in index: ${String(e9.message).slice(0, 80)}`); }
    }
    for (const ch of entry.changes || []) {
      if (ch.value?.id && !(await claimOnce(env, `dup:c:${ch.field}:${ch.value.id}`))) continue; // keyword comments -> one private reply opens the DM
      if (ch.field !== "comments" || !ch.value?.text) continue;
      const who = ch.value.from?.username || ch.value.from?.id || "?";
      await log(env, `comment from @${who}${ch.value.parent_id ? " (reply in thread)" : ""}: ${ch.value.text.slice(0, 60)}`);
      if ((ch.value.from?.id && ch.value.from.id === env.IG_USER_ID) || (ch.value.from?.username || "").toLowerCase() === OWN_USERNAME) continue;   // our own comments
      const item = await mediaToItem(env, ch.value.media?.id); await bumpPost(env, item, "comments");
      if (ch.value.from?.username) await shoutNote(env, ch.value.from.username, null, "engage");
      if (/^\s*welcome[.!🙏 ]*$/i.test(ch.value.text)) {   // asks to be featured: one private reply with the consent question
        try { await sendMsg(env, { comment_id: ch.value.id }, SHOUT_Q, SHOUT_BTN); await shoutNote(env, ch.value.from?.username, null, { asked: true }); } catch (e) { await log(env, `welcome reply failed: ${e.message}`); }
        continue;
      }
      {   // a correction / suggestion / complaint under a post is answered for what it says, not with the keyword DM (26 Nov)
        const fk = (realWords(ch.value.text).length >= 4 || CORR_SHORT.test(ch.value.text)) ? await feedbackKind(env, ch.value.text) : null;   // "this is wrong" is short but still a correction
        if (fk) {
          const fr = await feedbackReply(env, ch.value.text, fk); const u0 = ch.value.from?.username;
          try { await graph(env, `${ch.value.parent_id || ch.value.id}/replies`, { message: (ch.value.parent_id && u0 ? `@${u0} ` : "") + fr }); } catch (e) { await log(env, `feedback reply failed: ${e.message}`); }
          await discord(env, `💡 **${fk.toUpperCase()} in a comment** by @${u0 || "?"} on ${item}:\n> ${ch.value.text.slice(0, 600)}\nBot replied: ${fr}\nTell Claude if something needs fixing (and a thank-you reel).`, true);
          await log(env, `${fk} comment from @${u0 || "?"}: answered and sent to owner`); continue;
        }
      }
      const uq = await uniqueKw(env, ch.value.text, item);                 // the post's own keyword ("LAUNCH") maps to its general one
      const k0 = uq ? uq.base : matchKeyword(ch.value.text); if (!k0) { await commentReply(env, ch.value, item); continue; } const m = [k0, k0];
      if (uq) { await bumpPost(env, item, "kw:" + uq.kw); await log(env, `own keyword ${uq.kw} (${uq.base}, post ${uq.item})`); }
      await bumpPost(env, item, "kw:" + m[1].toUpperCase());
      if (ch.value.from?.id) {                                       // remember where this person came from, per keyword
        const mk = `m:${ch.value.from.id}`; const meta = await kv(env, mk, { first: Date.now(), sources: [] });
        meta.topic = KW_TOPIC[m[1].toUpperCase()] || meta.topic;
        if (!meta.sources.some(s => s.comment === ch.value.id)) meta.sources.push({ via: "comment", keyword: m[1].toUpperCase(), media: ch.value.media?.id, item, comment: ch.value.id, t: Date.now() });
        await kvPut(env, mk, meta);
      }
      const kw = m[1].toUpperCase();
      if (ch.value.from?.id && !(await claimOnce(env, `kwc:${ch.value.from.id}:${ch.value.media?.id}:${kw}`, 86400))) { await log(env, `@${who} repeated ${kw} on the same post: answered once`); continue; }
      try {
        // Until Meta lets the app read incoming DMs (flag dm_inbound), the one private reply carries the whole resource + the callback form.
        const inbound = await env.STATE.get("dm_inbound");
        let hook = "", point = ""; try { const mf = await manifest(env); const it = [...(mf.items || []), ...(mf.carousels || []), ...(mf.posters || [])].find(i => i.id === item); hook = (it?.caption || "").split("\n")[0].replace(/["“”]/g, "").trim(); point = it?.point || ""; } catch (e0) {}
        const mlc = /[\u0D00-\u0D7F]/.test(ch.value.text);   // comment written in Malayalam script: Malayalam opener (the guide itself is English)
        const r = inbound ? await sendMsg(env, { comment_id: ch.value.id }, (mlc ? KEYWORD_OPENER_ML : KEYWORD_OPENER[kw]) + "\n\nEnglish or Malayalam? 👇\nഇംഗ്ലീഷ് വേണോ മലയാളം വേണോ?", LANG_BTNS)
          : await sendMsg(env, { comment_id: ch.value.id }, directReply(env, kw, item, hook, point, mlc));
        if (!inbound && r.recipient_id) { const tk = `t:${r.recipient_id}`; const th = await kv(env, tk, []); th.push({ role: "assistant", content: directReply(env, kw, item, hook, point, mlc) }); await kvPut(env, tk, th); }   // so the AI knows what was already sent
        if (r.recipient_id) { const mk = `m:${r.recipient_id}`; const meta = await kv(env, mk, { first: Date.now(), sources: [] });
          if (inbound && meta.pending_kw && meta.pending_kw !== kw) meta.pending_more = [...new Set([...(meta.pending_more || []), meta.pending_kw])].filter(x => x !== kw); if (inbound && !(meta.served_kw?.[kw] && Date.now() - meta.served_kw[kw] < 7 * 864e5)) meta.pending_kw = kw; if (mlc && !meta.lang) meta.lang = "ml"; meta.topic = KW_TOPIC[kw] || meta.topic; if (!meta.sources.length) meta.sources.push({ via: "comment", keyword: kw, media: ch.value.media?.id, item, comment: ch.value.id, t: Date.now() }); await kvPut(env, mk, meta); }
        await log(env, `private reply to ${kw} comment`);
        try { const nid = r.recipient_id || `c:${ch.value.id}`; const nx = await kv(env, "nudge", {});
          if (!nx[nid]?.li) { nx[nid] = { c: ch.value.id, t: Date.now(), u: ch.value.from?.username || null, f: ch.value.from?.id || null }; await kvPut(env, "nudge", nx); } } catch (e8) {}
        try { await graph(env, `${ch.value.id}/replies`, { message: PUBLIC_DONE[Math.floor(Math.random() * PUBLIC_DONE.length)] }); } catch (e3) { await log(env, `public note failed: ${e3.message}`); }
      }
      catch (e) {   // Instagram refuses some private replies (e.g. replies inside a thread): answer publicly and invite a DM
        if (/already has a reply/i.test(e.message)) { await log(env, `duplicate ${kw} comment event ignored (already answered)`); continue; }
        await log(env, `private reply failed, replying publicly: ${e.message}`);
        if (ch.value.from?.username) await env.STATE.put(`pk:${ch.value.from.username.toLowerCase()}`, kw, { expirationTtl: 7 * 86400 });
        try { await graph(env, `${ch.value.id}/replies`, { message: PUBLIC_REPLY }); await log(env, `public reply to ${m[1]} comment`); }
        catch (e2) { await log(env, `comment reply failed: ${e2.message}`); }
      }
    }
  }
}

// Fixed, fully automatic first replies. Each keyword delivers what the post promised, with no human work.
// Legal content only from the checked fact list; no prices; no promise of a manual availability check.
const OWN_USERNAME = "rejectionlist.kerala";
const PUBLIC_REPLY = "Thanks! 🙌 Message us \"Hi\" (tap Message on our profile, or search rejectionlist.kerala in your DMs) and we'll send it right away.";
// Public note under the comment (varied so it never looks like a copy-paste bot) tells people where the DM is.
const PUBLIC_DONE = [
  "Sent you a DM 📩 Not in your inbox? Check message requests, including hidden requests / spam.",
  "Just messaged you! 📩 If you can't see it, look in message requests or the hidden requests (spam) folder.",
  "Check your DMs 📩 Instagram sometimes puts it under requests or hidden requests, so peek there too.",
];
// Every other genuine comment gets one short public reply (AI, with fixed fallbacks). Spam gets none; emoji-only gets a fixed one.
const CREPLY_CAP = 150;   // per IST day, well under Instagram's comment-spam limits
const CREPLY_Q = ["Any doubt? 🙂 Type your question here, or comment the keyword from the post for our free guide.", "Ask away 😊 Write your question here or DM us, we'll answer."];
const CREPLY_Q_ML = ["എന്ത് സംശയമാണ്? 🙂 ഇവിടെ ചോദിക്കൂ, അല്ലെങ്കിൽ post-ലെ keyword comment ചെയ്യൂ."];
const CREPLY_EMOJI = ["🙌", "❤️ Thank you!", "😊🙏", "Thank you! 🙌"];
const CREPLY_EN = ["Thank you! 🙌", "Glad this helped 😊 Comment the keyword from the post if you want our free guide.", "Thanks a lot! 🙏 DM us anytime if you need help.", "Appreciate it 😊 More tips coming every day!"];
const CREPLY_ML = ["നന്ദി! 🙌", "വളരെ സന്തോഷം 😊 Free guide വേണമെങ്കിൽ post-ലെ keyword comment ചെയ്യൂ.", "Thank you! 🙏 എന്ത് സംശയവും DM ചെയ്യാം."];
const CREPLY_SYS = `You reply publicly to an Instagram comment for @rejectionlist.kerala, a Kerala team that helps with company registration, GST registration and investor agreements. Write ONE friendly reply, 1-2 short sentences, under 180 characters, in the same language and script the commenter used (Malayalam script, Manglish or English). Warm, a little humour, relevant to their comment and the post. Sometimes (not always) invite them to comment the post's keyword (given below) for the free guide. No selling at all: never say our team can help, secure, handle or do anything for them, never mention services, price, fee, cost, discount, offer, "cheap" or "affordable". Never give legal facts, rules, numbers or timelines. Always finish your sentences: a short complete reply is better than a long one. Never say you are human, AI, a bot or an assistant. If you use an abbreviation, add a few plain words saying what it is. Output only the reply text, no quotes.`;
const pick = a => a[Math.floor(Math.random() * a.length)];
function commentKind(text) {   // "spam" | "emoji" (emoji/punctuation/tags only) | "text"
  const t = String(text || "");
  if (/https?:\/\/|www\.|\b[a-z0-9-]+\.(com|in|net|org|ly|io|me|link|xyz)\b|promot|collab|follower|onlyfans|crypto|bitcoin|forex|giveaway|earn (money|\$|₹)|check (my|our) (page|profile|bio)|dm (me|us) for/i.test(t)) return "spam";
  const bare = t.replace(/@[\w.]+/g, "");
  if (!/^[\p{P}\p{S}\p{Extended_Pictographic}\p{M}\s\u200c\u200d\ufe0f]*$/u.test(bare)) return "text";
  return /[?？¿🤔]/u.test(bare) ? "question" : "emoji";
}
function wholeSentences(t) {   // keep only complete sentences; "" if none, so the caller falls back to a fixed reply
  t = String(t || "").trim(); if (!t) return "";
  const end = /([.!?।…]|\p{Extended_Pictographic}|\uFE0F)["')\s]*$/u; if (end.test(t)) return t;
  const m = [...t.matchAll(/[.!?।…]|\p{Extended_Pictographic}/gu)]; const last = m.length ? m[m.length - 1] : null;
  return last && last.index > 8 ? t.slice(0, last.index + last[0].length).trim() : "";
}
function cleanReply(s) {   // sanitise AI output; "" when unusable so the caller falls back
  let t = String(s || "").replace(/^\s*(reply|response|answer)\s*:\s*/i, "").replace(/["“”«»]/g, "").replace(/^['‘’`\s]+|['‘’`\s]+$/g, "").replace(/@[\w.]+/g, "").replace(/\s+/g, " ").trim();
  if (!t || /₹|\brs\.?\s*\d|\binr\b|price|\bfees?\b|\bcost|charge|discount|\boffer|cheap|afford|budget|lakh|\d{3,}|section\s*\d|\bact\b|\b(ai|bot|chatbot|chatgpt|assistant|automated|language model|human)\b|ഫീസ്|രൂപ|ചാർജ്|വില/i.test(t)) return "";
  t = wholeSentences(t);   // 29 Nov: never post a reply cut mid-sentence
  if (t.length > 200) { t = t.slice(0, 200); const c = Math.max(t.lastIndexOf(". "), t.lastIndexOf("! "), t.lastIndexOf("? ")); t = c > 40 ? t.slice(0, c + 1) : t.replace(/\s+\S*$/, "") + "…"; }
  return t.length >= 2 ? t : "";
}
// Thanks / appreciation comments (27 Nov: "Thank u🙌" from @dev_onthe.move under his own thank-you reel thx03 got
// "നന്ദി, ... START എന്ന് കമന്റ് ..."): a warm reply with no keyword CTA; on a thanks / correction reel, or one that names
// the commenter (collab or @ in the caption), a personal reply.
const THANKS_W = /\b(thanks?|thank\s*(you|u|yu|q)|thanku|thankyou|thanx|thnx|thnks|thnk\s*u|thx|tnx|tq|ty|tysm|nanni|nandi|nandri|super|superb|great|nice|awesome|excellent|helpful|useful|informative|well (done|said)|love (it|this|u)|adipoli|kidu|polichu|poli)\b|നന്ദി|താങ്ക്സ്|അടിപൊളി|കിടു|സൂപ്പർ|ഉപകാരം/i;
const THANKS_NOT = /\b(how|what|why|when|where|which|can|could|need|want|help|price|doubt|venam|venom|engane|enthaa?|ethra|but|wrong|not)\b|എങ്ങനെ|എന്ത്|വേണം|സഹായം|എത്ര|പക്ഷേ/i;
const CORR_SHORT = /\b(wrong|incorrect|mistake|not (correct|true|right)|outdated|thett\w*|sheriyalla|shariyalla)\b|തെറ്റ്|ശരിയല്ല/i;
function isThanks(text) {
  const t = normKw(text); if (/[?？]/.test(t)) return false;
  return realWords(t).length <= 6 && THANKS_W.test(t) && !THANKS_NOT.test(t);
}
const CREPLY_THX = ["Thank you! 🙌", "Thanks a lot! 🙏 Glad it helped.", "Thank you so much 😊🙏", "Means a lot, thank you! 🙌"];
const CREPLY_THX_ML = ["നന്ദി! 🙌", "വളരെ സന്തോഷം, നന്ദി! 😊🙏", "ഒരുപാട് നന്ദി! 🙏"];
const CREPLY_THX_MG = ["Nanni! 🙌", "Orupaadu nanni 😊🙏", "Valare santhosham, nanni! 🙏"];
function postKw(it) {   // the keyword of the reel's own topic; none on thanks / correction / news reels
  if (!it || ["thanks", "correction", "news", "opportunity"].includes(it.theme)) return "";
  return it.base || Object.keys(KW_TOPIC).find(k => KW_TOPIC[k] === topicOf(it)) || "";
}
function pickCommentReply(text, kind, it, user, thx) {   // fixed reply, or "" = ask the AI
  const lc = (user || "").toLowerCase(), special = ["thanks", "correction"].includes(it?.theme);
  const named = !!lc && ((it?.collab || []).some(x => String(x).replace(/^@/, "").toLowerCase() === lc) || (it?.caption || "").toLowerCase().includes("@" + lc));
  if (thx && (named || special)) {
    const at = user ? ` @${user}` : "";
    if (named || it.theme === "thanks") return named ? `നന്ദി${at}! നിങ്ങളുടെ നിർദേശം കൊണ്ടാണ് ഇത് ചെയ്തത് 🙏 Thank you for the idea!`
      : `നന്ദി${at}! 🙏 നിങ്ങളുടെ നിർദേശങ്ങളാണ് ഞങ്ങളെ മെച്ചപ്പെടുത്തുന്നത്. Thank you for watching!`;
    return `നന്ദി${at}! 🙏 തിരുത്തൽ ശ്രദ്ധിച്ചതിന് നന്ദി. Thanks for checking the correction!`;
  }
  if (kind === "emoji") return pick(CREPLY_EMOJI);
  if (kind === "question") return (!it || postKw(it)) ? pick(/[\u0D00-\u0D7F]/.test(text) ? CREPLY_Q_ML : CREPLY_Q) : CREPLY_Q[1];
  if (thx) return pick(/[\u0D00-\u0D7F]/.test(text) ? CREPLY_THX_ML : /\b(nanni|nandi|nandri|adipoli|kidu|polichu|poli)\b/i.test(text) ? CREPLY_THX_MG : CREPLY_THX);
  return "";
}
async function commentReply(env, c, item) {   // c = webhook comment value; never called for our own comments
  const kind = commentKind(c.text); if (kind === "spam") { await log(env, `comment skipped (spam): @${c.from?.username || "?"}`); return; }
  const ck = `creply:${IST().toISOString().slice(0, 10)}`; const n = +(await env.STATE.get(ck) || 0);
  if (n >= CREPLY_CAP) { if (n === CREPLY_CAP) { await env.STATE.put(ck, String(n + 1), { expirationTtl: 172800 }); await log(env, `comment reply cap (${CREPLY_CAP}/day) reached`); } return; }
  const uk = `cru:${IST().toISOString().slice(0, 10)}:${c.from?.id || c.from?.username || "?"}`; const un = +(await env.STATE.get(uk) || 0);
  if (un >= 2) return;   // at most 2 replies per person per day, so a "thanks" exchange can't go back and forth
  const ml = /[\u0D00-\u0D7F]/.test(c.text);
  const u = c.from?.username;
  const thx = kind === "emoji" ? /[🙏🙌❤♥👏👍💯🔥😍🥰🤩💐💖💕]/u.test(c.text) : kind === "text" && isThanks(c.text);
  let it = null; if (kind === "text" || thx) { try { const mf = await manifest(env); it = [...(mf.items || []), ...(mf.carousels || []), ...(mf.posters || [])].find(i => i.id === item) || null; } catch (e0) {} }
  let msg = pickCommentReply(c.text, kind, it, u, thx);
  const realQ = kind === "text" && !thx && QWORDS.test(c.text) && realWords(c.text).length >= 4;
  if (realQ) {   // 9 Dec: a real doubt ("Experience letter ... 1 year ...?") got "നന്ദി! 🙌". Answer it, and save it as a reel idea
    msg = noNumber(await geminiAsk(env, CQ_SYS + (ml ? "\n" + ML_STYLE : ""), `Post: ${(it?.caption || "").split("\n")[0].slice(0, 120)}\nComment: ${c.text.slice(0, 300)}`)) || (ml ? "ചോദിച്ചതിന് നന്ദി, നല്ല ചോദ്യം! 🙏 ഓരോ case അനുസരിച്ച് മാറാം. DM ചെയ്താൽ നിങ്ങളുടെ കാര്യം നോക്കി കൃത്യമായി പറഞ്ഞുതരാം 🙂 ഇതിനെ കുറിച്ച് ഒരു reel-ഉം ഉടൻ വരും." : "Thanks for asking, great question! 🙏 It depends a bit on the case. DM us and we'll check yours properly 🙂 A reel on this is coming soon too.");
    try { const cr = await kv(env, "content_requests", []); cr.push({ u: u || "", text: c.text.slice(0, 300), t: IST().toISOString().slice(0, 10), from: "comment" }); await kvPut(env, "content_requests", cr.slice(-100)); } catch (e) {}
    await discord(env, `❓ Question in comments from @${u || "?"}: "${c.text.slice(0, 200)}"\nAnswered in the comment and added to reel ideas.`);
  }
  if (!msg) {   // a real comment that isn't plain thanks: AI reply about what they said and the post
    const hook = (it?.caption || "").split("\n")[0].replace(/["“”]/g, "").trim(), point = it?.point || "", kwBase = postKw(it);
    try { const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [{ role: "system", content: CREPLY_SYS },
      { role: "user", content: `Post hook: ${hook.slice(0, 120) || "?"}\nPost point: ${point.slice(0, 200) || "?"}\nPost keyword: ${kwBase || "none (do not mention any keyword, guide or DM)"}\nComment: ${c.text.slice(0, 300)}` }], max_tokens: ml ? 320 : 120 });   // 29 Nov: 90 tokens cut Malayalam replies mid-word
      msg = cleanReply(r.response); if ((msg.toUpperCase().match(/[A-Z]{3,}/g) || []).some(w => KEYWORDS.includes(w) && w !== kwBase)) msg = "";   // AI named another keyword (e.g. START under an FSSAI reel)
    } catch (e) { await log(env, `AI unavailable for comment reply: ${String(e.message).slice(0, 80)}`); }
    if (!msg) msg = kwBase ? pick(ml ? CREPLY_ML : CREPLY_EN) : (ml ? "നന്ദി! 🙌" : "Thank you! 🙌");
  }
  // Instagram only takes replies on top-level comments: answer a thread reply under its parent, tagging them
  const target = c.parent_id || c.id; if (c.parent_id && u && !msg.includes(`@${u}`)) msg = `@${u} ${msg}`;
  try { await graph(env, `${target}/replies`, { message: msg }); await env.STATE.put(ck, String(n + 1), { expirationTtl: 172800 }); await env.STATE.put(uk, String(un + 1), { expirationTtl: 172800 }); await log(env, `comment reply: @${u || c.from?.id || "?"}`); }
  catch (e) { await log(env, `comment reply failed: ${e.message}`); }
}
const STORY_THANKS = "Thanks a lot for sharing us in your story! 🙌 If you or a friend need help with company registration, GST registration or an investor agreement, just reply here.";
async function storyMention(env, uid) {   // one thank-you DM per person per 7 days; not a lead message
  if (!uid || await env.STATE.get(`sm:${uid}`)) return;
  try { await sendDM(env, uid, STORY_THANKS); await env.STATE.put(`sm:${uid}`, "1", { expirationTtl: 7 * 86400 });
    const th = await kv(env, `t:${uid}`, []); th.push({ role: "assistant", content: STORY_THANKS }); await kvPut(env, `t:${uid}`, th);   // so a reply continues naturally
    await log(env, `story mention thanks: ${uid}`); }
  catch (e) { await log(env, `story mention thanks failed: ${e.message}`); }
}
const FOLLOW_ASK = "Almost there! 🙌 Please follow @rejectionlist.kerala (we share useful tips every day on company registration, GST and investor agreements), then tap the button below and we'll send it right away.";
const FOLLOW_ASK_ML = "ഏതാണ്ട് റെഡി! 🙌 ആദ്യം @rejectionlist.kerala follow ചെയ്യൂ (കമ്പനി രജിസ്ട്രേഷൻ, GST, investor agreements എന്നിവയെക്കുറിച്ച് ദിവസവും ഉപകാരമുള്ള tips ഇടാറുണ്ട്). എന്നിട്ട് താഴെയുള്ള button tap ചെയ്യൂ, ഉടനെ അയച്ചു തരാം.";
const FOLLOW_RECHECK_ML = "ഹ്മ്, നിങ്ങളുടെ follow ഇതുവരെ കാണുന്നില്ല 🤔 Profile തുറന്ന് Follow tap ചെയ്ത്, വീണ്ടും button tap ചെയ്യൂ.";
const FOLLOW_RECHECK = "Hmm, we can't see your follow yet 🤔 Open our profile, tap Follow, then tap the button again.";
const NEXT_BUTTONS = ["Check my case", "Which type suits me?", "Documents needed"];
const NEXT = { co: NEXT_BUTTONS, gst: ["Check my case", "Do I need GST?", "GST documents"], inv: ["Check my case", "I'm raising funds", "I'm investing"],
  sui: ["Check my case", "Am I eligible?", "What do I get?"], ...Object.fromEntries(Object.entries(NEWT).map(([t, c]) => [t, c.next])), ud: ["Check my case", "Micro, small or medium?", "Late payments?"], sk: ["Check my case", "Am I eligible?", "Which grants?"] };
async function itemTopic(env, item) { try { const mf = await manifest(env); const it = [...(mf.items || []), ...(mf.carousels || []), ...(mf.posters || []), ...(mf.stories || [])].find(i => i.id === item); return it?.topic || (it?.reel ? topicOf((mf.items || []).find(i => i.id === it.reel)) : "co"); } catch (e) { return "co"; } }
// First private reply is short and asks for a reply: a reply moves the chat into their main inbox,
// then the full resource (KEYWORD_REPLY) follows.
const BASE = "https://blueshell-autopilot.__CF_SUBDOMAIN__.workers.dev";
function directReply(env, kw, item, hook, point, ml = false) {   // one DM: the post's takeaway + the full resource, ending with the first question (details are collected in DM)
  let body = KEYWORD_REPLY[kw].replace(/^Here you go!\s*/, "");
  const head = ml ? "ഹായ്! 👋 കമന്റിന് നന്ദി. നിങ്ങൾ ചോദിച്ചത് ഇതാ:" : hook ? `Hi! 👋 You commented on our post “${hook.slice(0, 70)}”. Here's what you asked for:` : "Hi! 👋 Thanks for your comment. Here's what you asked for:";
  if (point) body = `📌 From this post: ${point.slice(0, 160)}\n\n${body}`;
  return `${head}\n\n${body}`.slice(0, 990);
}
const esc = v => String(v || "").replace(/[<>&"]/g, c => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;" }[c])).slice(0, 300);
function talkPage(k, i, done) {
  const css = "font-family:system-ui,sans-serif;max-width:480px;margin:0 auto;padding:20px;line-height:1.5;color:#1a1a1a";
  if (done) return `<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Thank you</title><body style="${css}"><h2>Thank you! 🙌</h2><p>Our team will call you soon in the language you chose.</p><p>നന്ദി! ഞങ്ങളുടെ ടീം ഉടൻ നിങ്ങളെ വിളിക്കും.</p><p>@rejectionlist.kerala</p></body>`;
  const sel = (n, label, opts) => `<label>${label}<select name=${n} required style="width:100%;padding:10px;margin:4px 0 14px;font-size:16px"><option value="">Select</option>${opts.map(o => `<option>${o}</option>`).join("")}</select></label>`;
  const inp = (n, label, extra = "") => `<label>${label}<input name=${n} ${extra} style="width:100%;padding:10px;margin:4px 0 14px;font-size:16px;box-sizing:border-box"></label>`;
  return `<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Rejection List Kerala</title><body style="${css}">
<h2>Company registration: get a call from our team</h2><p>കമ്പനി രജിസ്ട്രേഷനെക്കുറിച്ച് ഞങ്ങളുടെ ടീം നിങ്ങളെ വിളിക്കും. 30 സെക്കൻഡ് മതി.</p>
<form method=post action="/talk"><input type=hidden name=k value="${esc(k)}"><input type=hidden name=i value="${esc(i)}"><input name=website style="display:none" tabindex=-1 autocomplete=off>
${inp("name", "Your name / പേര്", "required maxlength=60")}${inp("phone", "Phone (WhatsApp) / ഫോൺ നമ്പർ", "required type=tel pattern='[0-9+ ]{10,15}' maxlength=15")}
${sel("language", "Call me in / ഏത് ഭാഷയിൽ സംസാരിക്കണം", ["Malayalam", "English"])}
${inp("business", "What is your business? / എന്താണ് ബിസിനസ്?", "required maxlength=200")}
${sel("stage", "Where are you now? / ഇപ്പോൾ എവിടെയാണ്?", ["Already running, getting income", "Have clients / orders waiting", "Just starting", "Only an idea for now", "Company registered, need help after"])}
${sel("founders", "Who is starting it? / ആരൊക്കെ?", ["Just me", "Me with partners", "Family business"])}
${sel("where", "Where do you live? / താമസം", ["Kerala", "Gulf / abroad (NRI)", "Other state in India"])}
${sel("when", "When do you want to register? / എപ്പോൾ?", ["This week", "This month", "In 1 to 3 months", "Not sure yet"])}
<button style="width:100%;padding:14px;font-size:17px;background:#e8590c;color:#fff;border:0;border-radius:8px">Request a call / കോൾ വേണം</button></form>
<p style="font-size:12px;color:#666">We use these details only to call you. <a href="/privacy">Privacy</a></p></body>`;
}
async function talkSubmit(env, f) {
  if (f.get("website")) return;                                     // bots fill the hidden field
  const phone = String(f.get("phone") || "").replace(/[^0-9+]/g, ""); if (phone.replace(/\D/g, "").length < 10) return;
  const stage = String(f.get("stage") || ""), when = String(f.get("when") || "");
  const strong = /running|clients|registered/i.test(stage), soon = /week|month$/i.test(when) || when === "This month";
  const intent = strong && soon ? "high" : strong || soon ? "medium" : "low";
  const fit = strong ? "likely" : /starting/i.test(stage) ? "unclear" : "unlikely";
  const id = "f" + Date.now().toString(36); const item = String(f.get("i") || "direct").slice(0, 60), kw = String(f.get("k") || "").slice(0, 20);
  const lead = { name: esc(f.get("name")), phone, language: esc(f.get("language")), business: esc(f.get("business")), traction: esc(stage), founders: esc(f.get("founders")), nri: /Gulf/.test(String(f.get("where"))), where: esc(f.get("where")), timeline: esc(when), intent, can_afford_30k: fit,
    source_item: item, source_keyword: kw, source_via: "form", status: "new", updated: IST().toISOString().slice(0, 16) };
  const leads = await kv(env, "leads", {}); leads[id] = lead; await kvPut(env, "leads", leads); await bumpPost(env, item, "leads");
  await log(env, `form lead ${id}: ${intent}/${fit} from ${item}`);
  await discord(env, `🔔 **New ${intent.toUpperCase()}-intent lead** (budget fit: ${fit})\n👤 ${lead.name}\n📞 ${phone}  ·  🗣 ${lead.language}\n🏢 ${lead.business}\n📈 ${lead.traction}\n👥 ${lead.founders} · ${lead.where}\n⏱ ${lead.timeline}\n📍 Came from: ${item}${kw ? " (" + kw + ")" : ""}\nLead ID: ${id}\n✅ After your call, tap to record what happened: ${await leadUrl(env, id)}`, true);
}
const KEYWORD_OPENER_ML = "ഹായ്! 👋 കമന്റിന് നന്ദി. നിങ്ങൾ ചോദിച്ച free guide ഇവിടെ അയച്ചു തരട്ടെ? താഴെയുള്ള button tap ചെയ്യൂ.";

// ---- Language choice (6 Dec, owner): the first DM asks English or Malayalam; they can switch any time ("in English please" / "മലയാളത്തിൽ")
const LANG_BTNS = ["English", "മലയാളം"];
const LANG_PICK = t => /^\s*english\s*$/i.test(t) ? "en" : /^\s*(മലയാളം|malayalam)\s*$/i.test(t) ? "ml" : null;   // the two buttons (exact)
const LANG_SWITCH = t => /\b(in|to|use|speak|reply in|send in)\s+english\b|\benglish\s+(please|pls|plz|mathi|venam)\b|ഇംഗ്ലീഷിൽ|ഇംഗ്ലീഷ് മതി/i.test(t) ? "en"
  : /\b(in|to|use|speak|reply in|send in)\s+malayalam\b|\bmalayalam\s+(please|pls|plz|mathi|venam)\b|മലയാളത്തിൽ|മലയാളം മതി/i.test(t) ? "ml" : null;
function guideFor(kw, lang) { const g = (lang === "ml" && GUIDES_ML[kw]) || KEYWORD_REPLY[kw]; return g && !/Official source:/.test(g) ? g + srcLine(KW_TOPIC[kw], lang === "ml") : g; }
const KEYWORD_OPENER = {
  START: "Hi! 👋 Thanks for your comment. Want a quick guide on which company type suits you: OPC, Private Limited or LLP? Tap the button below.",
  NAME: "Hi! 👋 Thanks for your comment. Want our tips to keep your company name from getting rejected? Tap the button below.",
  AFTER: "Hi! 👋 Thanks for your comment. Want the checklist for the first 180 days after registration? Tap the button below.",
  CHECKLIST: "Hi! 👋 Thanks for your comment. Want the list of documents you need for registration? Tap the button below.",
  GST: "Hi! 👋 Thanks for your comment. Want our quick guide on when you need GST registration? Tap the button below.",
  LIMIT: "Hi! 👋 Thanks for your comment. Want the GST turnover limits and the cases where GST is needed from day one? Tap the button below.",
  PENALTY: "Hi! 👋 Thanks for your comment. Want the list of GST penalties and late fees to avoid? Tap the button below.",
  INVEST: "Hi! 👋 Thanks for your comment. Want our checklist of the agreements to sign before money comes in? Tap the button below.",
  TERMSHEET: "Hi! 👋 Thanks for your comment. Want our guide on what a term sheet binds you to? Tap the button below.",
  FUNDING: "Hi! 👋 Thanks for your comment. Want the legal steps after an investor says yes? Tap the button below.",
  DPIIT: "Hi! 👋 Thanks for your comment. Want our quick check on whether your startup can get Startup India (DPIIT) recognition? Tap the button below.",
  BENEFITS: "Hi! 👋 Thanks for your comment. Want the list of what DPIIT recognition actually opens up? Tap the button below.",
  ...Object.fromEntries(Object.values(NEWT).flatMap(c => Object.entries(c.kws).map(([k, v]) => [k, `Hi! 👋 Thanks for your comment. ${v[0]} Tap the button below.`]))),
  UDYAM: "Hi! 👋 Thanks for your comment. Want our quick guide to Udyam (MSME) registration and what it protects? Tap the button below.",
  MSME: "Hi! 👋 Thanks for your comment. Want to know if your business is micro, small or medium under the new limits? Tap the button below.",
  KSUM: "Hi! 👋 Thanks for your comment. Want our guide to the Kerala Startup Mission Unique ID? Tap the button below.",
  GRANT: "Hi! 👋 Thanks for your comment. Want the checklist you need before applying for a KSUM grant? Tap the button below.",
};
const KEYWORD_REPLY = {
  START: "Here you go!\n\nIn short:\n• Starting alone: OPC (One Person Company)\n• 2+ founders, may raise funding later: Private Limited\n• Partners, no funding plans: LLP is also an option\n\nWe'll help you pick the right one. What does your business do?",
  NAME: "Here you go! How to keep your company name from being rejected:\n\n1. It must not be similar (even in sound) to an existing company or LLP name\n2. It must not clash with a registered trademark\n3. Words like Bank or Insurance need special approval\n4. Keep 2–3 backup names ready\n\nSend us the name you have in mind and we'll give a first review against these rules. Final availability is confirmed when the application is filed.",
  AFTER: "Here you go! Your checklist after registration:\n\n✅ Within 30 days: appoint the first auditor\n✅ Open a current account in the company's name\n✅ Within 180 days: file the commencement of business declaration (INC-20A). Missing it means a penalty of Rs 50,000 on the company\n✅ Annual filings every year, even with zero revenue. Late fee of Rs 100 per day per form\n\nHow long ago was your company registered?",
  CHECKLIST: "Here you go! Documents needed for registration:\n\n📄 For each director: PAN, Aadhaar/ID, address proof (bank statement or utility bill), photo\n🏠 For the office: a recent electricity/water bill + owner's NOC (your home works too)\n📝 2–3 company name options\n\nA Private Limited needs at least 2 directors (one must live in India). How many founders are there?",
  GST: "Here you go! When you need GST registration (Kerala):\n\n✅ Turnover above Rs 40 lakh a year for goods, or Rs 20 lakh for services\n✅ From the first sale, whatever the turnover: selling goods to another state, including online to buyers in other states (Amazon, Flipkart, Meesho)\n✅ Below the limit and selling online only within Kerala: a PAN-based enrolment may be enough, if the marketplace allows it\n✅ Anyone can also register voluntarily (many B2B clients ask for your GSTIN)\n\n📄 A proprietor needs: PAN, Aadhaar with its linked mobile, photo, business address proof, bank proof\n\nWhat does your business sell or do?",
  LIMIT: "Here you go! GST limits in Kerala:\n\n📊 Goods: registration needed above Rs 40 lakh turnover a year\n📊 Services: above Rs 20 lakh a year\n⚠️ No limit applies (GST from day one) if you sell goods to other states, including online orders from other states\n🧾 Composition scheme (simpler, lower rate, no input credit): up to Rs 1.5 crore for goods, Rs 50 lakh for services\n\nRoughly how much turnover do you expect this year?",
  PENALTY: "Here you go! GST penalties to avoid:\n\n⚠️ Not registering when you must: the tax you should have collected, 18% interest, and a penalty of Rs 10,000 or 10% of the tax due, whichever is higher\n⚠️ Late GSTR-3B: Rs 50 a day (Rs 20 a day for a nil return), even if there were no sales\n⚠️ Unpaid tax: 18% a year interest\n\nIs your business already GST-registered?",
  INVEST: "Here you go! Before an investor's money comes in:\n\n📝 Term sheet: the agreed terms, mostly non-binding\n📝 Share subscription agreement: the money, the shares, the conditions\n📝 Shareholders' agreement: board seat, share transfer limits, exits\n🏢 Update the company's articles so those rights bind the company\n⏱ Allot shares within 60 days of receiving the money\n\nOnly a private limited company can take equity investment. Are you a founder raising money, or an investor putting money in?",
  TERMSHEET: "Here you go! What a term sheet binds you to:\n\n🔓 Usually NOT binding: valuation, amount, board seats, other commercial terms\n🔒 Usually binding from signing: confidentiality, exclusivity (no talking to other investors for a set period), costs, governing law\n\nRead the exclusivity period carefully before you sign. Are you a founder or an investor?",
  DPIIT: "Here you go! Can your startup get DPIIT (Startup India) recognition?\n\n✅ A private limited company, LLP, registered partnership or cooperative (a proprietorship has to register an entity first)\n✅ Less than 10 years since registration\n✅ Turnover never above Rs 200 crore in any year\n✅ Working on something innovative, or a business model that can scale\n\nWhat does your startup do, and what is new about it?",
  BENEFITS: "Here you go! What DPIIT recognition opens up:\n\n🧾 Rebates on patent and trademark filing fees, and faster examination\n📋 Self-certification under several labour and environment laws\n🏛 Eligibility for many government and state startup schemes, tenders and grants (Kerala's KSUM grants usually ask for it)\n💰 The right to APPLY for the 3-year income tax holiday (section 80-IAC), which is a separate approval\n\nWhat does your startup do, and what is new about it?",
  ...Object.fromEntries(Object.values(NEWT).flatMap(c => Object.entries(c.kws).map(([k, v]) => [k, v[1]]))),
  UDYAM: "Here you go! Udyam (MSME) registration in short:\n\n🆔 The government's MSME registration: Aadhaar-based, with PAN (and GSTIN if you have one), no renewal\n💸 Manufacturing and service micro/small units: buyers must pay within 45 days, or owe compound interest at 3x the RBI bank rate; delays can go to the MSME Samadhaan portal\n🏦 Helps with priority lending, collateral-free loan schemes and government tenders\n🛒 Traders can register too, but only for priority lending (no 45-day protection)\n\nWhat does your business do: manufacturing, a service or trading?",
  MSME: "Here you go! MSME limits since 1 April 2025 (both must be met):\n\n🔹 Micro: investment up to Rs 2.5 crore AND turnover up to Rs 10 crore\n🔹 Small: up to Rs 25 crore AND Rs 100 crore\n🔹 Medium: up to Rs 125 crore AND Rs 500 crore\n\nIf you cross either limit you move up a category. What does your business do: manufacturing, a service or trading?",
  KSUM: "Here you go! The Kerala Startup Mission (KSUM) Unique ID:\n\n🆔 KSUM's grants, incubation, programmes and events are for startups that hold this ID\n🏢 The startup should be registered in Kerala, usually as a private limited company or LLP\n📜 Most KSUM schemes also ask for Startup India (DPIIT) recognition\n\nWhat does your startup do?",
  GRANT: "Here you go! Before you apply for a KSUM grant:\n\n1. Register the startup in Kerala (private limited company or LLP)\n2. Get Startup India (DPIIT) recognition\n3. Get the KSUM Unique ID (KSUM = Kerala Startup Mission, the state's startup agency)\n4. Keep your pitch, prototype and plan for using the money ready\n\nFor the idea grant you may apply before step 1, but the company and Unique ID are needed before any money is released. What does your startup do?",
  FUNDING: "Here you go! Legal steps after an investor says yes:\n\n1. Sign the term sheet\n2. Share subscription + shareholders' agreements\n3. Board and shareholder approvals, offer letter (PAS-4), money into a separate bank account\n4. Allot shares within 60 days, file PAS-3 within 15 days of allotment (the money can be used only after that)\n5. NRI or foreign investor on repatriation basis: report to RBI (FC-GPR) within 30 days of allotment\n\nAre you a founder raising money, or an investor putting money in?",
};

const PAUSED = ["fssai"], PAUSED_UNTIL = Date.parse("2026-11-24T21:30:00Z");   // 24 Nov: FSSAI turnover limits / validity changed 1 Apr 2026; built reels quote the old ones. The 01:00 IST factory run drops the old reels; the pause ends 03:00 IST, before the first slot.
async function postKind(env, what, topic = "co") {
  if ((PAUSED.includes(topic) && Date.now() < PAUSED_UNTIL) || await env.STATE.get(`pause_${topic}`)) { await log(env, `${topic} paused (KV pause_${topic}): slot skipped`); return; }   // e.g. facts being corrected
  const left = await quotaLeft(env);   // never run into Instagram's 24 h limit: skip and log instead
  if (left !== null && left <= 1) { await log(env, `SKIP ${topic} ${what}: Instagram 24 h posting limit nearly used (${left} left)`); await alertOnce(env, "quota", `⚠️ Instagram's 24-hour posting limit is nearly used; skipped a ${TOPICS[topic].label} ${what}. Planned volume will be lowered by the monitor if this repeats.`); return; }
  return what === "reel" || what === "tip" || what === "news" ? postReel(env, topic, what) : what === "story" ? postStory(env, topic) : what === "poster" ? postPoster(env, topic) : postCarousel(env, topic);
}

// 5 Dec: one-off TEST STORY (owner asked): a reply-bait story ("reply START"), posted once at the hour most followers are online.
// Replies arrive as DMs and go through the normal keyword bot (START = company-type guide). After ~23 h its numbers go to Discord.
const TEST_STORY = { id: "test_start_1205", day: "2026-12-05", url: "https://raw.githubusercontent.com/shaazamaanshaji01-code/blueshell-reels/main/ops/stories/test_start_2026-12.jpg" };
async function testStory(env) {
  const ts = TEST_STORY, k = "teststory:" + ts.id, now = Date.now(), ist = IST(), day = ist.toISOString().slice(0, 10);
  let st = await kv(env, k, null);
  if (!st) {
    if (day < ts.day) return;
    // online_followers: followers online per hour over the last 30 days (Meta reports the hours in Pacific time; IST = PT + 13.5 h in December)
    const byIst = {}; let src = "Instagram follower activity";
    try { const r = await graph(env, `${env.IG_USER_ID}/insights`, { metric: "online_followers", period: "lifetime" }, "GET");
      for (const v of r.data?.[0]?.values || []) for (const [h, n] of Object.entries(v.value || {})) { const x = Math.floor((+h * 60 + 13.5 * 60) / 60) % 24; byIst[x] = (byIst[x] || 0) + (+n || 0); } } catch (e) {}
    const nowMin = ist.getUTCHours() * 60 + ist.getUTCMinutes();
    let hours = Object.keys(byIst).map(Number).filter(h => h >= 8 && h <= 22 && h * 60 + 30 >= nowMin + 15).sort((a, b) => byIst[b] - byIst[a]);
    if (!hours.length) { src = "default evening peak (Kerala 8:30 pm = Gulf 7 pm)"; hours = [20].filter(h => h * 60 + 30 >= nowMin + 15); }
    if (!hours.length) hours = [Math.min(22, Math.floor((nowMin + 20) / 60))];
    const h = hours[0], at = Date.parse(day + "T00:00:00Z") - 5.5 * 3600e3 + (h * 60 + 30) * 60e3;
    st = { at, ist: `${h}:30`, src, top: Object.entries(byIst).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([x]) => `${x}:00`) };
    await kvPut(env, k, st); await log(env, `test story scheduled ${st.ist} IST (${src})`);
    await discord(env, `🧪 Test story scheduled for **${st.ist} IST** today (${src}${st.top.length ? `; busiest hours: ${st.top.join(", ")}` : ""}). It asks people to reply START; replies get the company-type guide by DM. Results in ~23 h.`);
    return;
  }
  if (!st.media && now >= st.at) {
    if (st.tries >= 3) return; st.tries = (st.tries || 0) + 1; await kvPut(env, k, st);
    let f0 = null; try { f0 = (await graph(env, env.IG_USER_ID, { fields: "followers_count" }, "GET")).followers_count; } catch (e) {}
    const c = await graph(env, `${env.IG_USER_ID}/media`, { media_type: "STORIES", image_url: ts.url });
    await waitReady(env, c.id); const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
    st.media = pub.id; st.posted = now; st.f0 = f0; await kvPut(env, k, st);
    const posted = await kv(env, "posted", {}); posted[ts.id] = { media: pub.id, t: now, topic: "co", kind: "story", segment: null, story_kind: "test" }; await kvPut(env, "posted", posted);
    await log(env, `test story posted ${pub.id}`); await discord(env, `🧪 Test story is live (reply-START story). Results in ~23 h.`); return;
  }
  if (st.media && !st.done && now >= st.posted + 23 * 3600e3) {
    st.done = 1; await kvPut(env, k, st);
    let m = {}; try { m = await storyInsights(env, st.media); } catch (e) { m.error = e.message.slice(0, 80); }
    let f1 = null; try { f1 = (await graph(env, env.IG_USER_ID, { fields: "followers_count" }, "GET")).followers_count; } catch (e) {}
    st.result = { ...m, followers_before: st.f0, followers_after: f1 }; await kvPut(env, k, st);
    const n = x => (x === undefined || x === null ? "?" : x);
    await discord(env, `🧪 **Test story results (23 h)**\nReach (people who saw it): ${n(m.reach)}\nViews: ${n(m.views)}\nReplies (DMs): ${n(m.replies)}\nShares: ${n(m.shares)}\nProfile visits from it: ${n(m.profile_visits)}\nNew follows from it: ${n(m.follows)}\nFollowers ${n(st.f0)} → ${n(f1)} (all sources, same 23 h)${m.error ? "\n(insights error: " + m.error + ")" : ""}\nAny lead from a reply shows up in the normal lead alerts.`);
    await log(env, `test story results ${JSON.stringify(st.result)}`);
    await storyDecision(env, "test", m);
  }
}

// ---- reply stories (5 Dec, owner): after the test, one reply-bait story a day at 20:30 IST if people reply ----
// Strong = 5+ replies or 3+ follows. Weak test -> one retest next day with the "name" design at 21:15; weak again -> off.
// While on: designs rotate; each runs twice, then the best (replies + 2*follows per reach) gets 7 days in 10, others 3.
const RS_BASE = "https://raw.githubusercontent.com/shaazamaanshaji01-code/blueshell-reels/main/ops/stories";
const RS = ["start", "name", "gst", "checklist", "udyam", "dpiit", "ksum"];
const rsStrong = m => (+m.replies || 0) >= 5 || (+m.follows || 0) >= 3;
async function storyDecision(env, which, m) {
  if (m.error && !(+m.replies)) { await discord(env, `ℹ️ Story ${which}: Instagram didn't give its numbers (${m.error}). Using the DM replies the bot counted instead (${+m.replies || 0}).`); }
  const strong = rsStrong(m);
  if (strong) { await env.STATE.put("reply_stories", "on"); await discord(env, `✅ Story ${which === "test" ? "test" : "retest"} worked (${m.replies ?? 0} replies, ${m.follows ?? 0} follows). From tomorrow one reply story posts daily at 8:30 pm IST, rotating 7 designs (START, NAME, GST, CHECKLIST, UDYAM, DPIIT, KSUM); the best ones get more days. One reel a day gives its slot.`); return; }
  if (which === "test") { await kvPut(env, "rs_retest", { at: Date.parse(IST(new Date(Date.now() + 86400e3)).toISOString().slice(0, 10) + "T00:00:00Z") - 5.5 * 3600e3 + (21 * 60 + 15) * 60e3 }); await discord(env, `🔁 Story test was weak (${m.replies ?? 0} replies, ${m.follows ?? 0} follows). Retesting tomorrow at 9:15 pm IST with a different hook ("company name rejected? reply NAME").`); return; }
  await env.STATE.put("reply_stories", "off"); await discord(env, `⏸️ Story retest was also weak (${m.replies ?? 0} replies, ${m.follows ?? 0} follows). Reply stories stay off; all slots stay with reels. Claude's Thursday check will look at it.`);
}
async function storyInsights(env, media) {   // 6 Dec: one metric at a time (a single refused metric made the whole call fail with #10), plus our own DM count
  const m = {};
  for (const k of ["reach", "views", "replies", "shares", "total_interactions", "follows", "profile_visits", "navigation"]) {
    try { const r = await graph(env, `${media}/insights`, { metric: k }, "GET"); const x = (r.data || [])[0]; if (x) m[k] = x.values?.[0]?.value ?? x.total_value?.value ?? 0; } catch (e) { m._refused = [...(m._refused || []), k]; }
  }
  const own = +(await env.STATE.get(`srep:${media}`) || 0); m.replies = Math.max(+m.replies || 0, own); m.dm_replies_counted = own;
  if (!("reach" in m) && !own) m.error = "Instagram gave no story numbers (" + (m._refused || []).join(", ") + ")";
  return m;
}
async function postReplyStory(env, design) {
  const c = await graph(env, `${env.IG_USER_ID}/media`, { media_type: "STORIES", image_url: `${RS_BASE}/rs_${design}.jpg` });
  await waitReady(env, c.id); const pub = await graph(env, `${env.IG_USER_ID}/media_publish`, { creation_id: c.id });
  const id = `rs_${design}_${IST().toISOString().slice(0, 10)}`;
  const posted = await kv(env, "posted", {}); posted[id] = { media: pub.id, t: Date.now(), topic: "co", kind: "story", segment: null, story_kind: "reply", theme: "story_" + design }; await kvPut(env, "posted", posted);
  return pub.id;
}
async function replyStories(env) {
  const now = Date.now(), ist = IST(), day = ist.toISOString().slice(0, 10), nm = ist.getUTCHours() * 60 + ist.getUTCMinutes();
  const H = await kv(env, "rs_hist", []);
  // results ~23 h after each story (retest result decides on/off)
  for (const x of H) if (!x.res && now >= x.t + 23 * 3600e3 && !x.tried) {
    x.tried = 1; await kvPut(env, "rs_hist", H);
    try { x.res = await storyInsights(env, x.media); } catch (e) { x.res = { error: e.message.slice(0, 60) }; }
    await kvPut(env, "rs_hist", H); await log(env, `reply story ${x.design} ${x.day}: ${JSON.stringify(x.res)}`);
    if (x.retest) await storyDecision(env, "retest", x.res);
    return;
  }
  const rt = await kv(env, "rs_retest", null);
  if (rt && now >= rt.at) { await env.STATE.delete("rs_retest"); const media = await postReplyStory(env, "name"); H.push({ day, design: "name", media, t: now, retest: 1 }); await kvPut(env, "rs_hist", H); await log(env, "reply story retest posted"); return; }
  if ((await env.STATE.get("reply_stories")) !== "on" || nm < 20 * 60 + 30 || nm > 21 * 60 + 30 || H.some(x => x.day === day)) return;
  if (await env.STATE.get(`rs_lock:${day}`)) return; await env.STATE.put(`rs_lock:${day}`, "1", { expirationTtl: 172800 });
  const runs = d => H.filter(x => x.design === d).length;
  const score = d => { const L = H.filter(x => x.design === d && x.res && !x.res.error); const r = L.reduce((a, x) => a + (+x.res.reach || 0), 0); return L.reduce((a, x) => a + (+x.res.replies || 0) + 2 * (+x.res.follows || 0), 0) / Math.max(r, 1); };
  let design = RS.find(d => runs(d) < 2);
  if (!design) { const dn = Math.floor(Date.parse(day) / 86400e3), best = [...RS].sort((a, b) => score(b) - score(a)); design = dn % 10 < 7 ? best[0] : best[1 + dn % (RS.length - 1)]; }
  try { const media = await postReplyStory(env, design); H.push({ day, design, media, t: now }); await kvPut(env, "rs_hist", H.slice(-120)); await log(env, `reply story ${design} posted`); }
  catch (e) { await log(env, `ERROR reply story: ${e.message.slice(0, 90)}`); }
}

// ---- DM digest (5 Dec): anonymised conversations of the last N days, for the weekly AI review (learning from real questions) ----
function anon(t, names) {
  let x = String(t || "").replace(/https?:\/\/\S+/g, "[link]").replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, "[email]").replace(/@[\w.]{2,}/g, "[handle]").replace(/\+?\d[\d\s-]{5,}\d/g, "[number]");
  for (const n of names) if (n && n.length > 2) x = x.split(n).join("[name]");
  return x.slice(0, 500);
}
async function dmDigest(env, days = 8) {
  const cut = Date.now() - days * 86400e3, out = []; let cursor, seen = 0;
  do {
    const L = await env.STATE.list({ prefix: "m:", cursor }); cursor = L.list_complete ? null : L.cursor;
    for (const k of L.keys) {
      if (seen >= +(env.DMD_SCAN || 250) || out.length >= 80) { cursor = null; break; } seen++;
      const meta = await kv(env, k.name, null); if (!meta) continue;
      const nums = JSON.stringify(meta).match(/\b1[78]\d{11}\b/g) || []; if (!nums.some(n => +n >= cut)) continue;
      const th = await kv(env, `t:${k.name.slice(2)}`, []); if (!th.length) continue;
      const names = [meta.name, meta.username, meta.full_name].filter(Boolean).flatMap(n => [n, ...String(n).split(/\s+/)]);
      out.push({ via: [...new Set((meta.sources || []).map(s => s.via))].slice(0, 4), topic: meta.topic || null, kw: Object.keys(meta.served_kw || {}).slice(0, 5), lead: !!(meta.phone || meta.lead || meta.number), turns: th.slice(-30).map(m => ({ r: m.role === "user" ? "user" : "bot", c: anon(m.content, names) })) });
    }
  } while (cursor);
  return { days, conversations: out.length, scanned: seen, items: out };
}

// ---------------- entry points ----------------
async function repairByHand(env) {   // one-time (30 Nov): undo "guide already sent by hand" marks that came from another person's chat
  if (await env.STATE.get("fix_byhand_1130")) return; await env.STATE.put("fix_byhand_1130", "running");
  const cutoff = Date.parse("2026-11-29T14:00:00Z"); let cursor, fixed = [];
  do {
    const L = await env.STATE.list({ prefix: "m:", cursor }); cursor = L.list_complete ? null : L.cursor;
    for (const k of L.keys) {
      const uid = k.name.slice(2); const meta = await kv(env, k.name, null); if (!meta?.served_kw) continue;
      const thread = await kv(env, `t:${uid}`, []);
      const inThread = kw => thread.some(m => m.role === "assistant" && m.content.toLowerCase().includes(KEYWORD_REPLY[kw].replace(/^Here you go!\s*/, "").slice(0, 40).toLowerCase()));
      const recent = Object.entries(meta.served_kw).filter(([kw, t]) => t > cutoff && KEYWORD_REPLY[kw]);
      if (!recent.length || recent.every(([kw]) => inThread(kw))) continue;
      const real = await sentByHand(env, uid, KEYWORD_REPLY[recent[0][0]], {});
      if (real) continue;                                                   // a genuine paste in THIS chat: leave it
      const missing = recent.filter(([kw]) => !inThread(kw)).sort((a, b) => a[1] - b[1]).map(([kw]) => kw);   // marked as sent, but never sent in THIS chat
      const back = missing[0]; if (!back) continue;
      const tBack = meta.served_kw[back];   // the old check marked the pending guide AND the pasted guide in the same instant: both are wrong
      for (const [kw, t] of recent) if (missing.includes(kw) || t === tBack) delete meta.served_kw[kw];
      const foreign = Object.entries(KEYWORD_REPLY).filter(([kw]) => !meta.served_kw[kw]).map(([, g]) => g.replace(/^Here you go!\s*/, "").slice(0, 40).toLowerCase());
      const clean = thread.filter(m => !(m.role === "assistant" && foreign.some(p => m.content.toLowerCase().includes(p))));   // drop guide texts copied in from another person's chat
      meta.pending_kw = back; meta.topic = KW_TOPIC[back] || meta.topic; meta.follow_asks = 2;   // send without the follow gate
      await kvPut(env, k.name, meta);
      if (meta.last_in && Date.now() - meta.last_in < 23 * 3600e3) {            // inside Instagram's 24 h window: deliver what they asked for now
        const out = "Sorry for the mix-up in our last message! 🙏 " + KEYWORD_REPLY[back].replace(/^Here you go!\s*/, "Here is your guide:\n\n");
        try { await sendDM(env, uid, out, NEXT[KW_TOPIC[back]] || []); clean.push({ role: "assistant", content: out });
          meta.served_kw = { ...(meta.served_kw || {}), [back]: Date.now() }; delete meta.pending_kw; meta.served = true; await kvPut(env, k.name, meta); } catch (e) {}
      }
      await kvPut(env, `t:${uid}`, clean); fixed.push(`@${meta.username || uid} ${back}`);
    }
  } while (cursor);
  await env.STATE.put("fix_byhand_1130", "done");
  await log(env, `byhand repair: ${fixed.length} chats fixed ${fixed.join(", ")}`.slice(0, 300));
  if (fixed.length) await discord(env, `🛠 Fixed ${fixed.length} chat(s) where the bot wrongly thought a guide was already sent; each got the right guide (or gets it on their next message): ${fixed.join(", ")}`.slice(0, 1900), false);
}

async function followerReport(env) {   // 29 Nov (owner): real numbers every night, so growth is measured, not felt
  const day = todayIST(); if (await env.STATE.get(`folrep:${day}`)) return; await env.STATE.put(`folrep:${day}`, "1", { expirationTtl: 172800 });
  let f = null; try { f = (await graph(env, env.IG_USER_ID, { fields: "followers_count" }, "GET")).followers_count; } catch (e) { await log(env, `follower report: ${e.message}`); return; }
  const hist = await kv(env, "followers_hist", {}); hist[day] = f; const days = Object.keys(hist).sort(); const keep = days.slice(-30); const h2 = {}; for (const d of keep) h2[d] = hist[d]; await kvPut(env, "followers_hist", h2);
  const prev = keep.length > 1 ? h2[keep[keep.length - 2]] : null; const wk = keep.length > 7 ? h2[keep[keep.length - 8]] : null;
  const posted = Object.values(await kv(env, "posted", {})).filter(v => v?.t && Date.now() - v.t < 86400e3).length;   // last 24 h
  const qt = await env.STATE.get("quota_total");
  await discord(env, `📈 **Followers today: ${f}**${prev != null ? ` (${f - prev >= 0 ? "+" : ""}${f - prev} since yesterday)` : ""}${wk != null ? `, ${f - wk >= 0 ? "+" : ""}${f - wk} in 7 days (avg ${((f - wk) / 7).toFixed(0)}/day)` : ""}\nPosts in the last 24 h: ${posted} · Instagram's daily post limit: ${qt || "?"}`, false);
}

export default {
  async scheduled(ev, env, ctx) {
    const now = IST(); const h = now.getUTCHours(), mi = now.getUTCMinutes();
    const day = now.toISOString().slice(0, 10);
    const plan = await planDay(env, day);
    let slot = null;   // slots can sit 4 min apart now: take the first due one not yet done (KV is read only for slots due now)
    for (const x of slotsFor(plan)) { const xm = x[0] * 60 + x[1], nm = h * 60 + mi; if (nm >= xm && nm - xm < 5 && !(await env.STATE.get(`slot:${day}:${x[0]}:${x[1]}`))) { slot = x; break; } }
    // the 03:xx snapshot chunks use most of the 50-subrequest budget, so skip the backup inbox poll while they run
    if (h === 10 && mi === 7) ctx.waitUntil(collabFollowups(env).catch(e => log(env, `ERROR collab follow-ups: ${String(e.message).slice(0, 80)}`)));   // 6 Dec
    const snapRun = h === 3 && mi >= 1 && !(await env.STATE.get(`snapdone:${day}`));
    if (IST().getUTCDay() === 0 && h === 9 && mi === 41 && !(await env.STATE.get(`shoutplan:${day}`))) { await env.STATE.put(`shoutplan:${day}`, "1", { expirationTtl: 172800 }); ctx.waitUntil(shoutPlan(env).catch(e => log(env, `shout plan: ${e.message}`))); }
    ctx.waitUntil(testStory(env).catch(e => log(env, `ERROR test story: ${String(e.message).slice(0, 90)}`)));
    ctx.waitUntil(replyStories(env).catch(e => log(env, `ERROR reply stories: ${String(e.message).slice(0, 90)}`)));
    ctx.waitUntil(voiceSend(env).catch(e => log(env, `ERROR voice send: ${String(e.message).slice(0, 90)}`)));
    if (mi % 10 === 4) ctx.waitUntil(leadReminders(env).catch(e => log(env, `ERROR lead reminders: ${String(e.message).slice(0, 90)}`)));
    if (h === 10 && mi === 7 && !(await env.STATE.get(`leadstale:${day}`))) { await env.STATE.put(`leadstale:${day}`, "1", { expirationTtl: 172800 }); ctx.waitUntil(leadStaleDigest(env).catch(e => log(env, `ERROR stale leads: ${String(e.message).slice(0, 90)}`))); }
    if (h === 12 && mi === 47 && !(await env.STATE.get(`shoutpost:${day}`))) { await env.STATE.put(`shoutpost:${day}`, "1", { expirationTtl: 172800 }); ctx.waitUntil(shoutPost(env).catch(e => log(env, `shout post: ${e.message}`))); }
    if (!snapRun && await env.STATE.get("poll_inbox")) ctx.waitUntil((async () => {   // backup route, off while Meta delivers DMs by webhook                                    // check the inbox every 10 s so replies feel instant
      try {   // 9 Dec watchdog: a person's message got no reply within 3 min (AI timeout, crash, anything): tell the owner
        const L = await env.STATE.list({ prefix: "pend:" });
        for (const k of L.keys) { const p = await kv(env, k.name, null); if (!p || Date.now() - p.t < 3 * 6e4) continue; const uid = k.name.slice(5), m = await kv(env, `m:${uid}`, {});
          await env.STATE.delete(k.name); if (m.no_nudge && m.ended && m.ended > p.t - 6e4) continue;
          await discord(env, `⚠️ No reply sent to @${m.username || uid} for 3+ min. Their message: "${p.x}". Please reply in the Instagram app (or send me a screenshot).`); await log(env, `watchdog: unanswered DM from ${uid}`); }
      } catch (e) { await log(env, `watchdog failed: ${String(e.message).slice(0, 80)}`); }
      try { await pollComments(env); } catch (e) { await log(env, `comment poll failed: ${String(e.message).slice(0, 80)}`); }
      const t0 = Date.now();
      for (let k = 0; k < 6; k++) {
        try { await pollInbox(env); } catch (e) { await alertOnce(env, "pollerr", `⚠️ Inbox check failing: ${e.message}`); }
        const wait = t0 + (k + 1) * 10000 - Date.now(); if (k < 5 && wait > 0) await new Promise(r => setTimeout(r, wait));
      }
    })());
    try {
      if (slot) {
        const k = `slot:${day}:${slot[0]}:${slot[1]}`;
        if (!(await env.STATE.get(k))) {
          await env.STATE.put(k, "1", { expirationTtl: 172800 });
          try { await postKind(env, slot[2], slot[3]); }
          catch (e) {   // one retry ~10 min later covers most temporary Instagram errors
            await kvPut(env, "retry", { what: slot[2], topic: slot[3], at: Date.now() + 10 * 60e3 });
            await log(env, `ERROR ${slot[3]} ${slot[2]} post failed, retrying in 10 min: ${e.message}`);
            await discord(env, `⚠️ [${TOPICS[slot[3]].label}] ${slot[2]} post failed, retrying in 10 min: ${e.message}`);
          }
        }
      }
      const retry = await kv(env, "retry", null);
      if (retry && Date.now() >= retry.at) {
        await env.STATE.delete("retry");
        try { await postKind(env, retry.what, retry.topic || "co"); await log(env, `retry of ${retry.what} succeeded`); }
        catch (e) { throw new Error(`${retry.what} retry also failed: ${e.message}`); }
      }
      if ([10, 12, 14, 16, 18, 20].includes(h) && mi === 13 && !(await env.STATE.get(`fud:${day}:${h}`))) { await env.STATE.put(`fud:${day}:${h}`, "1", { expirationTtl: 172800 }); try { await followupDigest(env); } catch (eF) { await log(env, `ERROR follow-up list: ${String(eF.message).slice(0, 90)}`); } }
      if (h === 21 && mi === 47) { try { await followerReport(env); } catch (e) { await log(env, `follower report: ${String(e.message).slice(0, 80)}`); } }
      if (!(await env.STATE.get("fix_byhand_1130"))) { try { await repairByHand(env); } catch (e) { await env.STATE.put("fix_byhand_1130", "error"); await log(env, `byhand repair: ${String(e.message).slice(0, 80)}`); } }
      try { await processNudges(env); } catch (eN) { await log(env, `ERROR check-ins: ${String(eN.message).slice(0, 90)}`); }
      if (!snapRun && mi % 10 === 7) { try { await backfillLeadAlerts(env); } catch (eB) { await log(env, `ERROR lead alert backfill: ${String(eB.message).slice(0, 90)}`); } }   // every 10 min, at most 2 alerts per run
      if (snapRun) await snapshotTick(env, day);
      if (h === 21 && mi === 41) {
        const posted = await kv(env, "posted", {}); const todayP = Object.values(posted).filter(p => IST(new Date(p.t)).toISOString().slice(0, 10) === day); const today = todayP.length;
        const leads = Object.values(await kv(env, "leads", {})).filter(l => (l.updated || "").startsWith(day));
        const per = Object.keys(plan.plan).map(t => `[${TOPICS[t].label}] ${todayP.filter(p => topicOf(p) === t).length} posts, ${leads.filter(l => (l.topic || "co") === t).length} leads`).join("\n");
        const errs = (await kv(env, "log", [])).filter(l => l.startsWith(day) && /ERROR|NO .*STOCK/.test(l)).length;
        const nx = await kv(env, "nudge", {}); const ns = nx._s?.day === day ? nx._s : {}; const waiting = Object.keys(nx).filter(k => k !== "_s").length;
        await discord(env, `📊 Daily report ${day}: ${today} posts · ${leads.length} leads today · ${errs} problems\n${per}\n💬 Check-ins: ${ns.sent || 0} DMs + ${ns.pub || 0} comment replies sent · ${ns.back || 0} people came back · ${waiting} chats still waiting`);
      }
    } catch (e) { await log(env, `ERROR ${e.message}`); await discord(env, `❌ Autopilot error: ${e.message}`); }
  },
  async fetch(req, env, ctx) {
    const u = new URL(req.url);
    if (u.pathname === "/webhook" && req.method === "GET") {
      return u.searchParams.get("hub.verify_token") === env.VERIFY_TOKEN ? new Response(u.searchParams.get("hub.challenge")) : new Response("no", { status: 403 });
    }
    if (u.pathname === "/webhook" && req.method === "POST") { const b = await req.json(); ctx.waitUntil(handleWebhook(env, b).catch(e => log(env, `webhook ERROR ${e.message}`))); return new Response("ok"); }
    // Owner's DM voice clips (5 Dec). The recorder page uploads here with the owner key; Instagram fetches /voice/<name> publicly.
    // Names: v1_welcome_ml ... v7_checkin_en (raw take) and the same + "_final" (cleaned by Claude, what the bot sends).
    if (u.pathname === "/rec") return new Response(RECORDER, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
    if (u.pathname.startsWith("/voice")) {
      const cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Methods": "GET,PUT,DELETE,OPTIONS", "Access-Control-Allow-Headers": "x-ops-key,content-type" };
      if (req.method === "OPTIONS") return new Response(null, { headers: cors });
      const name = decodeURIComponent(u.pathname.split("/")[2] || "").replace(/\.(m4a|wav)$/, "");
      if (req.method === "GET" && !name) {   // public progress list (clip names and save times only), so the studio shows saved clips even before the key is entered
        const r = await env.STATE.list({ prefix: "voice:" }); return new Response(JSON.stringify(r.keys.map(k => ({ name: k.name.slice(6), t: (k.metadata || {}).t || 1 }))), { headers: { ...cors, "content-type": "application/json", "cache-control": "no-store" } });
      }
      if (req.method === "GET" && name) {
        const { value, metadata } = await env.STATE.getWithMetadata(`voice:${name}`, "arrayBuffer");
        return value ? new Response(value, { headers: { ...cors, "content-type": (metadata && metadata.type) || "audio/wav", "cache-control": "public, max-age=300" } }) : new Response("not found", { status: 404, headers: cors });
      }
      const vk = req.headers.get("x-ops-key") || "", vh = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(vk)))].map(b => b.toString(16).padStart(2, "0")).join("");
      if ((await opsOk(env, vk)) !== "owner" && !(env.VOICE_KEY_SHA256 && vh === env.VOICE_KEY_SHA256)) return new Response("no", { status: 403, headers: cors });   // owner key, or the voice-only key
      if (req.method === "GET") { const r = await env.STATE.list({ prefix: "voice:" }); return new Response(JSON.stringify(r.keys.map(k => ({ name: k.name.slice(6), ...(k.metadata || {}) }))), { headers: { ...cors, "content-type": "application/json" } }); }
      if (!/^v[1-7]_[a-z]+_(ml|en)(_[b-z])?(_final)?$/.test(name)) return new Response("bad name", { status: 400, headers: cors });
      if (req.method === "DELETE") { await env.STATE.delete(`voice:${name}`); return new Response(JSON.stringify({ ok: true }), { headers: cors }); }
      if (req.method === "PUT") {
        const buf = await req.arrayBuffer(); if (buf.byteLength < 2000 || buf.byteLength > 8e6) return new Response("bad size", { status: 400, headers: cors });
        await env.STATE.put(`voice:${name}`, buf, { metadata: { type: req.headers.get("content-type") || "audio/wav", bytes: buf.byteLength, t: Date.now() } });
        return new Response(JSON.stringify({ ok: true, bytes: buf.byteLength }), { headers: { ...cors, "content-type": "application/json" } });
      }
    }
    if (u.pathname.startsWith("/ops/")) {
      const role = await opsOk(env, req.headers.get("x-ops-key"));
      if (!role || (role === "monitor" && !(await monitorAllowed(req, u)))) return new Response("no", { status: 403 });
      if (u.pathname === "/ops/dmdigest") return json(await dmDigest(env, +(u.searchParams.get("days") || 8)));
      if (u.pathname === "/ops/leads") { const L = await kv(env, "leads", {}); if (role === "owner") return json(L);
        return json(Object.fromEntries(Object.entries(L).map(([id, l]) => [id, { has_phone: !!l.phone, language: l.language || "", intent: l.intent, alerted: !!l.alerted, source_item: l.source_item || null, source_keyword: l.source_keyword || null, topic: l.topic || null, status: l.status || "new", amount: l.status === "closed" ? (l.amount || 0) : 0, closed_month: l.closed_month || null, t: l.t || null }]))); }   // 10 Dec: outcome fields (no personal data) for the ₹1 lakh tracker
      if (u.pathname === "/ops/insights") {
        const posted = await kv(env, "posted", {}); const out = {};
        for (const id of Object.keys(posted).filter(i => Date.now() - posted[i].t < 7 * 86400e3)) out[id] = { posted: posted[id], events: await kv(env, `ev:${id}`, null), snapshots: await kv(env, `snap:${id}`, []) };
        return json({ weights: await kv(env, "weights", null), slot_report: await kv(env, "slot_report", null), posts: out });
      }
      if (u.pathname === "/ops/thread") { const id = u.searchParams.get("id"); return json({ meta: await kv(env, `m:${id}`, null), thread: await kv(env, `t:${id}`, []) }); }
      if (u.pathname === "/ops/followup" && req.method === "POST") {          // send one DM if still inside the 24h window
        const { id, text, status, note } = await req.json(); const meta = await kv(env, `m:${id}`, null);
        const leads = await kv(env, "leads", {}); if (leads[id]) { leads[id].status = status || leads[id].status; leads[id].notes = [...(leads[id].notes || []), { t: IST().toISOString().slice(0, 16), note }]; await kvPut(env, "leads", leads); }
        if (!text) return json({ ok: true, sent: false, reason: "status only" });
        const left = meta?.last_in ? 24 * 3600e3 - (Date.now() - meta.last_in) : -1;
        if (left <= 0) return json({ ok: false, sent: false, reason: "outside Instagram 24h window", hours_since_last_message: meta?.last_in ? (Date.now() - meta.last_in) / 3600e3 : null });
        await sendDM(env, id, text); const t = await kv(env, `t:${id}`, []); t.push({ role: "assistant", content: text }); await kvPut(env, `t:${id}`, t);
        await log(env, `follow-up sent to ${id}`); return json({ ok: true, sent: true, hours_left_in_window: left / 3600e3 });
      }
      if (u.pathname === "/ops/nudge") return json(await kv(env, "nudge", {}));
      if (u.pathname === "/ops/run" && req.method === "POST") { const { what, id, topic: tq } = await req.json(); if (what === "nudge") return json(await processNudges(env, id || null)); if (what === "lead_links") {   // re-send update links for every open lead to Discord (links never leave Discord)
          const all = await kv(env, "leads", {}); const open = Object.entries(all).filter(([, L]) => L.phone && !["closed", "lost"].includes(L.status));
          for (let i = 0; i < open.length; i += 8) { const part = await Promise.all(open.slice(i, i + 8).map(async ([lid, L]) => `• ${await leadLine(env, lid, L)} (${STATUS_TXT[L.status] || "new"}) → ${await leadUrl(env, lid)}`)); await discord(env, (i ? "" : `🗂 **Update links for your open leads (${open.length})**: tap one after each call. For anyone who ghosted you, tap "No answer" and the follow-ups start.\n🗂 All open leads: ${BASE}/leads/board?k=${await leadToken(env, "board")}\n`) + part.join("\n"), i === 0); }
          return json({ ok: true, open: open.length }); } if (what === "snapshot") await snapshot(env); if (what === "optimise") await optimise(env);
        if (what === "poll") { await pollInbox(env); return json({ ok: true }); } const tp = TOPICS[tq] ? tq : "co";
        if (["reel", "story", "carousel", "poster"].includes(what)) await postKind(env, what, tp);
        if (what === "slots") { const d = IST().toISOString().slice(0, 10); const P = await planDay(env, u.searchParams.get("day") || d); return json({ ...P, slots: slotsFor(P) }); } return json({ ok: true }); }
      if (u.pathname === "/ops/graph" && req.method === "POST") {      // diagnostics: one Graph API call with the app's token
        const { path, params, method, ig } = await req.json();   // ig: true = Instagram-login app token on graph.instagram.com
        const g = new URL(ig ? `https://graph.instagram.com/v24.0/${path}` : `${env.GRAPH}/${path}`); const b = new URLSearchParams({ ...(params || {}), access_token: ig ? await env.STATE.get("ig_login_token") : env.IG_TOKEN });
        const r = (method || "GET") === "GET" ? await fetch(`${g}?${b}`) : await fetch(g, { method, body: b }); return json(await r.json());
      }
      if (u.pathname === "/ops/settoken" && req.method === "POST") {   // store the Instagram-login token (never logged)
        const { token } = await req.json(); const r = await (await fetch(`https://graph.instagram.com/v24.0/me?fields=user_id,username&access_token=${encodeURIComponent(token)}`)).json();
        if (r.error) return json({ ok: false, error: r.error.message }); await env.STATE.put("ig_login_token", token); await env.STATE.put("ig_login_token_set", String(Date.now())); return json({ ok: true, username: r.username, user_id: r.user_id });
      }
      if (u.pathname === "/ops/flag" && req.method === "POST") { const { k, v } = await req.json(); if (/^stage_(hold|force)(_[a-z]+)?$/.test(k) || k === "daily_cap" || k === "low_reach_mode" || k === "reel_cap") { v === null || v === undefined || v === "" ? await env.STATE.delete(k) : await env.STATE.put(k, String(+v)); return json({ ok: true, k, v }); }
        if (!["dm_inbound", "poll_inbox"].includes(k)) return json({ ok: false }); v ? await env.STATE.put(k, "1") : await env.STATE.delete(k); return json({ ok: true, k, v: !!v }); }
      if (u.pathname === "/ops/correct" && req.method === "POST") {   // correction note on a reel that had wrong info (never deletes it)
        const { media, text } = await req.json(); if (!/^\d+$/.test(String(media || "")) || !text || String(text).length > 900) return json({ error: "media id and text (<=900 chars) needed" }, 400);
        const r = await graph(env, `${media}/comments`, { message: String(text) }); await log(env, `correction comment on ${media}`); return json({ ok: true, comment: r.id });
      }
      if (u.pathname === "/ops/extra" && req.method === "POST") { const { carousels } = await req.json(); await kvPut(env, "extra_carousels", carousels || []); return json({ ok: true, n: (carousels || []).length }); }
      if (u.pathname === "/ops/status") return json({ now_ist: IST().toISOString(), posted: await kv(env, "posted", {}), log: (await kv(env, "log", [])).slice(0, 80), trial: { off_since: await kv(env, "trial_unavailable", false), last_error: await kv(env, "trial_last_error", null) } });
    }
    if (u.pathname === "/talk" && req.method === "GET") return new Response(talkPage(u.searchParams.get("k"), u.searchParams.get("i"), u.searchParams.get("done")), { headers: { "content-type": "text/html; charset=utf-8" } });
    if (u.pathname === "/talk" && req.method === "POST") { try { await talkSubmit(env, await req.formData()); } catch (e) { await log(env, `ERROR form ${e.message}`); } return Response.redirect(`${u.origin}/talk?done=1`, 303); }
    if (u.pathname === "/privacy" || u.pathname === "/data-deletion" || u.pathname === "/terms") return new Response(`<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Rejection List Kerala - ${u.pathname.slice(1)}</title><body style="font-family:sans-serif;max-width:720px;margin:40px auto;padding:0 16px;line-height:1.6"><h1>Rejection List Kerala</h1>
<h2>Privacy policy</h2><p>This app is used only by the Instagram account @rejectionlist.kerala (Rejection List - India) to publish its own posts and to reply to people who comment on its posts or send it a direct message.</p>
<p><b>What we collect:</b> your Instagram user ID and username, the comments and messages you send to @rejectionlist.kerala, and any details you choose to share in that conversation (for example your name, phone number, preferred language and business plans).</p>
<p><b>Why:</b> only to answer your questions about company registration and to let our team contact you if you ask us to. We do not sell or share your data with advertisers or other third parties.</p>
<p><b>Where it is stored:</b> on Cloudflare (our hosting provider). Conversation data is kept for up to 12 months and then deleted.</p>
<h2>Data deletion</h2><p>To delete your data, send the word <b>DELETE</b> as a direct message to @rejectionlist.kerala on Instagram, or ask us in any message. We remove your conversation and details within 7 days and confirm when done.</p>
<h2>Terms</h2><p>Information shared in replies is general guidance about company registration, not legal advice.</p>
<p>Contact: send a direct message to @rejectionlist.kerala on Instagram.</p></body>`, { headers: { "content-type": "text/html; charset=utf-8" } });
    if (u.pathname === "/public/content_requests") return json((await kv(env, "content_requests", [])).map(c => ({ text: c.text, t: c.t })));   // topics followers asked for (no names), for the script writers
    if (u.pathname === "/public/shoutqueue") return json((await kv(env, "shout_queue", [])).map(q => ({ id: q.id, kind: q.kind, month: q.month || null, names: q.names })));   // only people who said yes
    if (u.pathname === "/public/insights") {   // performance per post for the script writer: no names, numbers or messages
      const posted = await kv(env, "posted", {}); const leads = Object.values(await kv(env, "leads", {})); const posts = []; const judged = await kv(env, "judged", {});
      // 27 Nov weekly review: a lead counts for the topic of the reel it came from (val reels' leads were filed under co); direct DMs keep the chat topic
      const leadTopic = l => posted[l.source_item] ? topicOf(posted[l.source_item]) : (l.topic || "co");
      for (const [id, p] of Object.entries(posted)) {
        if (p.kind === "story") continue;
        const r = judged[id] || {};
        const L = leads.filter(l => l.source_item === id);
        posts.push({ id, topic: topicOf(p), theme: p.theme || null, kind: p.kind, segment: p.segment || null, scene: p.scene || null, layout: p.layout || null, trial: !!p.trial, posted_at: IST(new Date(p.t)).toISOString().slice(0, 16), judged_at_days: r.age_days ?? null,
          reach: r.reach ?? null, views: r.views ?? null, avg_watch_s: r.ig_reels_avg_watch_time != null ? Math.round(r.ig_reels_avg_watch_time / 100) / 10 : null, shares: r.shares ?? null, saved: r.saved ?? null, likes: r.likes ?? null, comments: r.comments ?? null,
          keyword_comments: r.keyword_comments ?? null, dms: r.dms ?? null, leads: L.length, high_intent: L.filter(l => l.intent === "high").length, nri_leads: L.filter(l => l.nri).length, budget_likely: L.filter(l => l.can_afford_30k === "likely").length });
      }
      const nx = await kv(env, "nudge", {});
      return json({ updated: IST().toISOString().slice(0, 16), weights: await kv(env, "weights", null), slot_report: await kv(env, "slot_report", null),
        leads_total: leads.length, outcomes_by_topic: leads.reduce((a, l) => { const k = leadTopic(l), st = l.status || "new"; (a[k] = a[k] || {})[st] = (a[k][st] || 0) + 1; return a; }, {}), leads_by_topic: leads.reduce((a, l) => { const k = leadTopic(l); a[k] = (a[k] || 0) + 1; return a; }, {}), leads_by_segment_of_post: leads.reduce((a, l) => { const p = posted[l.source_item]; const k = p?.segment || "direct"; a[k] = (a[k] || 0) + 1; return a; }, {}),
        checkins_today: nx._s || null, posts });
    }
    if (u.pathname.startsWith("/wa/")) {   // short WhatsApp link from Discord -> wa.me with the message ready
      const [, , rid, what] = u.pathname.split("/"); const id = decodeURIComponent(rid || "");
      if ((u.searchParams.get("k") || "") !== await leadToken(env, id)) return new Response("Link not valid.", { status: 403 });
      const L = (await kv(env, "leads", {}))[id]; if (!L) return new Response("Lead not found.", { status: 404 });
      const fu = (await kv(env, "lead_fu", {}))[id]; const at = fu?.at || Date.parse((L.meeting || "") + ":00+05:30");
      const text = /^\d$/.test(what) ? fuMsg(+what, L) : what === "mtoday" ? meetTxt(L, at, false) : what === "msoon" ? meetTxt(L, at, true) : "";
      const to = waLink(L.phone, text); return to ? Response.redirect(to, 302) : new Response("No WhatsApp number for this lead.", { status: 404 });
    }
    if (u.pathname.startsWith("/lead/") || u.pathname === "/leads/board") {   // owner's private lead links (from Discord alerts)
      const isBoard = u.pathname === "/leads/board"; const id = isBoard ? "board" : decodeURIComponent(u.pathname.slice(6));
      let k = u.searchParams.get("k") || ""; let form = {};
      if (req.method === "POST") { const fd = await req.formData(); form = Object.fromEntries(fd); k = form.k || k; }
      if (!k || k !== await leadToken(env, id)) return new Response("Link not valid.", { status: 403 });
      if (isBoard) return leadBoard(env, k);
      if (req.method === "POST") { const r = await leadAction(env, id, form); return leadPage(env, id, k, `<div class="card ${r.ok ? "ok" : "bad"}">${r.msg}</div>`); }
      return leadPage(env, id, k);
    }
    if (u.pathname === "/public/posted") return json([...Object.keys(await kv(env, "posted", {})), ...Object.keys(await kv(env, "stories", {}))]); // builder reads this to know stock (reels, carousels, stories)
    if (u.searchParams.get("key") !== env.ADMIN_KEY) return new Response("rl-kerala autopilot", { status: 200 });
    if (u.pathname === "/status") return json({ weights: await kv(env, "weights", null), posted: Object.keys(await kv(env, "posted", {})).length, log: (await kv(env, "log", [])).slice(0, 60) });
    if (u.pathname === "/leads") return json(await kv(env, "leads", {}));
    if (u.pathname === "/reset/test") {   // wipe log, chats, people, engagement counters and leads (keeps posting history)
      let n = 0;
      for (const prefix of ["t:", "m:", "ev:", "alert:", "pk:"]) {
        let cur; do { const l = await env.STATE.list({ prefix, cursor: cur }); for (const k of l.keys) { await env.STATE.delete(k.name); n++; } cur = l.list_complete ? null : l.cursor; } while (cur);
      }
      for (const k of ["log", "leads", "retry"]) { await env.STATE.delete(k); n++; }
      return json({ ok: true, deleted: n });
    }
    if (u.pathname === "/run/reel") { await postReel(env); return json({ ok: true, log: (await kv(env, "log", [])).slice(0, 3) }); }
    if (u.pathname === "/run/carousel") { await postCarousel(env); return json({ ok: true, log: (await kv(env, "log", [])).slice(0, 3) }); }
    if (u.pathname === "/run/story") { await postStory(env); return json({ ok: true, log: (await kv(env, "log", [])).slice(0, 3) }); }
    if (u.pathname === "/run/optimise") { await optimise(env); return json(await kv(env, "weights", null)); }
    return new Response("not found", { status: 404 });
  },
};

// guide already delivered (owner, 27 Nov): say so politely, point to the chat above, offer a one-tap resend
const SENT_BTN = "Send it again";
function alreadySent(lang) { return lang === "ml"
  ? "ഗൈഡ് ഇതിനകം ഈ chat-ൽ അയച്ചിട്ടുണ്ടെന്നാണ് ഞങ്ങൾ കരുതുന്നത് 😊 മുകളിലെ messages ഒന്ന് scroll ചെയ്ത് നോക്കാമോ? കിട്ടിയില്ലെങ്കിൽ താഴെയുള്ള button tap ചെയ്താൽ മതി, വീണ്ടും അയച്ചുതരാം."
  : "We believe the guide has already been delivered in this chat 😊 Could you scroll up and check the earlier messages? If you can't find it, just tap the button below and we'll send it again."; }

// ======================= LEAD FOLLOW-UP (owner, 27 Nov) =======================
// The owner taps a private link in each Discord lead alert -> a small page with outcome buttons (no Claude needed).
// "No answer" starts a reminder sequence in Discord (day 0, 2, 4, 7, 12, 42) with ready WhatsApp messages (wa.me links,
// the owner sends them by hand) and, if the person messaged us in the last 24 h, one Instagram nudge from the bot
// (owner approved, 27 Nov). A reply from the person on Instagram pauses the sequence and pings the owner.
const LEADFU_DAYS = [0, 2, 4, 7, 12, 42];
async function leadToken(env, id) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(String(env.ADMIN_KEY || env.VERIFY_TOKEN || "rl")), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const s = await crypto.subtle.sign("HMAC", k, new TextEncoder().encode("lead:" + id));
  return [...new Uint8Array(s)].slice(0, 12).map(b => b.toString(16).padStart(2, "0")).join("");
}
async function waShort(env, id, what) { return `${BASE}/wa/${encodeURIComponent(id)}/${what}?k=${await leadToken(env, id)}`; }
function meetTxt(L, at, soon) { const hm = new Date(at + 5.5 * 3600e3).toISOString().slice(11, 16); return isML(L) ? (soon ? `ഹായ്, ${hm}-ന് വിളിക്കാം 🙏` : `ഹായ്, ഇന്ന് ${hm}-ന് വിളിക്കാം. ഓർമ്മിപ്പിക്കാൻ മാത്രം 🙏`) : (soon ? `Hi, calling you at ${hm} 🙏` : `Hi, just a reminder of our call today at ${hm}. Talk soon 🙏`); }
async function leadUrl(env, id) { return `${BASE}/lead/${encodeURIComponent(id)}?k=${await leadToken(env, id)}`; }
function waNum(p) { let d = String(p || "").replace(/\D/g, ""); if (d.length === 10) d = "91" + d; if (d.length === 11 && d[0] === "0") d = "91" + d.slice(1); return d; }
function waLink(p, text) { const d = waNum(p); return d.length >= 11 ? `https://wa.me/${d}?text=${encodeURIComponent(text)}` : null; }
const nounOf = L => TOPICS[L?.topic]?.noun || TOPICS.co.noun || "your registration";
const isML = L => /malayalam|മലയാളം/i.test(L?.language || "");
// messages the OWNER sends on WhatsApp (never automatic); Malayalam if they chose Malayalam for the call
function fuMsg(step, L) {
  const n = nounOf(L);
  const en = [
    `Hi, this is the Rejection List team. We tried calling you about ${n}. When is a good time for a quick call: this evening or tomorrow morning?`,
    `Hi! Sending a quick note about ${n}. Whenever you're free, reply with a time and we'll call you. A voice note works too.`,
    `Hi, sharing this so you have it ready: we can send you the checklist for ${n} for your case. No need to reply now, just say "send" when you want it.`,
    `Hi, are you still planning ${n}, or shall I check back with you next month? Either is fine, just let me know.`,
    `Hi, I'll close your file for now so I don't disturb you. Whenever you're ready, just reply "START" and we'll continue from where we stopped. All the best!`,
    `Hi, it's been a few weeks. Just checking if ${n} is still on your mind. Reply "START" anytime and we'll help.`,
  ];
  const ml = [
    `ഹായ്, Rejection List ടീമിൽ നിന്നാണ്. ${n} കാര്യത്തിന് വിളിക്കാൻ ശ്രമിച്ചിരുന്നു. എപ്പോഴാണ് സൗകര്യം: ഇന്ന് വൈകുന്നേരമോ നാളെ രാവിലെയോ?`,
    `ഹായ്! ${n} കാര്യത്തിൽ ഒരു ചെറിയ മെസ്സേജ്. ഫ്രീ ആകുമ്പോൾ ഒരു സമയം പറഞ്ഞാൽ ഞങ്ങൾ വിളിക്കാം. വോയ്സ് നോട്ട് അയച്ചാലും മതി.`,
    `ഹായ്, നിങ്ങളുടെ കാര്യത്തിനുള്ള ${n} ചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം. ഇപ്പോൾ മറുപടി വേണ്ട, വേണമെങ്കിൽ "send" എന്ന് മാത്രം അയച്ചാൽ മതി.`,
    `ഹായ്, ${n} ഇപ്പോഴും പ്ലാനിൽ ഉണ്ടോ, അതോ അടുത്ത മാസം വീണ്ടും ചോദിക്കണോ? ഏതായാലും കുഴപ്പമില്ല, ഒന്ന് പറഞ്ഞാൽ മതി.`,
    `ഹായ്, ശല്യപ്പെടുത്താതിരിക്കാൻ തൽക്കാലം നിങ്ങളുടെ ഫയൽ ക്ലോസ് ചെയ്യുന്നു. റെഡിയാകുമ്പോൾ "START" എന്ന് അയച്ചാൽ മതി, നിർത്തിയിടത്തു നിന്ന് തുടരാം. ഓൾ ദ ബെസ്റ്റ്!`,
    `ഹായ്, കുറച്ച് ആഴ്ചകളായി. ${n} ഇപ്പോഴും മനസ്സിലുണ്ടോ എന്ന് ചോദിക്കാൻ മാത്രം. എപ്പോൾ വേണമെങ്കിലും "START" അയക്കൂ.`,
  ];
  return isML(L) ? ml[step] : en[step];
}
const FU_TIPS = [
  "Call once more at a different time (evening, or Gulf evening if they are abroad), then send this on WhatsApp:",
  "Record a 20-second WhatsApp voice note in their language (voice gets opened far more than text). Say the same as this text:",
  "Value, no pressure. Send this; if they reply, send the checklist for their case:",
  "Call at a new time (weekend or evening), then send this easy yes/no question:",
  "Last message of the sequence (often gets the most replies). Send this:",
  "One month later: one last gentle check, then stop.",
];
async function leadLine(env, id, L) {
  const meta = await kv(env, `m:${id}`, {}); const u = meta.username || L.username || "";
  return `**[${TOPICS[L.topic]?.label || "LEAD"}]** ${u ? "@" + u : id} · 📞 ${L.phone || "?"}${L.location ? " · 📍 " + L.location : ""}${L.best_time ? " · 🕑 " + L.best_time : ""}`;
}
async function leadFuMessage(env, id, L, step) {
  const msg = fuMsg(step, L), wa = waLink(L.phone, msg) ? await waShort(env, id, step) : null, meta = await kv(env, `m:${id}`, {}); const u = meta.username || "";
  return `⏰ **Follow-up ${step + 1}/${LEADFU_DAYS.length}** (day ${LEADFU_DAYS[step]}) ${await leadLine(env, id, L)}\n${FU_TIPS[step]}\n> ${msg}\n${wa ? "📲 WhatsApp (message ready, just press send): " + wa + "\n" : ""}${u ? "💬 Instagram: paste the same message yourself in the app: https://ig.me/m/" + u + "\n" : ""}✅ Update: ${await leadUrl(env, id)}`;
}
// option 3 (owner, 27 Nov): inside Instagram's 24 h window the bot sends at most 3 nudges per window: one when the owner taps
// "No answer", one 4 h+ later, one short last note before the window closes; 09:00-21:30 IST only; any reply stops them
// (and their reply restarts the window, the bot answers as usual, the owner is pinged).
const IGN = {
  en: [["Hi 🙏 We tried calling you but couldn't reach you. When is a good time to call?", ["This evening", "Tomorrow morning", "WhatsApp me"]],
       ["Hi, just checking in 😊 Shall we call you this evening, or would you prefer WhatsApp?", ["Call this evening", "WhatsApp me", "Later this week"]],
       ["We'll stop messaging here for now so we don't disturb you. Whenever you're ready, just reply and we'll call you. 🙏", ["Call me", "Later"]]],
  ml: [["ഹായ് 🙏 ഞങ്ങൾ നിങ്ങളെ വിളിക്കാൻ ശ്രമിച്ചു, കിട്ടിയില്ല. എപ്പോഴാണ് വിളിക്കാൻ സൗകര്യം?", ["ഇന്ന് വൈകുന്നേരം", "നാളെ രാവിലെ", "WhatsApp മതി"]],
       ["ഹായ് 😊 ഇന്ന് വൈകുന്നേരം വിളിക്കട്ടെ, അതോ WhatsApp ആണോ സൗകര്യം?", ["വൈകുന്നേരം വിളിക്കൂ", "WhatsApp മതി", "ഈ ആഴ്ച പിന്നീട്"]],
       ["ശല്യപ്പെടുത്താതിരിക്കാൻ ഇവിടെ തൽക്കാലം നിർത്തുന്നു. റെഡിയാകുമ്പോൾ ഒരു മറുപടി അയച്ചാൽ മതി, ഞങ്ങൾ വിളിക്കാം. 🙏", ["വിളിക്കൂ", "പിന്നീട്"]]],
};
async function leadIgNudge(env, id, L, n = 0) {
  const meta = await kv(env, `m:${id}`, {});
  if (!meta.last_in || Date.now() - meta.last_in > 23.5 * 3600e3) return "outside Instagram's 24 h window";
  if (meta.no_nudge) return "they opted out of messages";
  const hm = IST().getUTCHours() * 60 + IST().getUTCMinutes(); if (hm < 9 * 60 || hm > 21 * 60 + 30) return "night time (09:00-21:30 IST only)";
  const all = await kv(env, "leads", {}); const cur = all[id] || L; const ig = cur.ig || {};
  const sent = ig.win === meta.last_in ? (ig.sent || []) : [];
  if (sent.length >= 3 || (n !== sent.length && !(n === 1 && sent.length === 0) && !(n === 2 && sent.length === 1))) return sent.length >= 3 ? "3 messages already sent in this window" : "not due";
  const [text, btn] = IGN[isML(L) ? "ml" : "en"][n];
  try { await sendDM(env, id, text, btn); } catch (e) { return "Instagram refused: " + String(e.message).slice(0, 80); }
  const th = await kv(env, `t:${id}`, []); th.push({ role: "assistant", content: text + " [sent after a missed call; whatever they answer, thank them, confirm the team will call or WhatsApp them at that time, and ask nothing else]" }); await kvPut(env, `t:${id}`, th);
  if (all[id]) { all[id].ig = { win: meta.last_in, sent: [...sent, Date.now()] }; await kvPut(env, "leads", all); }
  L.ig = { win: meta.last_in, sent: [...sent, Date.now()] };
  return "sent";
}
async function leadIgMore(env, id, L, e) {   // called every 10 min for leads in the no-answer sequence
  const meta = await kv(env, `m:${id}`, {}); const ig = L.ig || {};
  if (!meta.last_in) return false;
  if (e.start < meta.last_in) {                                           // they replied after the owner tapped: a new 24 h window
    if (!e.paused || (e.rounds || 1) >= 3) return false;                   // at most 3 windows of nudges per lead
    const quiet = Date.now() - meta.last_in; const sentW = L.ig?.win === meta.last_in ? (L.ig.sent || []) : [];
    if (!sentW.length) { if (quiet < 3 * 3600e3 || quiet > 22 * 3600e3) return false;   // give them 3 h to answer the bot first
      if ((await leadIgNudge(env, id, L, 1)) !== "sent") return false;      // round 2+: start with the softer "just checking" line
      const fu2 = await kv(env, "lead_fu", {}); if (fu2[id]) { fu2[id].rounds = (fu2[id].rounds || 1) + 1; await kvPut(env, "lead_fu", fu2); } return true; }
  }
  const sent = ig.win === meta.last_in ? (ig.sent || []) : [];
  if (!sent.length) return e.start >= meta.last_in && Date.now() - meta.last_in < 22 * 3600e3 && (await leadIgNudge(env, id, L, 0)) === "sent";   // tapped at night: first one at 09:00
  if (sent.length >= 3) return false;
  const left = meta.last_in + 24 * 3600e3 - Date.now(), since = Date.now() - sent[sent.length - 1];
  const end = meta.last_in + 24 * 3600e3, d = IST().toISOString().slice(0, 10);
  const t2130 = Date.parse(d + "T21:30:00+05:30"), n0900 = Date.parse(d + "T09:00:00+05:30") + (IST().getUTCHours() >= 9 ? 86400e3 : 0);
  const lastChance = end > t2130 && end < n0900 ? t2130 : end;          // the window closes at night: the last daytime slot is tonight
  const due = sent.length === 1 ? since >= 4 * 3600e3 && lastChance - Date.now() > 2.5 * 3600e3
    : since >= 3 * 3600e3 && Date.now() >= lastChance - 2.5 * 3600e3 && Date.now() < lastChance - 20 * 60e3;
  if (!due) return false;
  const nextN = e.start < meta.last_in ? 2 : sent.length; if (e.start < meta.last_in && sent.length >= 2) return false;
  return (await leadIgNudge(env, id, L, nextN)) === "sent";
}
const STATUS_TXT = { meeting: "📅 Meeting set", noanswer: "📵 No answer (follow-ups started)", later: "💬 Follow up later", closed: "🤝 Closed, client", lost: "❌ Not interested", replied: "🔁 Replied on Instagram", talked: "☎️ Talked" };
async function leadAction(env, id, f) {
  const all = await kv(env, "leads", {}); const L = all[id]; if (!L) return { ok: false, msg: "Lead not found." };
  const a = f.a, now = Date.now(), at = IST().toISOString().slice(0, 16);
  const fu = await kv(env, "lead_fu", {}); delete fu[id];
  let msg = "";
  if (a === "meeting") {
    const t = Date.parse((f.when || "") + ":00+05:30"); if (!t || t < now - 3600e3) return { ok: false, msg: "Please pick the meeting date and time." };
    fu[id] = { kind: "meeting", at: t, sent: {}, set: now }; L.meeting = f.when; await voiceQueue(env, id, "v5_reminder", "owner: meeting set"); msg = `Meeting saved for ${f.when.replace("T", " ")} IST. You'll get a reminder that morning and 30 minutes before, with the confirmation message ready.`;
    const conf = isML(L) ? `ഹായ്, ${f.when.slice(8, 10)}/${f.when.slice(5, 7)} ${f.when.slice(11)}-ന് ഞങ്ങൾ വിളിക്കാം (${nounOf(L)}). ഈ നമ്പറിൽ തന്നെ വിളിക്കട്ടെ?` : `Hi, confirming our call on ${f.when.slice(8, 10)}/${f.when.slice(5, 7)} at ${f.when.slice(11)} about ${nounOf(L)}. Shall I call you on this number?`;
    const wa = waLink(L.phone, conf); if (wa) msg += `<br><br>Send the confirmation now: <a href="${wa}">open WhatsApp with the message ready</a>`;
  } else if (a === "noanswer") {
    fu[id] = { kind: "ghost", start: now, step: 0, sent: {} }; await voiceQueue(env, id, "v6_missed", "owner: no answer");
    const ig = await leadIgNudge(env, id, L);
    msg = `Follow-ups started (day 0, 2, 4, 7, 12 and 42). Instagram nudge: ${ig === "sent" ? "sent ✅ (up to 2 more, spaced out, inside Instagram's 24 h window; any reply stops them and comes to Discord)" : "not sent by the bot (" + ig + "). You can still message them yourself in the Instagram app with the same text."}.`;
    const wa = waLink(L.phone, fuMsg(0, L)); if (wa) msg += `<br><br>Step 1 now: <a href="${wa}">send this WhatsApp message</a><br><i>${fuMsg(0, L)}</i>`;
  } else if (a === "later") {
    const t = Date.parse((f.when || "") + "T10:00:00+05:30"); if (!t) return { ok: false, msg: "Please pick a date." };
    fu[id] = { kind: "later", at: t, sent: {} }; msg = `You'll get a reminder on ${f.when} at 10:00.`;
  } else if (a === "talked") { msg = "Saved. Pick 'Meeting set' or 'Follow up later' if there is a next step."; }
  else if (a === "closed") {   // 10 Dec: amount + service, for the ₹1 lakh/month target
    L.amount = Math.max(0, parseInt(String(f.amount || "0").replace(/\D/g, "")) || 0); L.service = String(f.service || "").slice(0, 120); L.closed_month = IST().toISOString().slice(0, 7);
    const mo = Object.values({ ...(await kv(env, "leads", {})), [id]: L }).filter(x => x.status === "closed" || x === L).filter(x => x.closed_month === L.closed_month).reduce((a, x) => a + (x.amount || 0), 0);
    msg = `Great! 🎉 Saved as a client (₹${L.amount.toLocaleString("en-IN")}, ${escH(L.service)}). This month so far: ₹${mo.toLocaleString("en-IN")} of ₹1,00,000. Reminders stopped.`;
    await discord(env, `💰 New client: ${TOPICS[L.topic]?.label || "lead"} · ₹${L.amount.toLocaleString("en-IN")} · ${L.service}\n📍 Came from: ${L.source_item || "?"}${L.source_keyword ? " (" + L.source_keyword + ")" : ""}\n📊 This month: ₹${mo.toLocaleString("en-IN")} / ₹1,00,000`);
  }
  else if (a === "lost") msg = "Saved. Reminders stopped.";
  else return { ok: false, msg: "Unknown action." };
  await kvPut(env, "lead_fu", fu);
  L.status = a; L.outcome_at = at; L.notes = [...(L.notes || []), { t: at, note: STATUS_TXT[a] + (f.note ? ": " + String(f.note).slice(0, 300) : "") }].slice(-20);
  const fresh = await kv(env, "leads", {}); fresh[id] = { ...fresh[id], ...L }; await kvPut(env, "leads", fresh);
  await log(env, `lead ${id}: ${a} (owner, via link)`);
  return { ok: true, msg };
}
const escH = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function pageHtml(title, body) {
  return new Response(`<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${escH(title)}</title>
<style>body{font:16px/1.45 system-ui,sans-serif;max-width:560px;margin:0 auto;padding:16px;color:#1d1d1f;background:#fafafa}h1{font-size:20px;margin:4px 0 12px}.card{background:#fff;border:1px solid #e4e4e7;border-radius:12px;padding:14px;margin:10px 0}
button{display:block;width:100%;padding:14px;margin:8px 0;font-size:16px;border-radius:10px;border:1px solid #d4d4d8;background:#fff;cursor:pointer;text-align:left}button.p{background:#0f766e;color:#fff;border-color:#0f766e}
input,textarea{width:100%;box-sizing:border-box;padding:10px;font-size:16px;border:1px solid #d4d4d8;border-radius:8px;margin:4px 0}small{color:#52525b}.ok{background:#ecfdf5;border-color:#a7f3d0}.bad{background:#fef2f2;border-color:#fecaca}a{color:#0f766e}</style></head><body>${body}</body></html>`, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
}
async function leadPage(env, id, k, note = "") {
  const L = (await kv(env, "leads", {}))[id]; if (!L) return pageHtml("Lead", `<h1>Lead not found</h1>`);
  const meta = await kv(env, `m:${id}`, {}); const u = meta.username || "";
  const notes = (L.notes || []).slice(-5).reverse().map(n => `<div><small>${escH(n.t)}</small> ${escH(n.note)}</div>`).join("");
  const f = (a, label, extra = "", cls = "") => `<form method="post"><input type="hidden" name="k" value="${escH(k)}"><input type="hidden" name="a" value="${a}">${extra}<button class="${cls}">${label}</button></form>`;
  const today = IST().toISOString().slice(0, 10);
  return pageHtml("Update lead", `${note}<h1>${escH(TOPICS[L.topic]?.label || "Lead")}</h1>
<div class="card">${u ? `<b>@${escH(u)}</b> · <a href="https://ig.me/m/${escH(u)}">Instagram chat</a><br>` : ""}📞 <a href="tel:+${waNum(L.phone)}">${escH(L.phone)}</a>${waLink(L.phone, "Hi") ? ` · <a href="${waLink(L.phone, "")}">WhatsApp</a>` : ""}<br>🗣 ${escH(L.language || "?")}${L.location ? " · 📍 " + escH(L.location) : ""}${L.best_time ? "<br>🕑 Best time: " + escH(L.best_time) : ""}<br>🏢 ${escH(L.business || "?")}<br><small>Status: ${escH(STATUS_TXT[L.status] || L.status || "new")}${L.meeting ? " · meeting " + escH(L.meeting.replace("T", " ")) : ""}</small>${notes ? `<hr>${notes}` : ""}</div>
<div class="card"><b>What happened?</b>
${f("meeting", "📅 Talked, meeting set", `<small>Meeting date and time (IST)</small><input type="datetime-local" name="when" required>`, "p")}
${f("noanswer", "📵 No answer / phone off / not replying")}
${f("later", "💬 Talked, follow up later", `<small>Remind me on</small><input type="date" name="when" min="${today}" required>`)}
${f("closed", "🤝 Closed, became a client", `<small>Amount agreed (₹)</small><input type="number" name="amount" min="0" step="500" required><small>Service(s)</small><input name="service" placeholder="e.g. Pvt Ltd + GST" required>`, "p")}
${f("lost", "❌ Not interested")}
${f("talked", "☎️ Talked (note only)", `<textarea name="note" rows="2" placeholder="Optional note"></textarea>`)}
</div><small>Private link: anyone with it can update this lead, so don't share it.</small>`);
}
async function leadBoard(env, k) {
  const all = await kv(env, "leads", {}); const fu = await kv(env, "lead_fu", {});
  const open = Object.entries(all).filter(([, L]) => L.phone && !["closed", "lost"].includes(L.status)).sort((a, b) => String(b[1].updated || "").localeCompare(String(a[1].updated || "")));
  const rows = await Promise.all(open.slice(0, 60).map(async ([id, L]) => `<div class="card"><b>${escH(TOPICS[L.topic]?.label || "Lead")}</b> · ${escH(STATUS_TXT[L.status] || "🆕 New, not updated")}<br>📞 ${escH(L.phone)} · 🗣 ${escH(L.language || "?")}${fu[id]?.kind === "ghost" ? ` · follow-up ${(fu[id].step || 0) + 1}/${LEADFU_DAYS.length}` : ""}<br><small>${escH(L.updated || "")}</small> · <a href="${await leadUrl(env, id)}">update</a></div>`));
  const closed = Object.values(all).filter(L => L.status === "closed").length, mon = IST().toISOString().slice(0, 7);
  const mo = Object.values(all).filter(L => L.status === "closed" && L.closed_month === mon).reduce((a, L) => a + (L.amount || 0), 0);
  return pageHtml("Open leads", `<h1>Open leads (${open.length})</h1><small>Clients so far: ${closed} · This month: ₹${mo.toLocaleString("en-IN")} of ₹1,00,000 (${Math.round(mo / 1000)}%)</small>${rows.join("") || "<p>No open leads.</p>"}`);
}
// every 10 minutes: due reminders (meeting, follow-up steps, later); one daily list of leads not updated for 24 h
async function leadReminders(env) {
  const fu = await kv(env, "lead_fu", {}); const ids = Object.keys(fu); if (!ids.length) return 0;
  const all = await kv(env, "leads", {}); const now = Date.now(); let changed = false, sent = 0;
  for (const id of ids) {
    const e = fu[id], L = all[id]; if (!L || ["closed", "lost"].includes(L.status)) { delete fu[id]; changed = true; continue; }
    if (sent >= 4) break;   // keep within the subrequest budget; the rest go 10 min later
    if (e.kind === "ghost") {
      const step = e.step || 0; if (step >= LEADFU_DAYS.length) { delete fu[id]; changed = true; continue; }
      if (await leadIgMore(env, id, L, e).catch(() => false)) sent++;
      if (e.paused) {   // they replied, then went quiet again: once Instagram can't be used (24 h gone), WhatsApp reminders resume on schedule
        const mt = await kv(env, `m:${id}`, {}); if (!mt.last_in || now - mt.last_in < 24 * 3600e3) continue;
        e.paused = false; e.start = now - LEADFU_DAYS[Math.min(e.step || 1, LEADFU_DAYS.length - 1)] * 86400e3 + 86400e3; changed = true;
        await discord(env, `🔁 ${await leadLine(env, id, L)} went quiet again after replying. WhatsApp follow-ups resume tomorrow.\n✅ Update: ${await leadUrl(env, id)}`); sent++; continue;
      }
      if (step === 0) { e.step = 1; changed = true; continue; }   // step 1 was shown on the update page right away
      if (now >= e.start + LEADFU_DAYS[step] * 86400e3) { await discord(env, await leadFuMessage(env, id, L, step), true); e.step = step + 1; changed = true; sent++; }
    } else if (e.kind === "meeting") {
      const morn = Date.parse(new Date(e.at + 5.5 * 3600e3).toISOString().slice(0, 10) + "T09:00:00+05:30");
      const confTxt = meetTxt(L, e.at, false); const wa = waLink(L.phone, confTxt) ? await waShort(env, id, "mtoday") : null; const wa2 = wa ? await waShort(env, id, "msoon") : null;
      if (!e.sent.lm && (e.set || 0) < morn && now >= morn && now < morn + 3 * 3600e3 && e.at - morn >= 2 * 3600e3) { e.sent.lm = 1; changed = true; if (await leadCallReminder(env, id, L, e.at, "morning")) sent++; }
      if (!e.sent.ls && now >= e.at - 35 * 60e3 && now < e.at - 10 * 60e3) { e.sent.ls = 1; changed = true; if (await leadCallReminder(env, id, L, e.at, "soon")) sent++; }
      if (!e.sent.morn && now >= morn && now < e.at - 30 * 60e3) { e.sent.morn = 1; changed = true; sent++; await discord(env, `📅 **Meeting today** ${await leadLine(env, id, L)} at ${L.meeting?.slice(11) || ""} IST\nSend a reminder now:\n> ${confTxt}\n${wa ? "📲 " + wa + "\n" : ""}✅ Update: ${await leadUrl(env, id)}`, true); }
      else if (!e.sent.soon && now >= e.at - 30 * 60e3 && now < e.at + 15 * 60e3) { e.sent.soon = 1; changed = true; sent++; await discord(env, `⏳ **Meeting in 30 min** ${await leadLine(env, id, L)}\n${wa2 ? "📲 Quick reminder: " + wa2 + "\n" : ""}✅ Update: ${await leadUrl(env, id)}`, true); }
      else if (!e.sent.after && now >= e.at + 2 * 3600e3) { e.sent.after = 1; changed = true; sent++; await discord(env, `❓ **How did the meeting go?** ${await leadLine(env, id, L)}\nIf they didn't pick up, tap "No answer" and the follow-ups start.\n✅ Update: ${await leadUrl(env, id)}`, true); delete fu[id]; }
    } else if (e.kind === "later" && now >= e.at) { await discord(env, `💬 **Follow up today** ${await leadLine(env, id, L)}\n✅ Update: ${await leadUrl(env, id)}`, true); delete fu[id]; changed = true; sent++; }
  }
  if (changed) await kvPut(env, "lead_fu", fu);
  return sent;
}
// owner, 27 Nov: when a call time is set and Instagram still lets us message them (24 h window), remind the LEAD too:
// the morning of the call (if the call is after 11:00) and 30 min before. Never at night, never outside the window.
async function leadCallReminder(env, id, L, at, which) {
  const meta = await kv(env, `m:${id}`, {}); if (!meta.last_in || Date.now() - meta.last_in > 23.5 * 3600e3 || meta.no_nudge) return false;
  const hm = new Date(at + 5.5 * 3600e3).toISOString().slice(11, 16); const ml = isML(L);
  const abroad = L.location && !/kerala|india|kochi|ernakulam|thrissur|kozhikode|calicut|trivandrum|thiruvananthapuram|kannur|kollam|palakkad|malappuram|kottayam|alappuzha|pathanamthitta|idukki|wayanad|kasaragod/i.test(L.location);
  const tz = abroad ? (ml ? " (ഇന്ത്യൻ സമയം)" : " India time") : "";
  const text = which === "morning"
    ? (ml ? `ഹായ് 😊 ഓർമ്മിപ്പിക്കാൻ: ഇന്ന് ${hm}${tz}-ന് ഞങ്ങളുടെ team നിങ്ങളെ വിളിക്കും 📞` : `Hi 😊 Just a reminder: our team will call you today at ${hm}${tz} 📞`)
    : (ml ? `ഹായ്! 30 മിനിറ്റിനുള്ളിൽ (${hm}${tz}) ഞങ്ങൾ വിളിക്കും 📞 സമയം മാറ്റണമെങ്കിൽ ഇവിടെ reply ചെയ്യൂ.` : `Hi! We'll call you in about 30 minutes (${hm}${tz}) 📞 If that time doesn't work any more, just reply here.`);
  try { await sendDM(env, id, text); } catch (e) { return false; }
  const th = await kv(env, `t:${id}`, []); th.push({ role: "assistant", content: text }); await kvPut(env, `t:${id}`, th);
  return true;
}
async function leadStaleDigest(env) {
  const all = await kv(env, "leads", {}); const fu = await kv(env, "lead_fu", {}); const cut = IST(new Date(Date.now() - 24 * 3600e3)).toISOString().slice(0, 16);
  const stale = Object.entries(all).filter(([id, L]) => L.alerted && L.phone && (!L.status || L.status === "new" || L.status === "talked") && !fu[id] && String(L.updated || "") < cut).slice(0, 10);
  if (!stale.length) return 0;
  const lines = await Promise.all(stale.map(async ([id, L]) => `• ${await leadLine(env, id, L)} → ${await leadUrl(env, id)}`));
  await discord(env, `📋 **Leads with no update for 24 h (${stale.length})**: tap to record what happened, so follow-ups can start.\n${lines.join("\n")}\n🗂 All open leads: ${BASE}/leads/board?k=${await leadToken(env, "board")}`, true);
  return stale.length;
}
// the person wrote again on Instagram while we were following up (owner, 27 Nov): understand the reply, guide the bot's answer,
// tell the owner what they want, set a call reminder when they gave a time, and keep a quiet chance to nudge again if they go silent.
const REPLY_GUIDE = "[note for this reply: the person had missed our call and is now answering. Read what they want and answer in ONE short message in their language: if they give a time or day, repeat it back clearly (in India time, and their local time if they live abroad) and say our team will call then; if they prefer WhatsApp, say the team will message them on WhatsApp; if they say busy / later / not now, say no problem and ask when would suit them, offering this evening or tomorrow; if they ask a question, answer briefly from the facts and say the team will explain the rest on the call; if they are not interested, thank them politely and stop. Never send the guide again, never state a price or fee, never promise an outcome.]";
async function readReply(env, text) {
  const now = IST().toISOString().slice(0, 16);
  try { const r = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", { messages: [
    { role: "system", content: `Now in India it is ${now} (IST). A business lead who missed our call wrote the message below. Output JSON only: {"kind":"call_time|whatsapp|later|question|not_interested|other","when_ist":"YYYY-MM-DDTHH:MM in IST if they named a time or day+time, converting from their country if they said one, else empty","summary":"max 12 words in English"}` },
    { role: "user", content: String(text).slice(0, 500) }], max_tokens: 120 });
    const j = typeof r.response === "object" && r.response ? r.response : JSON.parse(String(r.response || "").match(/\{[\s\S]*\}/)[0]); return j;
  } catch { return { kind: "other", when_ist: "", summary: "" }; }
}
async function leadReplied(env, id, text) {
  const fu = await kv(env, "lead_fu", {}); const e = fu[id]; if (e?.kind !== "ghost") return null;
  const all = await kv(env, "leads", {}); const L = all[id]; if (!L) return null;
  const R = await readReply(env, text); const at = IST().toISOString().slice(0, 16);
  const t = R.when_ist && /^\d{4}-\d\d-\d\dT\d\d:\d\d$/.test(R.when_ist) ? Date.parse(R.when_ist + ":00+05:30") : 0;
  let extra = "";
  if (R.kind === "call_time" && t > Date.now() && t < Date.now() + 14 * 86400e3) {
    fu[id] = { kind: "meeting", at: t, sent: {}, from: "reply", set: Date.now() }; L.status = "meeting"; L.meeting = R.when_ist;
    extra = `📅 Call reminder set automatically for **${R.when_ist.replace("T", " ")} IST** (you'll get the usual reminders${t - Date.now() < 23 * 3600e3 ? "; the bot will also remind them on Instagram before the call" : ""}). Wrong time? Change it on the update page.`;
  } else if (R.kind === "not_interested") {
    delete fu[id]; L.status = "replied"; extra = "They seem not interested. Follow-ups stopped; tap ❌ Not interested if that's right.";
  } else {
    e.paused = true; e.rounds = (e.rounds || 1); e.replied = Date.now(); fu[id] = e; L.status = "replied";   // WhatsApp steps pause; if they go quiet again the bot can nudge in the new window
    extra = R.kind === "whatsapp" ? "They prefer WhatsApp: message them there now." : R.kind === "later" ? "They said later: the bot asked when suits them. If they go quiet, it will check in again (max 3 times, daytime)." : "The bot answered them. Call or WhatsApp them now.";
  }
  L.notes = [...(L.notes || []), { t: at, note: `Replied on Instagram (${R.kind}): ` + String(text).slice(0, 200) }].slice(-20);
  await kvPut(env, "lead_fu", fu); await kvPut(env, "leads", all);
  await discord(env, `🔁 **They replied!** ${await leadLine(env, id, L)}\n💬 "${String(text).slice(0, 300)}"\n🧠 ${R.summary || R.kind}\n${extra}\n✅ Update: ${await leadUrl(env, id)}`, true);
  return REPLY_GUIDE;
}
