import json,math,os,re,shutil,html,datetime
from PIL import Image
from c_services import *; from c_work import *; from c_company import *
SITE='https://www.aapnainfotech.com'
E=lambda s:html.escape(str(s),quote=True)
def im(n,alt='',lazy=True,cls=''):
    w,h=Image.open(f'img/{n}.webp').size
    return f'<img src="/img/{n}.webp" width="{w}" height="{h}" alt="{E(alt)}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}>'
CLIP={'ai':'ai','engineering':'engineering','apps':'apps','automation':'automation','quality':'quality','digital':'digital'}
# One clip per service page, and one per group on /services/
SVC_CLIP={'/applied-ai-agentic-solutions/':'agents','/services/ai-as-a-service-aiaas/':'svc-aiaas','/artificial-intelligence-services/ai-generated-reports/':'svc-reports','/artificial-intelligence-services/ai-chatbot-development/':'svc-chatbot','/artificial-intelligence-services/ai-image-analyzer/':'svc-image','/services/custom-software-development-company/':'svc-custom','/services/offshore-software-development-company-india/':'svc-offshore','/services/offshore-dedicated-software-development-center/':'svc-centre','/services/microservices-consulting/':'svc-micro','/low-code-no-code-development/':'svc-lowcode','/devops/':'svc-devops','/services/business-intelligence/':'svc-bi','/services/enterprise-application-development-company/':'svc-enterprise','/services/web-application-development-company-india/':'svc-webapp','/services/app-development-company/':'svc-mobile','/services/app-development-for-startups/':'svc-startup','/robotic-process-automation/':'svc-rpa','/services/hyper-automation/':'svc-hyper','/services/microsoft-power-platform-solutions/':'svc-power','/robotic-process-automation/electroneek/':'svc-electroneek','/services/integrations/payroll/':'svc-payroll','/services/integrations/ipaas/':'svc-ipaas','/quality-assurance/':'svc-qa','/quality-assurance/automation-testing-services/':'svc-autotest','/quality-assurance/functional-testing-services/':'svc-functest','/services/digital-transformation/':'svc-transform','/services/website-designing-company-delhi-india/':'svc-webdesign','/services/web-maintenance-services/':'svc-maintain','/services/iot-solution-provider/':'svc-iot'}
GROUP_CLIP={'ai':'agents','engineering':'svc-custom','apps':'svc-mobile','automation':'svc-rpa','quality':'svc-qa','digital':'svc-webdesign'}
def vid(n,cls='',w=960,h=768):return f'<video class="{cls}" data-src="/media/{n}.mp4" poster="/media/{n}.webp" width="{w}" height="{h}" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>'
def vis(n):return f'<div class="vis">{vid(n)}</div>'
def ringsvg(c='#fff',a='#92a33a',cls=''):
    return f'<svg class="{cls}" viewBox="-215 -215 430 430" aria-hidden="true">'+''.join(f'<path d="{seg(k)}" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>' for k in(1,2,3))+f'<path d="{ACT}" fill="{a}" stroke="{a}" stroke-width="8" stroke-linejoin="round"/></svg>'
def P2(r,a):return f'{r*math.cos(math.radians(a)):.1f} {r*math.sin(math.radians(a)):.1f}'
def seg(k,ro=147,ri=64):
    a,b=-75+90*k,2+90*k
    return f'M{P2(ro,a)}A{ro} {ro} 0 0 1 {P2(ro,b)}L{P2(ri,b-3)}A{ri} {ri} 0 0 0 {P2(ri,a+3)}Z'
def rot(pt,k):
    x,y=pt
    for _ in range(k):x,y=-y,x
    return f'{x} {y}'
def act(k):
    p=[rot(q,k) for q in(((40,-147),(212,-147),(156,14),(63,-1),(20,-61)) if k%2==0 else ((40,-147),(180,-147),(150,10),(63,-1),(20,-61)))]
    return f'M{p[0]}L{p[1]}L{p[2]}L{p[3]}A64 64 0 0 0 {p[4]}Z'
ACT=act(0)
def stage(c):
    if not c['img']:return f'<div class="stage">{ringsvg()}</div>'
    return f'<div class="stage">{im(c["img"],"")}</div>'

SG={g[0]:g for g in GROUPS}
def btn(t,h,k=''):return f'<a class="btn {k}" href="{h}">{t}</a>'
def cards(items,cls='defs'):return f'<div class="{cls}">'+''.join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t,d in items)+'</div>'
def case(k):
    c=C[k]
    s=f'<p><span class="stat" style="font-size:34px">{E(c["stat"][0])}</span><span>{E(c["stat"][1])}</span></p>' if c['stat'] else ''
    return f'<a class="case" href="{c["path"]}" data-kind="{c["kind"]}">{stage(c)}<div><span class="muted">{c["sector"]}</span><h3>{E(c["title"])}</h3><p>{E(c["line"])}</p></div></a>'
def cta(h='Got a hard one? Tell us about it.',p='You will talk to someone who can judge the work, and we can sign an NDA first.'):
    return f'<section class="cta"><div class="wrap"><h2>{h}</h2><p class="lead">{p}</p><div class="actions">{btn("Contact us","/contact/","dark")}<a class="btn text" href="https://calendly.com/aapnainfotech/15min/">Book a 15-minute call</a></div></div>{ringsvg("#dfeb8f","#92a33a","spin")}</section>'
def crumbs(cr):return '<nav aria-label="Breadcrumb"><ol class="crumbs">'+''.join(f'<li><a href="{h}">{E(t)}</a></li>' if h else f'<li aria-current="page">{E(t)}</li>' for t,h in cr)+'</ol></nav>'
def phead(cr,h,lead,extra='',pic=None,field=''):
    return f'<header class="phead"><div class="wrap"><div class="txt">{crumbs(cr)}<h1>{E(h)}</h1><p class="lead">{E(lead)}</p>{extra}</div>{pic or vis(auto(cr,h))}</div></header>'
def auto(cr,h):
    t=' '.join(x[0] for x in cr)
    for k,v in (('Services','apps'),('Products','apps'),('Resources','ai'),('Contact','digital'),('Team','engineering'),('Careers','engineering'),('Design system','quality'),('Privacy','quality'),('Not found','digital'),('Case','automation'),('Work','automation')):
        if k in t:return v
    return 'engineering'
def band(inner,f='field-white',head='',sub=''):
    h=f'<div class="head"><h2>{head}</h2>{f"<p>{sub}</p>" if sub else ""}</div>' if head else ''
    return f'<section class="band {f}"><div class="wrap">{h}{inner}</div></section>'
