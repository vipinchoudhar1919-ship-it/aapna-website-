# Case studies, portfolio and testimonials. Results are only those stated on the live site.
C = {}
def c(key, path, title, sector, kind, img, line, challenge, did, results, stat=None, service=None, quote=None):
    C[key] = dict(key=key, path=path, title=title, sector=sector, kind=kind, img=img, line=line, challenge=challenge, did=did, results=results, stat=stat, service=service, quote=quote)
B = "/case-studies/"
c("timesheets", B+"transforming-timesheet-management-for-data-digitization-australia/", "25 years of timesheets, digitised", "Logistics", "Automation", "echnologies-used",
  "An Australian logistics company turned paper and spreadsheets into one usable data set.",
  "Timesheets sat in paper records and unrelated Excel files across many locations. With no central system and 25 years of history, consolidating the data was close to impossible.",
  ["Extracted handwritten and PDF records using OCR", "Pulled data from Excel files automatically with RPA", "Agreed a single data model with the client", "Loaded the results into the client's data mart"],
  ["50,000+ files digitised within three months", "Handled growth from 4 million to 10 million records", "One consistent format for reporting"], ("50,000+", "files digitised in three months"), "/services/business-intelligence/")
c("world-bank-nigeria", "/aapna-for-finance/world-bank-nigeria/", "Weeks of portfolio reporting, automated", "Development finance", "Enterprise", "worldbank-desktop",
  "A global lending institution replaced manual monthly reporting on its Nigeria portfolio.",
  "Monthly reports for heads of state took several weeks to assemble by hand from different enterprise systems. The figures aged quickly and errors were hard to trace.",
  ["Connected data from the client's enterprise applications", "Automated the full report generation process", "Added state and sector views across projects and years", "Built graphics for complex cross-functional data"],
  ["Reporting time cut from several weeks to almost none", "Project data covered for more than 70 regions", "A similar solution approved for the wider West Africa region"], ("70+", "regions reported automatically"), "/services/business-intelligence/")
c("ea-aura", B+"ea-aura/", "From dashboards to decisions", "Enterprise software", "AI", "responsive-admin-dshboard",
  "EA-AURA unifies business data and explains the reasoning behind each recommendation.",
  "Growing companies collect tools and reports faster than they collect clarity. Leaders could see the numbers but not what to do about them.",
  ["Built agents that read signals across business functions", "Showed the reasoning behind every recommendation", "Filtered insights through the company's mission and priorities", "Secured the platform with Keycloak, Vault and Azure"],
  ["40% faster cycle from data to decision", "One source of truth across functions", "Higher adoption through explainable AI"], ("40%", "faster from data to decision"), "/applied-ai-agentic-solutions/")
c("smart-home", B+"aapnas-smart-home-evolution/", "A 30-day trial that became a partnership", "Home security", "Mobile", "main-home-evelotion",
  "A US smart-home security company tested us with a proof of concept. We are still working together.",
  "In 2022 the client needed to validate Bluetooth connectivity and a secure backend in 30 days, and asked us to prove it unpaid.",
  ["Put four engineers on Bluetooth and secure infrastructure", "Delivered a working proof of concept inside 30 days", "Moved the front end from Angular to React", "Supported cross-platform releases and marketing integrations"],
  ["Proof of concept approved and expanded", "3+ years of collaboration", "99% ADA compliance across multiple releases"], ("30 days", "to a working proof of concept"), "/services/app-development-company/",
  ("We wouldn't be where we are today without him!", "Johnny, on Yashpal Rathod's work"))
c("deliver-me", B+"deliver-me-australia/", "An unstable freight platform, steadied", "Logistics", "Enterprise", "deliver-me-case-study",
  "Deliver-Me Australia's freight SaaS went from frequent incidents to predictable delivery.",
  "The platform was inherited from a previous vendor in poor condition. Production issues were frequent and routine changes needed developer help.",
  ["Stabilised the platform and its release process", "Introduced structured governance", "Gave operations self-service tools", "Continued on a monthly retainer"],
  ["Production incidents reduced to near zero", "Operations no longer wait for developers", "Predictable, scalable delivery"], ("Near zero", "production incidents"), "/devops/")
c("rpa-mortgage", B+"rpa-mortgage-financial-services/", "Mortgage operations, with fewer hand-offs", "Mortgage", "Automation", "mortgage-financial-service",
  "RPA for compliance documents, reporting and title work.",
  "Fragmented workflows, one-time-password steps and manual documents slowed turnaround and made service levels hard to see.",
  ["Automated retrieval and archiving of regulatory documents", "Turned extracted data into audit-ready reports", "Automated title validation, bundling and communication", "Added alerts and exception handling"],
  ["Better audit readiness and traceability", "Fewer errors in document preparation", "Faster compliance turnaround"], None, "/mortgage-technology-solutions/")
