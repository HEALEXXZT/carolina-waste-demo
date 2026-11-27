"""Generate the Carolina Waste preview with portable links and pre-rendered HTML."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import os

OUT = Path(os.environ.get("SITE_OUTPUT", Path(__file__).parent / "dist"))
INDEXABLE = os.environ.get("SITE_INDEXABLE") == "1"
ORIGIN = "https://www.carolinawaste.com"
PHONE = '<a href="tel:+18435761100">843-576-1100</a>'
HOME = "services/residential"
BIZ = "services/commercial"
RENT = HOME + "/residential-roll-off"
JOBS_URL = "https://careers.wasteconnections.com/us/en/search-results?keywords=&location=North+Charleston%2C+SC%2C+USA&p=ChIJ4_kLOK9j_ogRcE30S8CaHgc"
APP = "wasteconnect-plus-app"
PORTAL = "https://myaccount.wcicustomer.com/"
APPLE = "https://apps.apple.com/us/app/wasteconnect/id6751504827"
PLAY = "https://play.google.com/store/apps/details?id=org.wcnx.app"
pages = {}

def add(path, title, description, group="Help & information"):
    pages[path] = (title, description, group)
    return path

add(APP, "WasteConnect+ mobile app", "Download WasteConnect+ for iPhone or Android to check pickup dates, get service alerts and manage bills with your MyAccount login.")
add("", "Trash pickup & dumpster rental in South Carolina", "Find residential trash pickup, commercial collection and roll-off dumpster rental with Carolina Waste in South Carolina.", "Home")
add("services", "Waste services", "Find collection for your home, a container for your business or a roll-off for your next project.", "Services")
add(HOME, "Residential services", "Choose the right pickup for your household, from everyday trash to items that need a separate trip. Check your address when arranging a new service.", "Services")
add(BIZ, "Commercial services", "Build a collection plan around your business hours, available space and the materials you discard.", "Services")
services = [
 (HOME+"/residential-garbage-pickup","Residential garbage pickup","Set up recurring curbside trash collection at home.","Tell us your street address so the team can confirm route availability, cart options and your first pickup.",HOME),
 (HOME+"/residential-recycling","Residential recycling","Arrange collection for recyclable materials at your home.","Check which materials your local route accepts before filling the cart. Keep food and liquids out of your recycling.",HOME),
 (HOME+"/residential-yard-waste","Yard waste pickup","Arrange collection for leaves, grass and branches.","Describe your yard debris and ask about bagging, bundling and placement requirements for your address.",HOME),
 (HOME+"/bulk-pick-up","Bulk item pickup","Plan a pickup for furniture and other large household items.","List each item and its approximate dimensions. Confirm acceptance and placement before bringing anything to the curb.",HOME),
 (RENT,"Dumpster rental","Choose a temporary roll-off container for cleanouts, remodeling or construction debris.","Share your project dates, material type and drop-off space. Confirm the container size, weight allowance and pickup arrangements with the team.","Dumpster rental"),
 (BIZ+"/commercial-waste-collection","Commercial waste collection","Arrange recurring dumpster service for stores, offices and other business properties.","Describe your busiest days and access hours so the team can recommend a container and collection frequency.",BIZ),
 (BIZ+"/commercial-organic-food-waste","Organic & food waste","Explore separate collection for food scraps from your business.","Describe the volume of food scraps you generate and where staff can keep a dedicated container.",BIZ),
 (BIZ+"/compactors","Commercial compactors","Explore compacting equipment for sites with high waste volumes.","Discuss your loading area, power access and daily waste stream before choosing equipment.",BIZ),
 (BIZ+"/industrial-and-manufacturing","Industrial & manufacturing","Plan collection around production schedules and site access.","Identify each material stream and tell the team about dock access and equipment clearances.",BIZ),
 ("services/industries","Industry-specific services","Plan a collection service around the needs of your facility.","Share your industry, location and collection requirements for a tailored proposal.",BIZ),
 ("services/landfill-transfer-stations","Landfill & transfer stations","Find disposal information before transporting material to a facility.","Call the facility to confirm the material, quantity and receiving arrangements before your trip.",BIZ),
 ("services/landfill-and-transfer-stations/carolina-landfill","Carolina Landfill","Find the Dorchester disposal facility for approved industrial and construction debris.","Carolina Waste identifies this facility as a Class II permitted landfill for industrial and construction and demolition debris.",BIZ),
 ("municipal","Municipal services","Discuss waste collection for a community or municipality.","Share your service boundary, collection needs and current contract requirements.",BIZ)]
for path,title,desc,details,group in services:
    add(path,title,desc,"For home" if group==HOME else "For business" if group==BIZ else group)

support = {
 "customer-service-missed-pick-up":("Report a missed pickup","Tell us your service address, pickup day and which cart was missed."),
 "customer-service-broken-container":("Report a damaged cart","Identify the cart and describe the damaged wheel, lid or container."),
 "customer-service-bulky-item-pickup":("Request a bulky item pickup","List the items you would like collected and where they are located."),
 "customer-service-i-am-moving":("Transfer service","Share your current address, move date and new service address."),
 "customer-service-cancel-service":("Cancel service","Provide your service address and the date you would like service to end."),
 "customer-service-vacation":("Vacation hold","Include the dates you will be away and your service address.")}
for path,(title,desc) in support.items(): add(path,title,desc,"Customer support")
for path,title,desc in [
 ("start-service","Start service","Choose your service and tell us where you need collection."),
 ("request-quote","Request a quote","Tell us about your location and waste needs to prepare a pricing request."),
 ("bill-pay","My Account","Review billing options, access payment history and sign in to the official customer portal."),
 ("make-a-payment","One-time payment","Continue to the official Carolina Waste one-time payment service."),
 ("pickup-schedule","Pickup schedule","Look up your current collection schedule and holiday information."),
 ("contact-us","Customer support","Find help with a pickup, a container or a change to your service."),
 ("locations","Our locations","Find office and disposal facility addresses, directions and telephone numbers."),
 ("about","About Carolina Waste","Meet the local waste collection business serving South Carolina homes and businesses."),
 ("dumpster-sizes","Dumpster sizes","Compare common roll-off container capacities for a cleanout or construction project."),
 ("disposal-recycle-guide","Disposal & recycling guide","Find the right next step for household trash, recyclables, yard debris and bulky items before putting them out for collection."),
 ("faq","Frequently asked questions","Get answers about coverage, pricing, scheduling and bulky materials."),
 ("commercial-rates","Commercial rates","Learn what to include when asking for business collection pricing."),
 ("charges-and-fees","Charges & fees","Review the factors that affect the cost of your waste service."),
 ("privacy-policy","Privacy policy","Read the official Carolina Waste privacy policy and learn about this preview."),
 ("supplemental-privacy-notice","Supplemental privacy notice","Access the official supplemental privacy notice."),
 ("supplemental-privacy-policy","Supplemental privacy policy","Access the official supplemental privacy policy details."),
 ("terms-of-use","Terms of use","Read the official website terms of use."),
 ("search","Search the site","Find services, collection information and customer support by name."),
 ("sitemap","Site directory","Browse all services and customer resources in one place.")]: add(path,title,desc)

icons = {
 "home":"<path d='m3 11 9-8 9 8M5 10v11h14V10M10 21v-7h4v7'/>",
 "business":"<path d='M3 21h18M5 21V4h10v17m0-12h4v12M8 8h1m2 0h1m-4 4h1m2 0h1m-4 4h1'/>",
 "dumpster":"<path d='M2 8h20l-3 10H5L2 8Zm4 11v1m11-1v1M8 11l1 4m3-4v4m4-4-1 4'/>",
 "phone":"<path d='m6 3 4 4-2 3c1 3 3 5 6 6l3-2 4 4-2 3C10 21 3 14 3 6Z'/>",
 "calendar":"<rect x='3' y='5' width='18' height='16' rx='3'/><path d='M7 3v4m10-4v4M3 10h18m-14 4h3m3 0h3'/>",
 "card":"<rect x='2' y='5' width='20' height='15' rx='3'/><path d='M2 10h20M6 15h4'/>",
 "help":"<path d='M4 14v-2a8 8 0 0 1 16 0v5q0 4-6 4'/><rect x='2' y='11' width='4' height='7' rx='2'/><rect x='18' y='11' width='4' height='7' rx='2'/>",
 "pin":"<path d='M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z'/><circle cx='12' cy='10' r='2.5'/>",
 "grid":"<rect x='3' y='3' width='7' height='7' rx='1.5'/><rect x='14' y='3' width='7' height='7' rx='1.5'/><rect x='3' y='14' width='7' height='7' rx='1.5'/><rect x='14' y='14' width='7' height='7' rx='1.5'/>",
 "menu":"<path d='M3 7h18M3 12h18M3 17h18'/>",
 "chat":"<path d='M3 4h18v13H9l-6 4V4Z'/><path d='M7 9h10M7 12h6'/>"}
def icon(name):
    return f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icons[name]}</svg>'
def href(path):
    route,mark,frag=path.partition("#")
    return os.path.relpath(OUT/route/"index.html", OUT/current).replace(os.sep,"/") + (mark+frag)
def link(path,label=None,cls=""):
    return f'<a class="{cls}" href="{href(path)}">{label or pages[path][0]}</a>'
def asset(name):
    return os.path.relpath(OUT/"assets"/name,OUT/current).replace(os.sep,"/")
def wordmark():
    return f'<img class="brand-logo" src="{asset("logo.svg")}" width="118" height="68" alt="Carolina Waste">'
def actions():
    if current in [service[0] for service in services]:
        service=quote(pages[current][0],safe="")
        return '<div class="actions">'+''.join(f'<a class="button {style}" href="{href(path)}?service={service}">{label}</a>' for path,label,style in [("start-service","Start service",""),("request-quote","Request a quote","outline")])+'</div>'
    return '<div class="actions">'+link("start-service","Start service","button")+link("request-quote","Request a quote","button outline")+'</div>'
def row(path,label=None): return link(path,f'<span>{label or pages[path][0]}</span><i aria-hidden="true">›</i>',"rowlink")
def rows(paths): return '<div class="rows">'+''.join(row(p) for p in paths)+'</div>'
def tag(s): return '<p class="eyebrow">'+s+'</p>'
def cards():
    items=[(HOME,"home","For your home","Curbside trash, recycling and bulky item pickup.","Residential services"),(BIZ,"business","For your business","Containers and pickups that fit your operation.","Commercial services"),(RENT,"dumpster","Dumpster rental","Roll-off containers for cleanouts and construction.","Explore dumpster rental")]
    return '<div class="cards">'+''.join(link(p,f'<img class="card-photo" loading="lazy" width="480" height="280" src="{asset(dict(home="residential.jpg",business="commercial.jpg",dumpster="rental.jpg")[ic])}" alt="">'+icon(ic)+f'<h3>{h}</h3><p>{d}</p><b>{a}</b>',"service-card") for p,ic,h,d,a in items)+'</div>'
faqs=[("How do I check service at my address?","Choose Start service and provide your service address and the type of collection you need. The local team can confirm availability."),("What affects my price?","Location, material type, container size and pickup frequency help determine your quote. For temporary rentals, ask about the rental period and weight allowance."),("Where can I find my collection day?","Current customers can use Pickup schedule to access the official lookup and holiday calendar."),("Can I put furniture out with my regular trash?","Request a bulky item pickup first. Describe your item so the team can confirm acceptance, price and placement.")]
def faq():
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
def address(landfill=False):
    name,street,city,tel=("Carolina Landfill","355 Harrison Road","Dorchester, SC 29437","843-462-2401") if landfill else ("Carolina Waste office","4230 Domino Avenue","North Charleston, SC 29405","843-576-1100")
    return f'<article class="address">{icon("pin")}<h3>{name}</h3><address>{street}<br>{city}</address><a href="tel:+1{tel.replace("-","")}">{tel}</a><a href="https://www.google.com/maps/dir/?api=1&amp;destination={quote(street+", "+city)}">Get directions</a></article>'
def option(title, group="", checked=False):
    attributes = (' checked' if checked else '') + (' disabled' if group else '')
    return f'<label class="option-pill" data-group="{escape(group)}"><input type="radio" name="service" value="{escape(title,quote=True)}" required{attributes}><span>{escape(title)}</span></label>'

def form(mode):
    inquiry = mode in support or mode == "contact-us"
    if inquiry:
        opts = ["General inquiry"] + [v[0] for v in support.values()]
        selected = support[mode][0] if mode in support else opts[0]
        choices = '<div class="option-list" role="radiogroup" aria-label="Inquiry topic">'+''.join(option(t, checked=t==selected) for t in opts)+'</div>'
    else:
        groups = [(HOME,"For my home","home","Curbside collection"),(BIZ,"For my business","business","Recurring collection"),("Dumpster rental","Rent a dumpster","dumpster","Temporary container")]
        choices = '<div class="choice-grid">'+''.join(f'<label class="choice"><input type="radio" name="group" value="{g}" required>{icon(ic)}<strong>{title}</strong><small>{desc}</small></label>' for g,title,ic,desc in groups)+'</div>'
        choices += '<div class="service-options" hidden><h3>Collection type</h3><div class="option-list" role="radiogroup" aria-label="Collection type">'+''.join(option(t,g) for _,t,_,_,g in services)+'</div></div>'
    return f'''<form class="request"><h2>{'Send a message' if inquiry else 'Plan your service'}</h2><p class="note">Demo request &middot; Use sample details.</p><fieldset disabled><legend>{'What do you need help with?' if inquiry else 'What service do you need?'}</legend>{choices}
    <div class="form-block"><h3>{icon('pin')} Collection address</h3><label>Street address<input name="address" autocomplete="address-line1" placeholder="House number and street" required maxlength="180" role="combobox" aria-autocomplete="list" aria-controls="address-options" aria-expanded="false" aria-describedby="lookup-note"></label><div class="suggestions" role="listbox" id="address-options" aria-label="Suggested addresses" hidden></div>
    <small id="lookup-note">Online suggestions use Photon and <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>. You can also enter the address manually.</small><div class="lookup-status" role="status"></div>
    <div class="fields"><label>City<input name="city" autocomplete="address-level2" required></label><label>ZIP code<input name="zip" autocomplete="postal-code" inputmode="numeric" pattern="[0-9]{{5}}(-[0-9]{{4}})?" placeholder="29405" required></label></div></div>
    <div class="form-block"><h3>{icon('chat')} Contact details</h3><div class="fields"><label>Your name<input name="name" autocomplete="name" required></label><label>Email address<input name="email" type="email" autocomplete="email" required></label></div><label>Additional details (optional)<textarea name="message" rows="3" maxlength="1500"></textarea></label></div>
    <button class="button" type="submit">Review demo request</button></fieldset><div class="result" role="status" tabindex="-1" hidden></div><noscript>For service, call {PHONE}.</noscript></form>'''

def locations():
    places=[("North Charleston office","4230 Domino Avenue, North Charleston, SC 29405"),("Dorchester landfill","355 Harrison Road, Dorchester, SC 29437")]
    pins=''.join(f'<button type="button" class="map-pin pin-{i}" data-place="{i}" aria-pressed="{str(i==0).lower()}">{icon("pin")}{name}</button>' for i,(name,_) in enumerate(places))
    listings=''.join(f'<div data-location="{i}">{address(bool(i))}<button type="button" class="map-show" data-map-query="{escape(street)}">Show street map</button></div>' for i,(_,street) in enumerate(places))
    return f'<div class="location-layout"><div class="region-map" aria-label="Regional location selector">{tag("South Carolina")}<h2>Our Lowcountry locations</h2>{pins}<small>Regional overview &middot; Schematic</small></div><div class="place-list">{listings}</div></div><section class="street-map" hidden><h2>Street map</h2><p role="status"></p><div class="map-frame"></div></section>'

def section(title,contents,kicker=""):
    return '<section class="section wrap">'+(tag(kicker) if kicker else '')+f'<h2>{title}</h2>'+contents+'</section>'
def collection_options():
    groups = [
        (HOME, [
            (HOME+"/residential-garbage-pickup", "Garbage pickup", "trash"),
            (HOME+"/residential-yard-waste", "Yard waste", "yard"),
            (HOME+"/residential-recycling", "Recycling", "recycling"),
            (HOME+"/bulk-pick-up", "Bulk item pickup", "bulk"),
            (RENT, "Home dumpster rental", "home-rental"),
        ]),
        (BIZ, [
            (BIZ+"/commercial-waste-collection", "Business waste collection", "business-trash"),
            (RENT, "Roll-off dumpster rental", "jobsite-rental"),
            (BIZ+"/commercial-organic-food-waste", "Organic &amp; food waste", "organics"),
            (BIZ+"/compactors", "Commercial compactors", "compactor"),
        ]),
    ]
    galleries = []
    for directory, entries in groups:
        tiles = []
        for route, title, photo in entries:
            thumbnail = f'<img src="{asset("option-"+photo+".jpg")}" width="440" height="330" loading="lazy" decoding="async" alt="">'
            tiles.append(link(route, f'<span class="option-photo">{thumbnail}</span><span class="option-title">{title}</span>', "collection-tile"))
        overview = link(directory, "All residential services" if directory==HOME else "All commercial services")
        galleries.append(f'<div class="collection-family"><div class="collection-heading"><h3>{pages[directory][0]}</h3>{overview}</div><div class="collection-grid">{"".join(tiles)}</div></div>')
    return '<div id="collection-options">'+''.join(galleries)+'</div>'

def home():
    quick=''.join(link(p,icon(ic)+f'<span>{t}</span><i aria-hidden="true">›</i>',"quicklink") for p,ic,t in [("customer-service-missed-pick-up","calendar","Report a missed pickup"),("customer-service-broken-container","dumpster","Replace a damaged cart"),("contact-us","help","Customer support")])
    hero=f'''<section class="hero"><div class="wrap hero-grid"><div class="hero-copy">{tag(icon("pin")+" North Charleston, South Carolina")}<h1>Trash pickup.<br><em>Closer to home.</em></h1><p>Weekly collection for your home, waste service for your business and dumpsters for your next big project.</p>{actions()}</div><figure class="hero-photo"><img src="{asset('collection.jpg')}" srcset="{asset('collection-720.jpg')} 720w, {asset('collection.jpg')} 1280w" sizes="(max-width:700px) 90vw, 46vw" width="1280" height="853" alt="Illustration of a collection truck on a tree-lined Lowcountry road" fetchpriority="high"><figcaption>Lowcountry collection <span>Illustrative photo</span></figcaption></figure></div></section><div class="quick wrap">{quick}</div>'''
    benefits='<div class="tiles">'+''.join(f'<article><h3>{h}</h3><p>{s}</p></article>' for h,s in [("A local number","Reach the North Charleston team for questions about your street or property."),("A quote for your site","Choose a container and collection frequency that suit your space."),("A clear next step","Access pickup schedules, holiday information and account help in one place.")])+'</div>'
    directories=collection_options()
    examples='<div class="tiles"><article><h3>A home renovation</h3><p>A homeowner preparing a kitchen remodel compares roll-off sizes and reserves space for delivery.</p>'+link("dumpster-sizes","Compare containers")+'</article><article><h3>A busy café</h3><p>A small kitchen separates food scraps and asks about a pickup frequency that fits its storage area.</p>'+link(BIZ+"/commercial-organic-food-waste","Explore food waste collection")+'</article></div>'
    review='<figure class="quote"><blockquote>“I wanted to know which container would fit our driveway. Comparing the sizes gave me a clear starting point.”</blockquote><figcaption>Illustrative customer review · Home renovation</figcaption></figure>'
    return hero+section("What can we help you with?",cards(),"Our services")+section("Why choose Carolina Waste?",benefits,"Our company")+section("Explore collection options",directories)+section("From request to first pickup",steps(),"Getting started")+section("What goes into your quote?",'<p class="intro">'+faqs[1][1]+'</p>'+link("request-quote","Request pricing","button"))+section("Projects like yours",examples,"Illustrative examples")+section("Customer voices",review)+section("Local people, local service",'<p class="intro">Carolina Waste serves South Carolina households and businesses from North Charleston, with the support of Waste Connections.</p>'+link("about","About the company","button outline"))+app_feature()+section("Common questions",faq())+section("Talk to the local team",'<div class="contact-grid">'+address()+form("contact-us")+'</div>',"Contact")
def steps():
    return '<ol class="steps">'+''.join(f'<li><strong>{h}</strong><p>{d}</p></li>' for h,d in [("Choose a service","Decide what you need collected and whether it is a one-time or recurring job."),("Share the address","The team checks the route, materials and available container sizes."),("Confirm the details","Review the price, placement and collection arrangements before starting.")])+'</ol>'

def directory():
    return ''.join('<section class="directory"><h2>'+group+'</h2>'+rows([p for p in pages if pages[p][2]==group])+'</section>' for group in dict.fromkeys(v[2] for v in pages.values()))

def official(path,label):
    return f'<a class="button" href="{ORIGIN}/{path}">{label}</a>'

def body(path):
    if not path: return home()
    title,desc,group=pages[path]
    opening=f'<div class="inner-head"><div class="wrap">{link("","Home","crumb")} <span aria-hidden="true">/</span> <span>{group}</span><h1>{title}</h1><p>{desc}</p></div></div>'
    if path in ("start-service","request-quote","contact-us") or path in support:
        inside='<div class="contact-grid"><aside>'+address()+('<p class="email-contact">Event recycling inquiries<br><a href="mailto:KCorwin@CarolinaWaste.com">KCorwin@CarolinaWaste.com</a></p>'+rows(support) if path=="contact-us" else '')+'</aside>'+form(path)+'</div>'
    elif path in ("services",HOME,BIZ):
        inside=(cards() if path=="services" else '')+rows([s[0] for s in services if path=="services" or s[4]==path or s[0]==RENT])
    elif path in [s[0] for s in services]:
        _,_,_,detail,owner=next(s for s in services if s[0]==path)
        related=["request-quote","dumpster-sizes","contact-us"] if path==RENT else [HOME if owner==HOME else BIZ,"disposal-recycle-guide","contact-us"]
        inside='<div class="detail-grid"><article><h2>Before you arrange service</h2><p>'+detail+'</p>'+actions()+'</article><aside><h3>Related resources</h3>'+rows(related)+'</aside></div>'
        if path=="services/landfill-transfer-stations": inside+=row("services/landfill-and-transfer-stations/carolina-landfill")
        if "carolina-landfill" in path: inside+=address(True)
        if path==RENT: inside+='<h2>Choose your container</h2>'+sizes()
    elif path=="dumpster-sizes": inside=sizes()+actions()
    elif path==APP:
        inside=app_feature(True)+'<div class="app-setup"><h2>Set up WasteConnect+</h2><ol class="steps"><li><strong>Install the app</strong><p>Select WasteConnect+ by Waste Connections in your phone’s app store.</p></li><li><strong>Sign in</strong><p>Use the same user ID and password you use for MyAccount.</p></li><li><strong>Choose your reminders</strong><p>Check the next collection date, enable notifications or review your billing options.</p></li></ol>'+link("bill-pay","My Account","button outline")+'</div>'
    elif path=="locations": inside=locations()
    elif path=="faq": inside=faq()+row("contact-us")
    elif path=="about": inside='<div class="detail-grid"><article><h2>Based in North Charleston</h2><p>Carolina Waste provides residential collection, business waste services and roll-off rentals with support from Waste Connections.</p><h3>Permitted disposal</h3><p>Carolina Waste describes its Dorchester landfill as a Class II permitted facility for industrial and construction debris.</p>'+row("services/landfill-and-transfer-stations/carolina-landfill")+'</article>'+address()+'</div>'
    elif path in ("search","sitemap"): inside=('<label class="filter">Search pages<input type="search" id="filter" placeholder="Try recycling or payment"></label><p id="matches" role="status"></p>' if path=="search" else '')+directory()
    elif path in ("commercial-rates","charges-and-fees"): inside='<h2>How your price is determined</h2><p>'+faqs[1][1]+'</p>'+rows(["dumpster-sizes","request-quote"])+official(path,"Read official pricing information")
    elif path=="disposal-recycle-guide": inside='<h2>Choose your material</h2>'+rows([HOME+"/residential-recycling",HOME+"/residential-yard-waste",HOME+"/bulk-pick-up","services/landfill-and-transfer-stations/carolina-landfill"])+official(path,"Open the official material guide")
    elif path=="pickup-schedule": inside='<h2>Find your collection day</h2><p>Current customers can look up their address and check the local holiday calendar with Carolina Waste.</p>'+official(path,"Open official schedule lookup")+'<section id="holidays" class="holiday"><h3>Hours &amp; holidays</h3><p>Check the local holiday calendar for collection changes on your route.</p>'+official(path,"Open official holiday calendar")+'</section>'+rows(["customer-service-missed-pick-up","customer-service-vacation"])
    elif path=="bill-pay":
        inside='<h2>Manage your account</h2><p>Sign in to see statements and payment history, set up automatic payments or update billing notifications.</p>'+f'<a class="button" href="{PORTAL}">Sign in to MyAccount</a>'+rows(["make-a-payment","pickup-schedule",APP,"contact-us"])
    elif path=="make-a-payment": inside='<h2>Continue to secure payment</h2><p>Have your account details ready. Payments are handled by the official Carolina Waste billing service.</p>'+official(path,"Open official billing service")+rows(["make-a-payment" if path=="bill-pay" else "bill-pay","contact-us"])
    else: inside='<h2>Official document</h2><p>The current document is available on the Carolina Waste website. Demo requests stay in your browser. Online street suggestions send the typed address to Photon. You can return here after reading the official document.</p>'+official(path,"Read "+title.lower())
    if path in [HOME,BIZ,RENT] or path.startswith("services/"):
        photo = "rental" if path == RENT else "residential" if path.startswith(HOME) else "commercial"
        image = f'<figure class="route-photo"><img src="{asset(photo+".jpg")}" width="450" height="600" alt="Illustrative {photo} waste service scene"><figcaption>Illustrative photo</figcaption></figure>'
        opening = opening.replace('<div class="wrap">','<div class="wrap route-head"><div>',1).replace('</p></div></div>','</p></div>'+image+'</div></div>')
    return opening+'<section class="section wrap inner-content">'+inside+'</section>'

def sizes():
    return '<div class="tiles sizes">'+''.join(f'<article>{icon("dumpster")}<h3>{n} cubic yards</h3><p>About {loads} pickup-truck loads.</p></article>' for n,loads in [(10,4),(20,8),(30,14),(40,16)])+'</div><p>Ask the team to confirm dimensions, weight limits and availability for your address.</p>'

def store_links():
    return f'<div class="store-links"><a href="{APPLE}">App Store</a><a href="{PLAY}">Google Play</a></div>'

def app_feature(detail=False):
    title = "Take your pickup schedule with you"
    copy = "Get collection reminders, see service changes and pay your bill from your phone."
    illustration = f'<div class="app-art" aria-hidden="true"><div class="app-screen"><b>WasteConnect<span>+</span></b><div>{icon("calendar")}Pickup schedule</div><div>{icon("chat")}Service alerts</div><div>{icon("card")}My bills</div></div></div>'
    more = '' if detail else link(APP,"Explore the app","app-more")
    return f'<section class="app-feature wrap"><div>{tag("WasteConnect+ mobile app")}<h2>{title}</h2><p>{copy}</p>{store_links()}{more}</div>{illustration}</section>'

def header():
    def navitem(p, label=None):
        active = ' aria-current="page"' if current==p else ''
        dest = p if p.startswith("https://") else href(p)
        return f'<a href="{escape(dest, quote=True)}"{active}>{escape(label or pages[p][0])}</a>'
    sections = [
        ("Services", [("For home",[(HOME,"Residential services")]+[(p,t) for p,t,_,_,g in services if g==HOME]),
                      ("For business",[(BIZ,"Commercial services")]+[(p,t) for p,t,_,_,g in services if g==BIZ]),
                      ("Rentals & resources",[(RENT,"Dumpster rental"),("dumpster-sizes","Dumpster sizes"),("disposal-recycle-guide","Disposal & recycling guide"),("services","All services")])]),
        ("Schedule",[("",[("pickup-schedule","Pickup schedule"),("pickup-schedule#holidays","Hours & holidays"),("customer-service-missed-pick-up","Report a missed pickup")])]),
        ("Contact",[("",[("contact-us","Contact us"),("locations","Our locations"),("request-quote","Request a quote"),*[(p,t) for p,(t,_) in support.items()],("faq","Frequently asked questions")])]),
        ("My Account",[("",[(PORTAL,"Sign in to MyAccount"),("bill-pay","Pay my bill"),("make-a-payment","One-time payment"),(APP,"WasteConnect+ app")])]),
        ("Our Company",[("",[("about","About us"),("locations","Our locations"),(JOBS_URL,"Employment"),("https://sustainability.wasteconnections.com/","Sustainability"),("sitemap","Site directory"),("search","Search the site")])])]
    def dropdown(name,columns):
        content=''.join('<div>'+(f'<strong>{heading}</strong>' if heading else '')+''.join(navitem(p,t) for p,t in items)+'</div>' for heading,items in columns)
        return f'<details class="nav-group"><summary>{name}</summary><div class="nav-list{" nav-wide" if len(columns)>1 else ""}">{content}</div></details>'
    groups=''.join(dropdown(name,cols) for name,cols in sections) + navitem(JOBS_URL, "Jobs")
    shortcuts = ''.join(navitem(p,t) for p,t in [("pickup-schedule","Schedule"),("contact-us","Contact"),("bill-pay","My Account"),(JOBS_URL,"Jobs")])
    promo = link(APP,icon("calendar")+'<b>WasteConnect+</b><span>Pickup reminders and bill pay on your phone.</span><u>Get the app</u>',"app-strip")
    return f'''<a class="skip" href="#main">Skip to content</a><div class="load-line" aria-hidden="true"></div>{promo}<header class="mast"><div class="utility"><div class="wrap"><div class="account-links">{shortcuts}</div></div></div><div class="wrap navbar">{link("",wordmark(),"logo")}<nav aria-label="Main navigation">{groups}</nav><div class="top-phone">{icon("phone")}{PHONE}</div>{link("start-service","Start service","button nav-start")}<button type="button" class="menu" aria-controls="mobile-menu" aria-expanded="false" aria-label="Open site menu">{icon("menu")}</button></div><nav class="mobile-menu wrap" id="mobile-menu" aria-label="Site menu" hidden>{navitem("","Home")}{groups}{navitem("start-service","Start service")}{PHONE}</nav></header>'''

def footer():
    nav="".join(link(p,l) for p,l in [("services","All services"),("locations","Locations"),("about","Our company"),("sitemap","Site directory"),("search","Search")])
    nav += f'<a href="{escape(JOBS_URL, quote=True)}">Jobs</a>'
    dock=''.join(f'<a href="{href(p)}" data-tab="{key}"'+(' aria-current="page"' if current==p else '')+f'>{icon(ic)}<span>{t}</span></a>' for p,key,ic,t in [("","home","home","Home"),("services","services","grid","Services"),("start-service","start","dumpster","Start service"),("locations","places","pin","Locations")])
    dock+=f'<button type="button" class="dock-menu" aria-controls="mobile-menu" aria-expanded="false">{icon("menu")}Menu</button>'
    return '<footer><div class="wrap footgrid"><div>'+link("",wordmark(),"logo")+'<p>4230 Domino Avenue<br>North Charleston, SC 29405</p>'+PHONE+'</div><nav aria-label="Footer">'+nav+'</nav><div class="footer-app"><strong>WasteConnect+</strong><p>Manage service on your phone.</p>'+link(APP,"About the app")+store_links()+'</div><nav aria-label="Policies">'+''.join(link(p) for p in ["privacy-policy","terms-of-use","charges-and-fees"])+'</nav></div><div class="wrap fine">Carolina Waste · Independent design preview</div></footer><nav class="dock" aria-label="Quick navigation">'+dock+'</nav>'

def render(path):
    title,desc,_=pages[path]
    url=ORIGIN+"/"+(path+"/" if path else "")
    company={"@type":"LocalBusiness","@id":ORIGIN+"/#company","name":"Carolina Waste","url":ORIGIN,"telephone":"+1-843-576-1100","address":{"@type":"PostalAddress","streetAddress":"4230 Domino Avenue","addressLocality":"North Charleston","addressRegion":"SC","postalCode":"29405","addressCountry":"US"}}
    schema={"@context":"https://schema.org","@graph":[company,{"@type":"WebPage","name":title,"url":url,"description":desc,"inLanguage":"en-US","about":{"@id":company["@id"]}}]}
    if path in [service[0] for service in services]:
        schema["@graph"].append({"@type":"Service","name":title,"description":desc,"url":url,"areaServed":{"@type":"State","name":"South Carolina"},"provider":{"@id":company["@id"]}})
    if path=="faq":
        schema["@graph"][1].update({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    return f'''<!doctype html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{escape(title)} | Carolina Waste</title><meta name="description" content="{escape(desc,quote=True)}"><meta name="theme-color" content="#153e32"><meta name="robots" content="{'index,follow' if INDEXABLE else 'noindex,follow'}"><link rel="canonical" href="{url}"><meta property="og:title" content="{escape(title,quote=True)} | Carolina Waste"><meta property="og:description" content="{escape(desc,quote=True)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><link rel="stylesheet" href="{asset("style.css")}"><link rel="stylesheet" href="{asset("experience.css")}"><script type="application/ld+json">{json.dumps(schema)}</script><script defer src="{asset("site.js")}"></script></head><body>{header()}<main id="main">{body(path)}</main>{footer()}</body></html>'''
for current in pages:
    folder=OUT/current
    folder.mkdir(parents=True,exist_ok=True)
    (folder/"index.html").write_text(render(current),encoding="utf-8")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{ORIGIN}/{p}{"/" if p else ""}</loc></url>' for p in pages)+'</urlset>',encoding="utf-8")
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+ORIGIN+"/sitemap.xml\n",encoding="utf-8")
print(f"Built {len(pages)} pages")