def faq(q):return '<div class="faq">'+''.join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a,b in q)+'</div>'
def faqld(q):return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
def people(l):return '<div class="people">'+''.join(f'<div>{im(i,n)}<h3>{E(n)}</h3><b>{E(r)}</b><p>{E(b)}</p></div>' for n,r,i,b in l)+'</div>'
BADGE=[("frame-logo-08","ISO 42001, AI management"),("frame-logo-03","ISO 9001:2015, quality"),("frame-logo-04","Microsoft Partner"),("frame-logo-05","ESC member, 2025–26")]
def badges():return '<ul class="badges">'+''.join(f'<li>{im(i,"")}<span>{t}</span></li>' for i,t in BADGE)+'<li><span>CMMI Level 3</span></li><li><span>ISO 27001, information security</span></li></ul>'
def logos(l=LOGOS):return '<div class="logos">'+''.join(im(i,n) for n,i in l)+'</div>'
def fdate(d):x=datetime.date.fromisoformat(d);return f'{x.day} {x:%B %Y}'
def post(a,h='h3',cls=''):return f'<a href="{a["path"]}" data-kind="{a["cat"]}" class="{cls}"><div class="ph">{im(a["img"],"")}</div><div><p class="meta muted">{a["cat"]}, {fdate(a["date"])}</p><{h}>{E(a["title"])}</{h}><p>{E(a["dek"])}</p></div></a>'
def chips(l):return '<div class="tools" role="group" aria-label="Filter">'+''.join(f'<button class="chip" data-f="{x}" aria-pressed="{str(x=="All").lower()}">{x}</button>' for x in l)+'<span id="count" class="muted small" aria-live="polite"></span></div>'
def fld(i,l,t='text',req=True,msg='',full=False,opts=None,ac=''):
    r=f' required data-msg="{msg}"' if req else ''
    a=f' id="{i}" name="{i}" aria-describedby="{i}-e"{r}{f" autocomplete={ac}" if ac else ""}'
    c=f'<textarea{a}></textarea>' if t=='area' else f'<select{a}>'+''.join(f'<option>{o}</option>' for o in opts)+'</select>' if opts else f'<input type="{t}"{a}>'
    return f'<div class="{"full" if full else ""}"><label for="{i}">{l}{"" if req else " (optional)"}{c}</label><span class="err" id="{i}-e" role="alert"></span></div>'

PODS=[("Ignite","$15,900","For MVPs and early-stage startups",[2,40,80,20,8,"On demand","Add-on","Monthly","Standard"]),("Momentum","$27,500","For seed and Series A startups",[3,80,160,40,12,"20 hrs","20 hrs","Every two weeks","Advanced"]),("Scale","$41,500","For larger products and roadmaps",[5,80,160,60,20,"40 hrs","40 hrs","Weekly","Enterprise"])]
ROLES=[("Business analysis","Business","analysis","Turns your goals into requirements, user stories and acceptance criteria that engineers can build from."),
 ("Product engineering","Product","engineering","Designs, builds and integrates features with AI assistance. An engineer reviews and owns every change."),
 ("Quality engineering","Quality","engineering","Tests throughout the sprint, with functional, regression and automated checks before each release."),
 ("Delivery ownership","Delivery","ownership","One accountable person runs sprints, tracks risk and shows you working software every week.")]
def ring():
    o='<svg class="ring" viewBox="-216 -184 432 368" role="radiogroup" aria-label="Choose a role in the pod">'
    for k,(n,a,b,t) in enumerate(ROLES):
        on=k==0;m=math.radians(-36.5+90*k);r=107;x,y=r*math.cos(m)+(0,-7,9,0)[k],r*math.sin(m)+(4,-3,-5,6)[k]
        o+=f'<g role="radio" aria-checked="{str(on).lower()}" aria-label="{n}" tabindex="{0 if on else -1}" data-name="{n}" data-text="{E(t)}" data-on="{act(k)}" data-off="{seg(k)}"><path d="{act(k) if on else seg(k)}"/><text x="{x:.0f}" y="{y-3:.0f}">{a}<tspan x="{x:.0f}" dy="17">{b}</tspan></text></g>'
    return o+'<g class="mid" style="pointer-events:none"><text class="mid" y="-2">Your<tspan x="0" dy="18">pod</tspan></text></g></svg>'

pages=[]
def add(path,title,desc,body,ld=None,cr=None,noindex=False,img=None,typ='website'):
    pages.append(dict(path=path,title=title,desc=desc,body=body,ld=ld or [],cr=cr,noindex=noindex,img=img,typ=typ))

# Home
flow=IND[0]['flow']
def flowx(f):return f'<ol class="flow" style="--n:{len(f)}">'+''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a,b in f)+'</ol>'
def big(k):
    c=C[k];s=f'<p><span class="stat">{E(c["stat"][0])}</span><span>{E(c["stat"][1])}</span></p>' if c['stat'] else ''
    return f'<a class="big" href="{c["path"]}">{stage(c)}<div class="in"><span class="muted">{c["sector"]}</span><h3>{E(c["title"])}</h3>{s}<p>{E(c["line"])}</p></div></a>'
def meter(t,v,m):return f'<li>{t}<span class="meter"><i style="--w:{round(v/m*100)}"></i></span></li>'
lines=["A commando unit","for hard software","problems"]
FILM='<dialog id="film" aria-label="AAPNA film"><video data-src="/media/reel.mp4" poster="/media/reel.webp" controls playsinline preload="none" width="1280" height="720"></video><button class="btn light" data-close>Close film</button></dialog>'
home=f'''<section class="hero"><div class="film">{vid("hero","",1600,900)}</div><div class="wrap"><h1 aria-label="A commando unit for hard software problems">{"".join(f'<span class="line" style="--i:{i}" aria-hidden="true"><span>{l}</span></span>' for i,l in enumerate(lines))}</h1><p class="lead">A small, AI-enabled team that takes your project from first question to finished release.</p><div class="actions">{btn("Start a project","/contact/")}<button class="btn light" data-film><span class="tri"></span>Watch the film</button></div></div><button class="motion">Pause motion</button></section>
<section class="marquee" aria-label="Clients"><div class="row">{"".join(im(i,n,False) for n,i in LOGOS)}{"".join(im(i,"",False).replace("<img ",'<img aria-hidden="true" ') for n,i in LOGOS)}</div></section>
<section class="band"><div class="wrap"><p class="lit">We don't send you a stack of résumés. We send one pod: analysts, engineers and testers who already work together, with one person accountable for the result.</p></div></section>'''
home+=f'<section class="band" style="padding-top:0"><div class="wrap prac"><div><h2 class="skip">What we do</h2><div class="stagebox">'.replace('<h2 class="skip">What we do</h2>','')+''.join(vid(g,'is' if i==0 else '') for i,(g,n,d) in enumerate(GROUPS))+'</div></div><ul>'+''.join(f'<li class="p"><h3 id="p-{g}">{n}</h3><p>{d}</p><div class="links">'+''.join(f'<a href="{x["path"]}">{x["name"]}</a>' for x in S if x['group']==g)+'</div></li>' for g,n,d in GROUPS)+'</ul></div></section>'
home+=f'<section class="field-pale" style="padding:clamp(40px,6vw,90px) var(--gut)"><div class="reel">{vid("reel","",1280,720)}<button data-film aria-label="Play the AAPNA film"><b><span class="tri"></span>Play the film</b></button></div></section>'
home+=f'<section class="band"><div class="wrap"><div class="head" style="margin-bottom:36px"><h2>Work that held up in production</h2></div><div class="gal" tabindex="0" role="region" aria-label="Case studies">'+''.join(big(k) for k in('smart-home','timesheets','deliver-me','digital-insurance','ea-aura','world-bank-nigeria','fee-calculator'))+f'</div><div class="galnav"><button class="round back" data-go="-1" aria-label="Previous case studies"></button><button class="round" data-go="1" aria-label="Next case studies"></button>{btn("All 31 case studies","/case-studies/","text")}</div></div></section>'
home+='<section class="band field-ink"><div class="wrap"><div class="head"><h2>Meet your pod</h2><p>Four jobs, one team. Choose a role to see what it does for you.</p></div>'+f'<div class="podgrid">{ring()}<div class="role"><h3 id="role-name">{ROLES[0][0]}</h3><p id="role-text">{ROLES[0][3]}</p></div></div><div class="pods">'+''.join(f'<div><h3 style="font-size:24px">{n}</h3><p class="price">{p}</p><p>a month. {d}.</p><ul>{meter(f"{r[0]} product engineers",r[0],5)}{meter(f"{r[1]} hours of business analysis",r[1],80)}{meter(f"{r[2]} hours of quality engineering",r[2],160)}{meter(f"{r[4]} hours with a solution architect",r[4],20)}</ul></div>' for n,p,d,r in PODS)+f'</div><div class="actions">{btn("Compare the pods","/hire-ai-developers/")}</div></div></section>'
home+=band(flowx(flow)+f'<div class="actions" style="margin-top:52px">{btn("Mortgage technology","/mortgage-technology-solutions/","dark")}{btn("Fintech","/fintech-software-development/","text")}{btn("Healthcare","/healthcare/","text")}{btn("Energy","/energy-conservation/","text")}</div>','field-white','We know US mortgage operations from end to end','Our teams have worked with US lenders and mortgage services companies since 2016.')
home+=band('<div class="turn" aria-live="polite">'+''.join(f'<figure class="quote"><blockquote>“{E(q)}”</blockquote><figcaption><b>{n}</b>{r}</figcaption></figure>' for q,n,r in T[:3])+f'</div><div class="galnav" style="margin-top:36px"><button class="round back" data-turn="-1" aria-label="Previous quote"></button><button class="round" data-turn="1" aria-label="Next quote"></button>{btn("More from our clients","/client-speak/","text")}</div>','field-pale')
home+=band('<div class="prods">'+''.join(f'<a href="{p["path"]}"><div class="ph">{im(p["img"],"")}</div><h3>{p["name"]}</h3><p>{p["tag"]}</p></a>' for p in PROD)+'</div>','field-white','Products we build and use')
home+=f'<section class="band" style="padding-top:0"><div class="wrap"><h2 style="font-size:24px;margin-bottom:26px">Certified for quality, security and responsible AI</h2>{badges()}</div></section>'+cta()+FILM
exec(open('home4.py').read());home=H4
add('/','AAPNA Infotech | AI-enabled software engineering teams','AI-enabled engineering pods, enterprise software, automation and QA. Trusted since 2007 by the World Bank, UN India, Hexaware and US mortgage companies.',home)