c("telecom", B+"transforming-telecom-network-intelligence/", "Network intelligence from real phones", "Telecom", "Mobile", "transforming-telecome",
  "A cross-platform telemetry app gives telecom operators a live view of network quality.",
  "The client's existing solution could not keep up with real-time data from a growing number of Android and iOS devices.",
  ["Designed a secure, scalable architecture", "Built intelligent network testing into the app", "Synchronised results with the backend", "Tuned for battery life and performance"],
  ["Real-time network visibility", "Secure crowdsourced analytics", "Better-informed network optimisation"], None, "/services/app-development-company/")
c("accessibility", B+"breaking-barriers-ensuring-digital-inclusivity-for-all-users/", "Mobile apps everyone can use", "Accessibility", "Mobile", "digital-experience-1",
  "iOS and Android apps brought in line with WCAG 2.1 Level A and AA.",
  "The apps had to work for people with visual, auditory and motor impairments on both platforms.",
  ["Full VoiceOver and TalkBack support", "Accessible labels and live updates for dynamic content", "Corrected contrast and added high-contrast modes", "Wrote alternative text for meaningful images"],
  ["Built to meet WCAG 2.1 A and AA", "Accessibility scores improved significantly"], ("WCAG 2.1", "Level A and AA target"), "/quality-assurance/")
c("automotive", B+"automotive-company-north-america/", "Vehicle data at auction speed", "Automotive", "Automation", "automotive-company-north-america",
  "A North American used-vehicle buyer automated how it gathers and appraises auction data.",
  "The team appraised thousands of vehicles by hand and collected history reports from many sources, with frequent errors.",
  ["Maintained and monitored data-collection bots", "Automated accident report processing", "Right-sized AWS instances to match demand", "Took over daily process oversight"],
  ["Major time savings on appraisals", "Lower infrastructure and licence costs", "Reliable daily operation"], None, "/robotic-process-automation/")
c("petrochemical", B+"petrochemical-company-oman/", "Safety reporting that people use", "Energy", "Enterprise", "introduction_image",
  "A health, safety and environment system rebuilt for a petrochemical company in Oman.",
  "Incident and risk tracking was slow, reports were made by hand and the application froze.",
  ["Changed the architecture to fix performance", "Redesigned the interface for desktop and mobile", "Added drafts that are kept for 24 hours", "Generated reports from every module"],
  ["Observations, incidents and risks in one system", "Responsive on iOS, Android and desktop", "Clear ownership of follow-up tasks"], None, "/services/enterprise-application-development-company/")
c("digital-insurance", B+"digital-insurance-provider/", "An MVP that helped secure Series A", "Insurance", "Startup", "casestudy-thumbnail",
  "A US digital insurance startup needed its product ready before its funding round.",
  "Funding depended on the MVP. The architecture was demanding: microservices, AI chatbots and Google Cloud, on a fixed budget.",
  ["Provided a dedicated team with experts on call", "Built the microservices architecture", "Integrated AI chatbots", "Delivered documentation with the code"],
  ["MVP delivered on time", "Client secured Series A funding"], ("Series A", "secured after the MVP"), "/services/app-development-for-startups/",
  ("The code produced by team was readable and easy to understand.", "Client, digital insurance provider"))
c("onboarding", B+"employee-onboarding-process-automation/", "New starters, no paperwork chase", "Human resources", "Automation", None,
  "A mid-sized IT company automated onboarding across HR, IT and the PMO.",
  "Onboarding was manual, spread across departments and becoming harder to manage as the company grew.",
  ["Automated background verification and document collection", "Scheduled manager and orientation meetings", "Covered steps before, on and after the joining date"],
  ["20 manual processes automated", "Errors and omissions reduced to almost zero"], ("20", "manual processes automated"), "/robotic-process-automation/")
c("tee-time", B+"tee-time-aggregator/", "One login for every tee time", "Sport", "Mobile", "microsoftteams-image-2-1",
  "A US golf booking company connected its platforms, course systems and payments.",
  "Limited integrations held back growth, and customers had to keep separate profiles for each platform.",
  ["Added new tee-sheet and payment integrations", "Supported legacy tokens", "Introduced single sign-on", "Redesigned the customer experience and automated QA"],
  ["New courses and revenue channels opened", "Longer time spent in the app"], None, "/services/app-development-company/")