# Services
sv='<div class="tools"><div class="search"><label for="svc-search">Find a service<input id="svc-search" type="search" autocomplete="off"></label></div></div><p id="svc-none" class="note" hidden>No service matches that. Try a shorter word, or <a href="/contact/">ask us</a>.</p><div class="svc">'+''.join(f'<section id="{g}"><div><h2>{n}</h2><p>{d}</p><div class="vid">{vid(GROUP_CLIP[g])}</div></div><ul>'+''.join(f'<li><a href="{x["path"]}"><b>{x["name"]}</b><span>{x["lead"]}</span></a></li>' for x in S if x['group']==g)+'</ul></section>' for g,n,d in GROUPS)+'</div>'
add('/services/','Software, AI, automation and QA services | AAPNA Infotech','Browse all 29 AAPNA services across AI, software engineering, app development, automation, quality assurance and digital transformation.',phead([("Home","/"),("Services",None)],"Services for every stage of the product","From first idea to long-term support, with one accountable team.",pic=vis('svc-services'))+band(sv)+cta(),cr=[("Home","/"),("Services","/services/")])
for x in S:
    g=SG[x['group']];rel=[y for y in S if y['group']==x['group'] and y is not x][:6]
    b=phead([("Home","/"),("Services","/services/"),(x['name'],None)],x['head'],x['lead'],f'<div class="actions">{btn("Discuss your project","/contact/")}</div>',vis(SVC_CLIP.get(x['path'],x['group'])))
    b+=band(f'<div class="split"><h2>{E(x["name"])}</h2><div><p class="lead">{E(x["intro"])}</p></div></div>')
    b+=band(cards(x['items'])+(f'<div style="margin-top:36px"><h3 style="margin-bottom:12px">What we work with</h3><ul class="tags">'+''.join(f'<li>{E(t)}</li>' for t in x['tools'])+'</ul></div>' if x['tools'] else ''),'field-pale','What is included')
    if x['cases']:b+=band(f'<div class="three">'+''.join(case(k) for k in x['cases'][:3])+'</div>','field-white','Related work')
    if x['faq']:b+=band(f'<div class="split"><h2>Common questions</h2>{faq(x["faq"])}</div>','field-pale' if x['cases'] else 'field-white')
    b+=f'<section class="band" style="padding-block:56px 90px"><div class="wrap"><h2 style="font-size:21px;margin-bottom:18px">More in {g[1].lower().replace("artificial intelligence","artificial intelligence")}</h2><div class="links">'+''.join(f'<a href="{y["path"]}">{y["name"]}</a>' for y in rel)+'</div></div></section>'+cta()
    add(x['path'],f'{x["name"]} services | AAPNA Infotech' if 'service' not in x['name'].lower() else f'{x["name"]} | AAPNA Infotech',x['lead'],b,[{"@type":"Service","name":x['name'],"description":x['lead'],"url":SITE+x['path'],"provider":{"@id":SITE+"/#org"}}]+([faqld(x['faq'])] if x['faq'] else []),[("Home","/"),("Services","/services/"),(x['name'],x['path'])])
# Industries
for x in IND:
    b=phead([("Home","/"),("Industries",None),(x['name'],None)],x['head'],x['lead'],f'<div class="actions">{btn("Talk to a specialist","/contact/")}</div>',vis({'/mort':'ind-mortgage','/fint':'ind-fintech','/heal':'ind-healthcare','/ener':'ind-energy'}[x['path'][:5]]))
    b+=band(f'<div class="split"><h2>What we bring</h2><p class="lead">{E(x["intro"])}</p></div>')
    if x['flow']:b+=f'<section class="band" style="padding-top:0"><div class="wrap">{flowx(x["flow"])}</div></section>'
    b+=band(cards(x['items']),'field-pale','How we help')+band('<div class="three">'+''.join(case(k) for k in x['cases'][:3])+'</div>','field-white','Related work')
    if 'mortgage' in x['path']:b+=band(people([p for p in LEAD if p[0] in('Anuj Mathur','Rabish Kumar Ravi','Atul Shakti')]),'field-pale','Who leads our mortgage work')
    add(x['path'],f'{x["name"]} software development | AAPNA Infotech' if x['name']!='Mortgage technology' else 'Mortgage technology solutions | AAPNA Infotech',x['lead'],b+cta(),[{"@type":"Service","name":x['name'],"description":x['lead'],"url":SITE+x['path'],"provider":{"@id":SITE+"/#org"}}],[("Home","/"),(x['name'],x['path'])])