c("signing-service", B+"mortgage-signing-service-partnered-with-aapna-infotech/", "Taking over a signing platform", "Mortgage", "Enterprise", "microsoftteams-image",
  "A mortgage signing service moved its platform to us from a much larger supplier.",
  "The client was unhappy with its provider and needed new features to grow faster.",
  ["Reviewed problems with the existing service", "Took on the web application and Android app", "Delivered new features continuously"],
  ["One team across web and mobile", "Simpler vendor management"], None, "/mortgage-technology-solutions/")
c("client-portal", B+"mortgage-applications/client-portal/", "Orders placed by clients, not staff", "Mortgage", "Enterprise", "client-fee-calculator-red",
  "A secure portal let a US mortgage services company's clients place their own orders.",
  "Title and closing orders had to be entered by employees, which was slow and less secure.",
  ["Built a client portal linked to the existing application", "Synchronised orders in both directions", "Added a rate calculator and document management"],
  ["Safer, more efficient order placement", "Better visibility for clients", "A design that can scale"], None, "/mortgage-technology-solutions/")
c("fee-calculator", B+"mortgage-applications/client-fee-calculator/", "From 95% right to 100%", "Mortgage", "Enterprise", "client-fee-calculator-red",
  "A fee calculator that had defeated several teams was finally corrected.",
  "The calculator was right 95% of the time. The rest was costing the client money, and the logic and data tables were complex.",
  ["Studied and corrected the code", "Built a web version for verification", "Created a tool to compare results with other calculators", "Documented it for future teams"],
  ["Correct rates in all scenarios", "Annual third-party tool fees removed"], ("100%", "calculation accuracy"), "/mortgage-technology-solutions/")
c("vendor-tracking", B+"vendor-tracking-productivity-app/", "Mobile closings, tracked live", "Mortgage", "Mobile", "tracking-phone-2",
  "A mobile app tracks signing vendors and uploads documents from the field.",
  "The client wanted to offer mobile closings, complete more of them and shorten the time to disbursement.",
  ["Live GPS tracking of vendors", "Document upload on the spot", "Calendar-style scheduling"], ["Real-time view of each closing", "A better experience for vendors"], None, "/mortgage-technology-solutions/")
c("data-consolidation", B+"data-consolidation-and-reporting-application/", "Many sources, one clear picture", "Development finance", "Enterprise", "worldbank-desktop",
  "A reporting application for one of the largest financial institutions in West Africa.",
  "Portfolio data came from several systems and had to be broken down by sector, state and other measures.",
  ["Designed a unified data structure", "Built extraction and consolidation modules", "Generated Excel and graphical reports"], ["Weeks of manual work reduced to near zero", "Used by leadership to present progress"], None, "/services/business-intelligence/")
c("recity", B+"recity/", "Following a city's waste", "Environment", "Mobile", "recity-screen",
  "A mobile app and dashboard track dry waste from collection to recovery.",
  "Only about 24% of India's solid waste was processed each year. Cities lacked the accountability and tools to improve it.",
  ["Mapped the roles of collectors, drivers, supervisors and city staff", "Built an app for each stage", "Gave administrators a city-wide dashboard"], ["Accountability at every hand-over", "In use in major Indian hill stations"], None, "/energy-conservation/")
c("epr", B+"epr/", "Tracing plastic to its safe end", "Environment", "Mobile", "epr-screen",
  "EPR India connects plastic producers and recovery organisations.",
  "Producers must show that plastic waste is recovered. Material and transaction records had to match before a certificate could be issued.",
  ["Matched material and transaction flows", "Made data entry work entirely on smartphones", "Issued safe disposal certificates"], ["Traceability across the recycling network", "Transparency for all stakeholders"], None, "/energy-conservation/")
c("smart-garbage", B+"smart-garbage-monitoring-system/", "A bin that calls for collection", "Smart cities", "IoT", "smart-city-1",
  "An IoT device measures how full a bin is and reports to a dashboard.",
  "Collection rounds ran without live data, so some bins overflowed while crews visited empty ones.",
  ["Measured fill level with ultrasonic sensors", "Sent readings to the cloud over GSM", "Woke devices every six hours to save power", "Added low-battery alerts"], ["Crews sent where they are needed", "Less wasted labour, time and fuel"], ("6 hours", "between readings"), "/services/iot-solution-provider/")
c("un-india", B+"website-development-un-india/", "One home for the UN in India", "Public sector", "Website", "desktop-unindia",
  "A full website redesign to present the UN's work across India.",
  "The site had to serve many audiences and carry photos, video, e-books and infographics on several priority areas.",
  ["Redesigned the site for all devices", "Brought news, stories and video together", "Integrated social feeds", "Launched a Hindi version"], ["A complete source on UN operations in India", "Available in English and Hindi"], None, "/services/website-designing-company-delhi-india/",
  ("Working with aapna was more than what I expected.", "Murali Thangam, United Nations in India"))
c("hexaware", "/website-development-for-hexaware-technologies/", "A global IT company's website", "Technology", "Website", "about-hexaware",
  "We built Hexaware's website and maintained it for years.",
  "The site had to present a very large range of services and still feel local to visitors on five continents.",
  ["Custom WordPress logic for large volumes of content", "Design, graphics and animation", "Emailers, SEO groundwork and ongoing maintenance"], ["A manageable site at enterprise scale", "A long-term working relationship"], None, "/services/website-designing-company-delhi-india/")
c("psychological-publications", B+"psychological-publications/", "A trusted assessment, modernised", "Education", "Enterprise", "tjtea-desk",
  "The organisation behind the Taylor-Johnson Temperament Analysis brought its services together.",
  "Assessment, counsellor portal and store ran separately on ageing technology.",
  ["Combined every service in one web application", "Kept and improved existing features", "Added new tools for counsellors"], ["A single place for counsellors and clients", "A modern base for new products"], None, "/services/web-application-development-company-india/")
c("chatbot", B+"chatbot/", "Insurance answers at any hour", "Insurance", "AI", "insurance-bot-mobile",
  "A chatbot that handles policy questions and quotes.",
  "Customers expect quick answers. Support teams were spending their time on routine queries.",
  ["Answered common questions around the clock", "Offered personalised quotes", "Worked across platforms"], ["Lower workload for support staff", "More timely conversations with policyholders"], None, "/artificial-intelligence-services/ai-chatbot-development/")
c("innovolve", B+"innovolve/", "Making a knowledge graph visible", "Data", "Enterprise", "innovolve-pc",
  "A desktop tool turns TypeDB data into an interactive graph.",
  "The client had no fixed technology stack and no criteria for choosing one.",
  ["Researched options and ran proofs of concept", "Agreed the selection criteria and stack", "Combined data from many sources", "Built force-graph visualisation"], ["A proven technology choice", "Patterns that users can see and explore"], None, "/services/custom-software-development-company/")
c("anad", B+"anad/", "Rewarding time away from screens", "Family", "Mobile", "anad-banner-1",
  "An app and device help parents agree screen limits and reward good habits.",
  "Several teams in different regions had caused quality problems, and the launch had slipped more than once.",
  ["Took on quality across the product", "Tested on phones, laptops, consoles and tablets", "Covered tamper resistance and reward tokens"], ["Screen time tracked across devices", "Goals converted into rewards"], None, "/quality-assurance/")
c("hris", B+"hris/", "Leave requests from your pocket", "Human resources", "Mobile", "mobile-aaplication-main",
  "We moved our own HR system onto phones, for staff and managers.",
  "Staff had to be at a workstation to request leave or see notifications.",
  ["Mobile leave requests and approvals", "Balances, holidays and birthdays", "A two-week view of who is away"], ["No workstation needed", "Faster approvals"], None, "/services/app-development-company/")
c("homework", B+"homework-application/", "School support for military families", "Education", "Mobile", "homework-desktop-mobile",
  "A mobile and web app helps military-connected students stay on track.",
  "Frequent moves and separations interrupt education for the children of service members.",
  ["Homework submission and recognition", "Links between students, parents and teachers", "A responsive admin dashboard"], ["Completion rates that are easy to follow", "Achievements recognised along the way"], None, "/services/app-development-company/")
c("maps", B+"website-development-for-maps-of-world-and-maps-of-india/", "Maps for millions of readers", "Media", "Website", "compare-infobase-1",
  "Website work for Maps of World and Maps of India.",
  "Two decades of maps, country profiles, quizzes and answers needed a clear, compliant web presence.",
  ["Organised maps, travel and answers sections", "Tested across browsers", "Followed W3C standards"], ["Easier access to a very large library"], None, "/services/website-designing-company-delhi-india/")