# Pods
rows=["Product engineers","Business analyst","Quality engineer","Delivery manager","Solution architect","UI/UX designer","Platform engineer","Architecture review","CI/CD"]
def cell(i,v):return f'{v} hrs' if 1<=i<=4 else v
tb='<div class="scroll"><table><thead><tr><th><span class="small muted">Each month</span></th>'+''.join(f'<th>{n}<small>{p}</small></th>' for n,p,d,r in PODS)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{t}</th>'+''.join(f'<td>{cell(i,P[3][i])}</td>' for P in PODS)+'</tr>' for i,t in enumerate(rows))+'</tbody></table></div>'
b=phead([("Home","/"),("AI Commandos",None)],"Not a stack of résumés. A team with a mission.","An AI Commando pod is a complete product engineering team, matched to your stage and ready to build, usually within days.",f'<div class="actions">{btn("Get matched with a pod","/contact/")}</div>',f'<div class="vis">{im("ai-pods","An AAPNA Commando pod planning at a whiteboard",False)}</div>')
b+=band(tb+'<p class="small" style="margin-top:20px">Every pod has 4–5 hours a day of US overlap, AI-assisted development, code reviews, test generation and written requirements. Momentum and Scale add API documentation, knowledge transfer and a dedicated Slack or Teams channel.</p>','field-white','Compare the pods')
b+=band('<ol class="steps seven">'+''.join(f'<li><h3>{a}</h3><p>{c_}</p></li>' for a,c_ in [("Discover","Understand the product, its users and your technical environment."),("Define","Agree scope, user stories, priorities and a delivery roadmap."),("Design","Set the experience and the technical foundation."),("Develop","Build with AI assistance, peer review and unit tests."),("Validate","Test against functional and acceptance requirements."),("Release","Deploy through a defined CI/CD process."),("Scale","Improve performance, reliability and features.")])+'</ol>','field-pale','How a pod delivers')
b+=band(cards([("AI speeds the work","It supports research, coding, review, testing and documentation."),("People own the result","An experienced engineer reviews every AI-generated output."),("You see progress weekly","Regular demonstrations, sprint reports and visible risks."),("Nothing lives in one head","Technical, API and deployment documentation is kept up to date."),("Capacity can change","Resize the pod as priorities shift."),("One point of contact","Your delivery manager is accountable for the outcome.")]),'field-white','What you can count on')
add('/hire-ai-developers/','AI Commando pods and pricing | AAPNA Infotech','Hire an AI-enabled product engineering pod from $15,900 a month. Compare Ignite, Momentum and Scale teams, hours and included roles.',b+cta("Which pod fits your roadmap?","Share your product stage and priorities. We will recommend a team."),[{"@type":"Service","name":"AI Commando pods","url":SITE+"/hire-ai-developers/","provider":{"@id":SITE+"/#org"},"offers":[{"@type":"Offer","name":n+" Pod","price":p.replace('$','').replace(',',''),"priceCurrency":"USD"} for n,p,d,r in PODS]}],[("Home","/"),("AI Commandos","/hire-ai-developers/")])
# Products
add('/products/','Products | AAPNA Infotech','Mera Work, EA-AURA, Zeko AI, uKnowva HRMS and Fundoo Friday: products for productivity, decisions, hiring and engagement.',phead([("Home","/"),("Products",None)],"Products for the way companies work now","Tools for productivity, decisions, hiring and engagement.")+band('<div class="prods">'+''.join(f'<a href="{p["path"]}"><div class="ph">{im(p["img"],"")}</div><h2>{p["name"]}</h2><p>{p["lead"]}</p></a>' for p in PROD)+'</div>')+cta("See a product in action","Tell us which one, and we will arrange a demo."),cr=[("Home","/"),("Products","/products/")])
for p in PROD:
    b=phead([("Home","/"),("Products","/products/"),(p['name'],None)],p['head'],p['lead'],f'<div class="actions">{btn("Request a demo","/contact/")}</div>','<div class="vis fit">'+im(p['img'],p['name']+' product screen',False)+'</div>')
    b+=band(f'<div class="split"><h2>About {p["name"]}</h2><p class="lead">{E(p["intro"])}</p></div>')+band(cards(p['items']),'field-pale','What it does')
    b+=f'<section class="band" style="padding-block:56px 90px"><div class="wrap"><h2 style="font-size:21px;margin-bottom:18px">Other products</h2><div class="links">'+''.join(f'<a href="{q["path"]}">{q["name"]}</a>' for q in PROD if q is not p)+'</div></div></section>'
    add(p['path'],f'{p["name"]}: {p["tag"]} | AAPNA',p['lead'],b+cta(f'See {p["name"]} in action',"We will walk you through it using your own scenario."),[{"@type":"SoftwareApplication","name":p['name'],"applicationCategory":"BusinessApplication","operatingSystem":"Web","description":p['lead'],"url":SITE+p['path']}],[("Home","/"),("Products","/products/"),(p['name'],p['path'])],img=p['img'])
# Work
order=['ats','smart-home','timesheets','deliver-me','ea-aura','world-bank-nigeria','digital-insurance','rpa-mortgage','telecom','accessibility','onboarding','automotive','petrochemical','fee-calculator','client-portal','vendor-tracking','signing-service','tee-time','recity','epr','smart-garbage','un-india','hexaware','psychological-publications','data-consolidation','chatbot','innovolve','anad','homework','hris','maps']
assert sorted(order)==sorted(C)
add('/work/','Our work | AAPNA Infotech','Case studies, portfolio, clients and testimonials from AAPNA Infotech.',phead([("Home","/"),("Work",None)],"Proof, not promises","See what we built, who we built it for and what they said.")+band('<div class="three">'+''.join(case(k) for k in order[:6])+'</div>'+f'<div class="actions">{btn("All case studies","/case-studies/","dark")}{btn("Portfolio","/our-portfolio/","text")}{btn("Clients","/clients/","text")}{btn("Testimonials","/client-speak/","text")}</div>','field-white','Selected projects')+cta(),cr=[("Home","/"),("Work","/work/")])
kinds=['All']+sorted({c['kind'] for c in C.values()})
add('/case-studies/','Case studies | AAPNA Infotech',f'{len(C)} case studies in mortgage, logistics, insurance, healthcare, energy and the public sector.',phead([("Home","/"),("Work","/work/"),("Case studies",None)],"Case studies","What was wrong, what we did and what changed.")+band(chips(kinds)+'<div class="three">'+''.join(case(k) for k in order)+'</div>')+cta(),cr=[("Home","/"),("Case studies","/case-studies/")])
for i,k in enumerate(order):
    c_=C[k];same=[q for q in order if q!=k and C[q]['kind']==c_['kind']]+[q for q in order if q!=k]
    sn=next((s_['name'] for s_ in S+IND if s_['path']==c_['service']),'')
    b=phead([("Home","/"),("Case studies","/case-studies/"),(c_['title'],None)],c_['title'],c_['line'],'',f'<div class="vis fit">{im(c_["img"],c_["title"],False) if c_["img"] else ringsvg()}</div>')
    b+=band(f'<div class="split"><dl class="facts"><div><dt>Sector</dt><dd>{c_["sector"]}</dd></div><div><dt>Type of work</dt><dd>{c_["kind"]}</dd></div><div><dt>Related service</dt><dd><a href="{c_["service"]}">{sn}</a></dd></div></dl><div><h2 style="margin-bottom:14px">The challenge</h2><p class="lead">{E(c_["challenge"])}</p><h2 style="margin:44px 0 18px">What we did</h2><ul class="did">'+''.join(f'<li>{E(d)}</li>' for d in c_['did'])+'</ul></div></div>')
    b+=band('<div class="split" style="align-items:center">'+(f'<div><span class="stat" style="color:#cddc6b;font-size:clamp(46px,6.6vw,96px)">{c_["stat"][0]}</span><span style="color:#fff">{c_["stat"][1]}</span></div>' if c_['stat'] else '<h2>What changed</h2>')+'<div>'+('<h2 style="margin-bottom:20px">What changed</h2>' if c_['stat'] else '')+'<ul class="results">'+''.join(f'<li>{E(r)}</li>' for r in c_['results'])+'</ul></div></div>','field-ink')
    if c_['quote']:b+=band(f'<figure class="quote"><blockquote>“{E(c_["quote"][0])}”</blockquote><figcaption>{E(c_["quote"][1])}</figcaption></figure>')
    b+=band('<div class="three">'+''.join(case(q) for q in list(dict.fromkeys(same))[:3])+'</div>','field-pale','More work like this')
    add(c_['path'],c_["title"]+(f' | {c_["sector"]} case study' if len(c_["title"]+c_["sector"])<48 else ' | Case study'),c_['line'],b+cta(),[{"@type":"Article","headline":c_['title'],"description":c_['line'],"author":{"@id":SITE+"/#org"},"publisher":{"@id":SITE+"/#org"},"mainEntityOfPage":SITE+c_['path']}],[("Home","/"),("Case studies","/case-studies/"),(c_['title'],c_['path'])],img=c_['img'],typ='article')
add('/our-portfolio/','Portfolio | AAPNA Infotech','Websites and applications built by AAPNA for companies, public institutions and non-profits.',phead([("Home","/"),("Work","/work/"),("Portfolio",None)],"Portfolio","A selection from hundreds of finished projects.")+band(chips(['All','Application','Website'])+'<div class="port">'+''.join(f'<div data-kind="{k}">{im(i,n)}<h3>{E(n)}</h3><p class="small muted">{k}</p></div>' for n,k,i in PORT)+'</div>')+cta(),cr=[("Home","/"),("Portfolio","/our-portfolio/")])
add('/clients/','Our clients | AAPNA Infotech','Organisations that work with AAPNA, from the World Bank and United Nations to startups.',phead([("Home","/"),("Work","/work/"),("Clients",None)],"Who we work with","Global institutions, enterprises, non-profits and startups.")+band(logos())+band('<ul class="tags">'+''.join(f'<li>{E(n)}</li>' for n in MORE_CLIENTS)+'</ul>','field-pale','Also on the list')+cta(),cr=[("Home","/"),("Clients","/clients/")])
add('/client-speak/','Client testimonials | AAPNA Infotech','What clients say about working with AAPNA teams.',phead([("Home","/"),("Work","/work/"),("Testimonials",None)],"In our clients' words","Feedback on our teams, and on the people in them.")+band('<div class="quotes">'+''.join(f'<figure><blockquote>“{E(q)}”</blockquote><figcaption><b>{n}</b>{r}</figcaption></figure>' for q,n,r in T)+'</div>')+cta(),cr=[("Home","/"),("Testimonials","/client-speak/")])
# Company
b=phead([("Home","/"),("About",None)],"Reliable by name","AAPNA takes its name from a Sanskrit word we translate as reliable. It is the standard we hold ourselves to.")
b+=band(f'<div class="split"><h2>A small, focused team since 2007</h2><div><p class="lead">We began in New Delhi with an asset-tracking system for the World Bank. Today our Commandos build and support software for clients in India, the US, Australia and the Middle East.</p><p style="margin-top:16px">We are not the largest development company. We bring experienced people who care about the result and stay with it.</p></div></div>')
b+=f'<section class="band field-ink" style="padding-block:52px"><div class="wrap"><ul class="results"><li>18+ years in business</li><li>200+ enterprise projects delivered</li><li>Offices or teams in four regions</li></ul></div></section>'
b+=band(cards([("Extreme passion","Quality is a daily habit, not a final check."),("Involved leadership","Our leaders take a personal part in every project."),("Commando execution","Small teams, clear goals and a plan to finish."),("Lasting relationships","Many of our clients have worked with us for years.")]),'field-pale','How we work')
b+=band('<ul class="did">'+''.join(f'<li>{t}</li>' for t in ["Be known as a great place to work","Improve quality every year","Never lose a relationship","Be the best at whatever we do","Put respect and honour first"])+'</ul>','field-white','Our core goals')
b+=band(people(LEAD[:4])+f'<div class="actions">{btn("Meet the team","/bandaaz/","dark")}{btn("Our journey","/journey-of-aapna/","text")}</div>','field-pale','Leadership')+band(badges(),'field-white','Certified and audited')+cta()
add('/about-us/','About AAPNA Infotech | Software company since 2007','AAPNA is an AI-enabled software engineering company founded in New Delhi in 2007, with teams serving the US, Australia, the Middle East and India.',b,cr=[("Home","/"),("About","/about-us/")])
add('/journey-of-aapna/','Our journey since 2007 | AAPNA Infotech','How AAPNA grew from a New Delhi startup to an international engineering team.',phead([("Home","/"),("About","/about-us/"),("Journey",None)],"From one World Bank project to four regions","The moments that shaped AAPNA.")+band('<ol class="time">'+''.join(f'<li><b>{y}</b><p>{E(t)}</p></li>' for y,t in JOURNEY)+'</ol>')+cta(),cr=[("Home","/"),("Journey","/journey-of-aapna/")])
def block(bk):
    k=bk[0]
    if k=='cards':return f'<div class="block"><h2>{bk[1]}</h2>{cards(bk[2])}</div>'
    if k=='text':return f'<div class="block split"><h2 style="font-size:clamp(26px,3vw,36px)">{bk[1]}</h2><div>'+''.join(f'<p style="margin-bottom:14px">{E(p)}</p>' for p in bk[2])+'</div></div>'
    if k=='steps':return f'<div class="block"><h2>{bk[1]}</h2><ol class="steps">'+''.join(f'<li><h3>{a}</h3><p>{E(d)}</p></li>' for a,d in bk[2])+'</ol></div>'
    if k=='people':return '<div class="block">'+(f'<h2>{bk[1]}</h2>' if bk[1] else '')+people(bk[2])+'</div>'
    if k=='photos':return f'<div class="block"><h2>{bk[1]}</h2><div class="photos">'+''.join(im(i,bk[1]) for i in bk[2])+'</div></div>'
    if k=='wide':return f'<figure class="block wide">{im(bk[1],bk[2])}<figcaption>{bk[2]}</figcaption></figure>'
    if k=='quote':return f'<figure class="block quote"><blockquote>“{E(bk[1])}”</blockquote><figcaption>{bk[2]}</figcaption></figure>'
    if k=='links':return f'<div class="block"><h2>{bk[1]}</h2><div class="links">'+''.join(f'<a href="{h}">{t}</a>' for t,h in bk[2])+'</div></div>'
    if k=='list':return f'<div class="block"><h2>{bk[1]}</h2><ul class="list">'+''.join(f'<li><b>{a}</b><span>{d}</span></li>' for a,d in bk[2])+'</ul></div>'
    if k=='awards':return f'<div class="block"><h2>{bk[1]}</h2>{badges()}</div>'