c("ats", B+"aapna-ats/", "Shortlisting in hours, not days", "Recruitment", "AI", "db-img-21580-1",
  "Our AI Centre of Excellence built an applicant tracking system that cut shortlisting from about 3 days to about 4 hours.",
  "Recruiters were shortlisting from inboxes and spreadsheets. It took about three days, and the reasons for each choice were hard to trace.",
  ["Brought résumé intake into one system", "Used vector search and an explained score on eight factors", "Connected Teams interviews and offer approvals", "Kept all candidate data in AAPNA's own Azure environment"],
  ["Shortlisting takes about 4 hours", "About 10,000 CVs in the system", "Recruiters keep every hiring decision"], ("4 hours", "to shortlist, down from about 3 days"), "/applied-ai-agentic-solutions/")

PORT = [("Professional services firm, Australia","Application","timeshet-management"),("Automotive company, North America","Application","automotive-company"),("Incident tracking and risk management","Application","core-app"),
 ("Automated foreclosure project","Application","fms-admins-555x242"),("Home security company, USA","Website","power-smarter-555x242"),("Your Health Measure","Application","biometric-screen-555x242"),("HyverHub","Application","meet-marketing"),
 ("Human rights education, UN Fiji","Website","all-human-555x257"),("World Resources Institute","Website","wri-555x499"),("HubSpot service provider","Website","hubspot-555x441"),("SharePoint intranet","Website","sharepoin-internet-555x413"),
 ("Mortgage industry company","Application","company-in-mortgage-industry"),("Global medical technology provider","Application","bd-portfolio"),("Simplified insurance provider, USA","Application","eform-wizard"),("YDRA virtual events","Application","ydra"),
 ("Boston University Skin Path Lab","Website","skin-pathalab"),("First US Finance","Website","first-us-finance"),("Simply Secure Sign","Website","simply-secure"),("Alliance for an Energy Efficient Economy","Website","aeee"),("Shakti Foundation","Website","shaktifoundation"),
 ("Phive Rivers","Website","phive-rivers"),("Bachpan Bachao Andolan","Website","bba"),("Kailash Satyarthi Children's Foundation","Website","satyarthi"),("The Nature Conservancy","Website","tnc"),("Surge Coaching","Website","surge-coaching"),
 ("Maps of India","Website","maps-of-india"),("Maps of World","Website","maps-of-world"),("Hexaware Technologies","Website","hexaware-post")]
LOGOS = [("The World Bank","worldbank_logo-1"),("United Nations","un_logo"),("Boston University","boston-university_logo-1"),("Hexaware","hexaware_logo-1"),("The Nature Conservancy","tnc-logo-1"),("GIZ","giz-logo-1"),
 ("Shakti Sustainable Energy Foundation","shakti-foundation-logo-1"),("Water for People","water-for-people-logo-1"),("Recity","recity_logo-1"),("Kailash Satyarthi Children's Foundation","kscf-1"),("Simply Secure Sign","simply-secure-sign-logo-1"),("YDRA","ydra-logo-1"),("AEEE","aeee-logo")]
MORE_CLIENTS = ["Faim Global","Bachpan Bachao Andolan","Probono Doctors","Clearman Lawyers","Tony Meredith Coaching","Optimize Plumbing","Phive Rivers","Surge Coaching","Maps of World","Maps of India","T-JTA","C2 Technologies","98fields","First US Finance"]
T = [("AAPNA and Mortgage Company represent one IT organization and collectively we care about quality, integrity and follow through.","Shailaja Tekulapally","Development Director, mortgage banking"),
 ("We have been extremely pleased with their knowledge and expertise of IT products and services, high quality of staff, and prompt delivery of output.","Operations Advisor","The World Bank"),
 ("AAPNA infotech have very good customer support and solve problems in a timely manner.","Vaibhav Khare","AEEE"),
 ("Working with aapna was more than what I expected.","Murali Thangam","United Nations in India"),
 ("I am that impressed with your work that I am now talking to the client about entering the website into some award ceremony.","Phil Kelsey","Owner, web development company, UK"),
 ("Over the past 2 years, Yashpal has been a welcome and important addition to our engineering team.","Client feedback","On Yashpal Rathod, developer"),
 ("His coding skills are excellent, and he consistently delivers accurate, timely solutions.","Client feedback","On Ashish Negi, developer"),
 ("She did an excellent job as a tester and more.","Client feedback","On Naazia Ambrin, tester"),
 ("Ravi consistently provides thorough, well-organized test reports that highlight performance concerns and include meaningful insights.","Client feedback","On Raviteja, QA manager"),
 ("He always maintained a high standard of quality in his work.","Client feedback","On Robin Singh, developer")]