CAR={'/evp-employee-value-proposition/','/wfh/','/learning-and-development/','/fun-at-work-place/','/event-aapna/','/hackathon-2025/','/impact/','/great-place-to-work/'}
RES={'/webinars/','/join-our-podcast/','/news-update/','/at-a-glance/'}
for path,n,h,l,bl in PG:
    par=("Careers","/careers/") if path in CAR else ("Resources","/blog/") if path in RES else ("Team","/bandaaz/") if path.startswith('/bandaaz/') and path!='/bandaaz/' else ("About","/about-us/")
    end=cta("Want to work here?","Tell us what you do well.").replace('href="/contact/">Contact us','href="/careers/">See careers').replace('<a class="btn text" href="https://calendly.com/aapnainfotech/15min/">Book a 15-minute call</a>','') if path in CAR else cta()
    add(path,f'{n} | AAPNA Infotech',l,phead([("Home","/"),par,(n,None)],h,l)+band(''.join(map(block,bl)))+end,cr=[("Home","/"),par,(n,path)])
cf=f'<form class="form" data-form data-endpoint="" data-mail="recruitment@aapnainfotech.com" novalidate>{fld("a-name","Your name",msg="Enter your name.",ac="name")}{fld("a-email","Email","email",msg="Enter your email address.",ac="email")}{fld("a-area","Area of work",opts=["Engineering","Quality","Design","Business analysis","Delivery management","Sales and marketing","HR and administration"],req=False).replace(" (optional)","")}{fld("a-link","Link to your résumé or profile","url",msg="Add a link to your résumé or profile.")}{fld("a-note","What do you do well?","area",req=False,full=True)}<div class="full"><button class="btn">Send application</button></div><p class="note full" role="status" hidden></p></form>'
b=phead([("Home","/"),("Careers",None)],"We don't have rules. We have values.","Permanent remote work, a real path to grow and colleagues who help each other.",f'<div class="actions">{btn("Apply","#apply")}</div>'.replace('href="#apply"','href="/careers/#apply"'),f'<div class="vis">{im("goa-hardik-team-22","AAPNA colleagues on a team retreat in Goa",False)}</div>')
b+=band(cards([("Work from anywhere in India","AAPNA has been fully remote since 2020."),("Learn at every level","A three-level programme linked to promotion."),("Be recognised","Good work is noticed and rewarded."),("Speak to anyone","Leaders keep an open door, including to new joiners.")]),'field-white','What it is like here')
b+=band('<div class="photos">'+''.join(im(i,"AAPNA team retreat in Goa") for i in("goa-hardik-team-18","goa-hardik-team-31","goa-hardik-team-25"))+'</div><div class="links" style="margin-top:22px">'+''.join(f'<a href="{p[0]}">{p[1]}</a>' for p in PG if p[0] in CAR)+'</div>','field-pale','Life at AAPNA')
b+=f'<section class="band" id="apply"><div class="wrap split"><div><h2>Apply</h2><p style="margin-top:14px">Our HR team will compare your details with current openings. You can also write to <a href="mailto:recruitment@aapnainfotech.com">recruitment@aapnainfotech.com</a> or call +91 966-748-2186.</p></div>{cf}</div></section>'
add('/careers/','Careers | Remote software jobs at AAPNA Infotech','Join a fully remote software company with structured learning, open leadership and work for global clients.',b,cr=[("Home","/"),("Careers","/careers/")])
# Blog
A.sort(key=lambda a:a['date'],reverse=True)
add('/blog/','Blog and resources | AAPNA Infotech','Practical articles on AI, automation, low-code and mortgage technology.',phead([("Home","/"),("Resources",None)],"Ideas you can put to work","Practical writing on AI, automation, low-code and mortgage technology.")+band('<div class="posts">'+post(A[0],'h2','lead-post')+''.join(post(a,'h2') for a in A[1:])+'</div>')+band(f'<div class="links"><a href="/webinars/">Webinars</a><a href="/join-our-podcast/">Podcast</a><a href="/news-update/">News</a><a href="/at-a-glance/">Newsletters</a></div>','field-pale','Watch, listen and catch up')+cta(),cr=[("Home","/"),("Blog","/blog/")])
for a in A:
    b=f'<article><header class="phead"><div class="wrap"><div class="txt">{crumbs([("Home","/"),("Blog","/blog/"),(a["cat"],None)])}<h1 style="font-size:clamp(28px,3.3vw,48px)">{E(a["title"])}</h1><p class="lead">{E(a["dek"])}</p><p style="margin-top:20px">By {a["by"]}, {fdate(a["date"])}</p></div><div class="vis fit">{im(a["img"],"",False)}</div></div></header><div class="band" style="padding-top:60px"><div class="article">'+''.join(f'<h2>{E(h)}</h2><p>{E(p)}</p>' for h,p in a['body'])+('<div class="take"><h2>Key points</h2><ul class="did">'+''.join(f'<li>{E(t)}</li>' for t in a['take'])+'</ul></div>' if a['take'] else '')+'</div></div></article>'
    b+=band('<div class="posts">'+''.join(post(q) for q in sorted(A,key=lambda q:q['cat']!=a['cat']) if q is not a)[:0]+''.join(post(q) for q in [q for q in sorted(A,key=lambda q:q['cat']!=a['cat']) if q is not a][:3])+'</div>','field-pale','Read next')
    au={"@type":"Person","name":a['by']} if a['by']!='AAPNA Infotech' else {"@id":SITE+"/#org"}
    add(a['path'],a['title']+(' | AAPNA' if len(a['title'])<58 else ''),a['dek'],b+cta(),[{"@type":"BlogPosting","headline":a['title'],"description":a['dek'],"datePublished":a['date'],"author":au,"publisher":{"@id":SITE+"/#org"},"image":f'{SITE}/img/{a["img"]}.webp',"mainEntityOfPage":SITE+a['path']}],[("Home","/"),("Blog","/blog/"),(a['title'],a['path'])],img=a['img'],typ='article')
# Contact
fm=f'<form class="form" data-form data-endpoint="" data-mail="info@aapnainfotech.com" novalidate>{fld("c-name","Your name",msg="Enter your name.",ac="name")}{fld("c-email","Work email","email",msg="Enter your email address.",ac="email")}{fld("c-company","Company",req=False,ac="organization")}{fld("c-topic","What do you need?",opts=["An AI Commando pod","A new application","Automation or integration","Quality assurance","Support for existing software","A product demo","Something else"],req=False).replace(" (optional)","")}{fld("c-msg","Tell us about the project","area",msg="Tell us a little about the project.",full=True)}<div class="full"><button class="btn">Send message</button></div><p class="note full" role="status" hidden></p></form>'
b=phead([("Home","/"),("Contact",None)],"Tell us what you are trying to solve","We will reply with questions, a suggested team or an honest no.")
b+=band(f'<div class="split">{fm}<div class="offices"><div><h2 style="font-size:21px;margin-bottom:8px">Prefer to talk?</h2><p><a href="https://calendly.com/aapnainfotech/15min/">Book a 15-minute call</a> or email <a href="mailto:info@aapnainfotech.com">info@aapnainfotech.com</a>.</p></div><div><h3>India</h3><p>New Delhi<br>+91 966-748-2186 (HR)</p></div><div><h3>United States</h3><p>Pittsburgh and Dallas<br><a href="mailto:sales@aapnainfotech.com">sales@aapnainfotech.com</a></p></div><div><h3>Australia</h3><p>Toowong, Brisbane<br>+61 418-899-645<br><a href="mailto:sales@aapnainfotech.com.au">sales@aapnainfotech.com.au</a></p></div><div><h3>Middle East</h3><p>UAE and Oman</p></div></div></div>').replace('class="split">','class="split contact">',1)
b+=band(f'<div class="split"><h2>Before you ask</h2>{faq([QUOTE,OWN,("Will you sign an NDA?","Yes. An NDA is available before you share details."),SUPPORT])}</div>','field-pale')
add('/contact/','Contact AAPNA Infotech','Start a project, request a demo or book a 15-minute call. Offices and teams in India, the US, Australia and the Middle East.',b,[faqld([QUOTE,OWN,SUPPORT])],[("Home","/"),("Contact","/contact/")])
add('/privacy-policy/','Privacy policy | AAPNA Infotech','How AAPNA Infotech handles personal information.',phead([("Home","/"),("Privacy policy",None)],"Privacy policy","How we handle the information you give us.")+band('<div class="article"><p class="note">Policy text to be supplied by AAPNA. The current site\'s policy page has no readable text to carry over.</p></div>'),cr=[("Home","/"),("Privacy policy","/privacy-policy/")],noindex=True)
add('/404/','Page not found | AAPNA Infotech','Page not found.',phead([("Home","/"),("Not found",None)],"That page has moved or never existed","Try the menu above, or start from one of these.",f'<div class="actions">{btn("Services","/services/")}{btn("Case studies","/case-studies/","dark")}{btn("Contact","/contact/","text")}</div>'),noindex=True)
# Style guide
sw=[("Olive","#92a33a","Lead colour, large fields"),("Ink","#1c2411","Text and dark fields"),("Lime","#c9d97a","Actions and highlights"),("Night","#12140c","Dark sections"),("Stone","#f6f6f0","Page ground"),("Sage","#e9ecd8","Quiet fills"),("Deep olive","#5d6b1c","Links")]
b=phead([("Home","/"),("Design system",None)],"Design system","The parts every page is made from.")
b+=band('<div class="swatches">'+''.join(f'<div style="--k:{h}"><b>{n}</b>{h}<br><span class="small">{u}</span></div>' for n,h,u in sw)+'</div>','field-white','Colour')
b+=band('<div style="display:grid;gap:26px"><div><p class="muted small">Heading 1, Poppins 500, 32–64px</p><p style="font:400 clamp(32px,4.5vw,64px)/1.08 var(--display);color:var(--ink)">Built to finish the job</p></div><div><p class="muted small">Heading 2, Poppins 500, 26–46px</p><p style="font:400 clamp(26px,3.3vw,46px)/1.14 var(--display);color:var(--ink)">One accountable team</p></div><div><p class="muted small">Heading 3, Poppins 500, 19px</p><p style="font:400 19px/1.3 var(--display);color:var(--ink)">Quality engineering</p></div><div><p class="muted small">Lead, Poppins 400, 18–22px</p><p class="lead">Introduces a page or section in one or two sentences.</p></div><div><p class="muted small">Body, Poppins 400, 17px</p><p>Used for everything else, at no more than 64 characters a line.</p></div></div>','field-pale','Type')
b+=band(f'<div class="actions">{btn("Primary","/style-guide/")}{btn("Secondary","/style-guide/","dark")}{btn("Text link","/style-guide/","text")}</div><p style="margin-top:20px">Buttons are fully rounded, like the letters in the AAPNA wordmark. On hover, white rises from below.</p>','field-white','Buttons')
b+=band('<div>'+''.join(f'<div style="display:flex;align-items:center;gap:20px;padding:6px 0"><span style="width:90px">{n}px</span><span style="height:20px;width:{n}px;background:var(--olive)"></span></div>' for n in(8,16,24,40,64,112))+'</div>','field-pale','Spacing')
b+=band(f'<form class="form" data-form data-mail="info@aapnainfotech.com" novalidate>{fld("g-name","Text field",msg="This field is required.")}{fld("g-sel","Select",opts=["Option one","Option two"],req=False)}<div class="full"><button class="btn">Check the form</button></div><p class="note full" hidden></p></form>','field-white','Form fields')
b+=band('<div class="three">'+''.join(f'<div><div class="vis" style="min-height:0;aspect-ratio:5/4">{vid(n)}</div><p class="small" style="margin-top:10px">{t}</p></div>' for n,t in(('ai','Artificial intelligence'),('engineering','Software engineering'),('apps','Application development'),('automation','Automation and integration'),('quality','Quality assurance'),('digital','Digital and emerging tech')))+'</div>','field-pale','Films','One short scene for each practice, cut from the AAPNA brand film.')
add('/style-guide/','Design system | AAPNA Infotech','AAPNA website design system.',b,noindex=True,cr=[("Home","/"),("Design system","/style-guide/")])

# Header and footer
def L(items):return ''.join(f'<a href="{h}">{E(t)}{f"<small>{E(d)}</small>" if d else ""}</a>' for t,h,d in items)
pn=dict((p[0],p[1]) for p in PG)
def col(t,paths):return f'<div><h3>{t}</h3>'+L([(pn.get(p) or n,p,'') for n,p in paths])+'</div>'
def menu(t,inner):return f'<li><button aria-expanded="false">{t}</button><div class="panel"><div{" class=six" if t=="Services" else ""}>{inner}</div></div></li>'
hdr=f'''<a class="skip" href="#main">Skip to content</a><header class="top"><nav class="bar" aria-label="Main"><a class="brand" href="/"><img src="/img/logo.png" width="158" height="34" alt="AAPNA Infotech home"></a><button class="burger" aria-expanded="false" aria-label="Menu"><i></i><i></i></button><ul class="nav">'''
hdr+=menu('Services',''.join(f'<div><h3>{n}</h3>'+L([(x['name'],x['path'],'') for x in S if x['group']==g])+'</div>' for g,n,d in GROUPS)+'<div style="grid-column:1/-1"><a href="/services/"><b>All services</b></a></div>')
hdr+='<li><a href="/hire-ai-developers/">AI Commandos</a></li>'
hdr+=menu('Industries','<div>'.join(['']) + ''.join(f'<div>{L([(x["name"],x["path"],x["lead"])])}</div>' for x in IND))
hdr+=menu('Work',''.join(f'<div>{L([i])}</div>' for i in [("Case studies","/case-studies/","What was wrong, what we did, what changed"),("Portfolio","/our-portfolio/","Websites and applications"),("Clients","/clients/","Who we work with"),("Testimonials","/client-speak/","In our clients' words")]))
hdr+=menu('Products',''.join(f'<div>{L([(p["name"],p["path"],p["tag"])])}</div>' for p in PROD))
hdr+=menu('Company',col('About',[("About us","/about-us/"),("Our journey","/journey-of-aapna/"),("","/partners/"),("","/aapna-ventures-in-australia/"),("","/awards-and-recognition/"),("","/corporate-social-responsibility/")])+col('People',[("","/bandaaz/"),("","/bandaaz/senior-management/"),("","/bandaaz/advisory-board/"),("","/bandaaz/international-team/")])+col('Careers',[("Careers","/careers/"),("","/evp-employee-value-proposition/"),("","/wfh/"),("","/learning-and-development/"),("","/great-place-to-work/")])+col('Culture',[("","/fun-at-work-place/"),("","/event-aapna/"),("","/hackathon-2025/"),("","/impact/")]))
hdr+=menu('Resources',''.join(f'<div>{L([i])}</div>' for i in [("Blog","/blog/","Practical articles"),("Webinars","/webinars/","Recorded sessions"),("Podcast","/join-our-podcast/","Startup Unleashed"),("News","/news-update/","Company updates"),("Newsletters","/at-a-glance/","AAPNA at a glance")]))
hdr+=f'<li class="only">{btn("Talk to us","/contact/")}</li></ul>{btn("Talk to us","/contact/")}</nav></header>'
def fc_(t,l):return f'<div><h2>{t}</h2><ul>'+''.join(f'<li><a href="{h}">{n}</a></li>' for n,h in l)+'</ul></div>'
ftr=f'''<footer class="band field-ink foot"><div class="wrap"><div class="cols"><div><img src="/img/logo-light.png" width="170" height="36" alt="AAPNA Infotech" loading="lazy"><p>AI-enabled engineering teams for hard software problems, since 2007.</p><p style="margin-top:14px"><a href="mailto:info@aapnainfotech.com">info@aapnainfotech.com</a><br>New Delhi, Pittsburgh, Dallas, Brisbane, UAE and Oman</p><div class="social"><a href="https://www.linkedin.com/company/aapna-infotheek-pvt-ltd">LinkedIn</a><a href="https://www.youtube.com/c/AAPNAInfotechPvtLtd">YouTube</a><a href="https://www.instagram.com/aapnainfotech/">Instagram</a><a href="https://www.facebook.com/AAPNAInfotech/">Facebook</a><a href="https://twitter.com/AapnaInfotech">X</a></div></div>'''
ftr+=fc_('Services',[("AI and agents","/applied-ai-agentic-solutions/"),("Custom software","/services/custom-software-development-company/"),("Mobile apps","/services/app-development-company/"),("Automation","/robotic-process-automation/"),("QA testing","/quality-assurance/"),("All services","/services/")])+fc_('Industries',[(x['name'],x['path']) for x in IND])+fc_('Work',[("Case studies","/case-studies/"),("Portfolio","/our-portfolio/"),("Clients","/clients/"),("Testimonials","/client-speak/"),("Products","/products/")])+fc_('Company',[("About","/about-us/"),("Careers","/careers/"),("Blog","/blog/"),("Awards","/awards-and-recognition/"),("Contact","/contact/")])
ftr+='</div><div class="base"><span>© 2026 AAPNA Infotech</span><a href="/privacy-policy/">Privacy policy</a><a href="/style-guide/">Design system</a><button class="motion">Pause motion</button></div></div></footer>'
FONT='<link rel="preload" href="/assets/fonts/poppins-500.woff2" as="font" type="font/woff2" crossorigin>'
ORG={"@type":"Organization","@id":SITE+"/#org","name":"AAPNA Infotech","url":SITE+"/","logo":SITE+"/img/logo.png","foundingDate":"2007","email":"info@aapnainfotech.com","sameAs":["https://www.linkedin.com/company/aapna-infotheek-pvt-ltd","https://www.youtube.com/c/AAPNAInfotechPvtLtd","https://www.instagram.com/aapnainfotech/","https://www.facebook.com/AAPNAInfotech/","https://twitter.com/AapnaInfotech"]}
AIVA='<div class="aiva"><button id="aopen" aria-expanded="false"><img src="/img/mark.svg" width="46" height="46" alt=""><span>Ask AIVA<small>Virtual assistant</small></span></button></div>'
def full(p):
    g=[ORG]+p['ld']
    if p['cr']:g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+h} for i,(n,h) in enumerate(p['cr'])]})
    og=f'{SITE}/img/{p["img"] or "ai-pods"}.webp'
    h=hdr.replace(f'<a href="{p["path"]}">',f'<a href="{p["path"]}" aria-current="page">') if p['path']!='/' else hdr
    return f'''<!DOCTYPE html>
<html lang="en"{" data-home" if p["path"]=="/" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p["title"])}</title>
<meta name="description" content="{E(p["desc"])}">
{'<meta name="robots" content="noindex">' if p['noindex'] else f'<link rel="canonical" href="{SITE}{p["path"]}">'}
<meta property="og:type" content="{p['typ']}"><meta property="og:title" content="{E(p["title"])}"><meta property="og:description" content="{E(p["desc"])}"><meta property="og:url" content="{SITE}{p["path"]}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#eef1e5"><link rel="icon" href="/img/mark.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/home4.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script>
</head>
<body>
{h}
<main id="main" tabindex="-1">
{p["body"]}
</main>
{ftr}
{AIVA}<script src="/assets/site.js" defer></script><script src="/assets/home4.js" defer></script>
</body>
</html>'''
shutil.rmtree('site',ignore_errors=True);shutil.rmtree('preview',ignore_errors=True)
os.makedirs('site/assets');os.makedirs('preview/img')
used=set(re.findall(r'/img/([\w-]+)\.webp',''.join(p['body'] for p in pages)+H4))|{'ai-pods'}
for d in('site/img','preview/img'):
    os.makedirs(d,exist_ok=True)
    for u in used:shutil.copy(f'img/{u}.webp',d)
    for v in('logo.png','logo-light.png','mark.svg'):shutil.copy(v,d)
shutil.copytree('media','site/media');shutil.copytree('media','preview/media');shutil.copytree('src/fonts','site/assets/fonts');shutil.copytree('src/fonts','preview/fonts');shutil.copy('src/site.css','site/assets');shutil.copy('src/site.js','site/assets')
for p in pages:
    f='site/404.html' if p['path']=='/404/' else f'site{p["path"]}index.html'
    os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(full(p))
idx=[p for p in pages if not p['noindex']]
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{p["path"]}</loc></url>\n' for p in idx)+'</urlset>\n')
open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
# Preview: same pages behind hash routes in one document
slug=lambda p:p.strip('/').replace('/','-') or 'home'
json.dump({slug(p['path']):[p['path'],p['title'],p['body']] for p in pages},open('preview/pages.json','w'),ensure_ascii=False,indent=0)
for v in('home4.css','home4.js'):shutil.copy('src/'+v,'preview');open('site/assets/'+v,'w').write(open('src/'+v).read().replace('url(img/','url(/img/'))
rel=lambda s:re.sub(r'src="/img/([\w-]+)\.webp"',r'data-i="\1"',s).replace('src="/img/','src="img/').replace('"/media/','"media/')
shutil.copy('src/site.css','preview/site.css');shutil.copy('src/site.js','preview/site.js');shutil.copy('src/preview.js','preview/preview.js')
open('preview/index.html','w').write(f'''<!DOCTYPE html>
<html lang="en" data-home><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AAPNA website revamp</title>
<meta name="claude:search" content="Full preview of the redesigned AAPNA Infotech website: homepage, services, case studies, products, team, careers, blog, contact and design system. Browse it like the live site using the menus. Dark olive and lime look with a cinematic video hero, scene selector, industry carousel, booking calendar and question assistant.">
<link rel="stylesheet" href="site.css"><link rel="stylesheet" href="home4.css"></head><body>
{rel(hdr)}<main id="main" tabindex="-1">{rel(home)}</main>{rel(ftr)}{rel(AIVA)}
<script src="site.js"></script><script src="home4.js"></script><script src="preview.js"></script></body></html>''')
print(len(pages),'pages',len(used),'images')

# Preview images travel in a few packs so the preview stays small to publish
import base64
first=list(dict.fromkeys(re.findall(r'/img/([\w-]+)\.webp',home)));rest=sorted(used-set(first));packs=[first]+[rest[i::4] for i in range(4)]
for i,k in enumerate(packs):json.dump({n:'data:image/webp;base64,'+base64.b64encode(open(f'img/{n}.webp','rb').read()).decode() for n in k},open(f'preview/images-{i}.json','w'),indent=0)
for n in used:os.remove(f'preview/img/{n}.webp')
