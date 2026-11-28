"""Page content for OkinawaIslandGuide.com.

Every page is plain HTML written into static files at build time, so search engines and
AI answer engines read the full text without running any JavaScript.

Each page: path, title (<title>), h1, kicker, description (meta), lead (the direct answer
shown first), facts (quick facts box), body (HTML), faq [(q, a)], sources [(name, url)],
related [paths], checked (ISO date the facts were last checked).

House rules: British/Canadian spelling (colour, centre, travelling). Every price, time and
rule comes from a source listed on the page, checked on the date shown.
Affiliate links use rel="sponsored nofollow noopener". Placeholders for links not yet
generated are marked <!-- AFFILIATE: ... --> and carry a plain official link meanwhile.
"""

AFF = 'rel="sponsored nofollow noopener" target="_blank"'

PAGES = [
# ------------------------------------------------------------------ SHURI CASTLE
{
"path": "/naha/shuri-castle/",
"title": "Shuri Castle Guide 2026-27: Main Hall Reopening, Tickets and Reservations | Okinawa Island Guide",
"h1": "Shuri Castle: visiting the rebuilt main hall",
"kicker": "Naha",
"description": "Shuri Castle's rebuilt main hall (Seiden) reopened on 23 November 2026. How the timed reservations work, prices, opening hours, and how to get there from Naha.",
"lead": "Shuri Castle's main hall, the Seiden, reopened to visitors on 23 November 2026, seven years after it burned down. To go inside you need a ticket with a timed Seiden reservation, which costs nothing extra: adult admission to the paid area is &yen;1,000 either way. The gates and gardens around the castle stay free to walk.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Shuri, Naha (15-minute walk from Shuri Station)"),
    ("Adult ticket", "&yen;1,000 paid area, from 23 Nov 2026"),
    ("Main hall", "Timed reservation required, no extra charge"),
    ("Allow", "2 to 3 hours"),
],
"body": """
<h2 id="reopening">The main hall is open again</h2>
<p>Shuri Castle was the royal court of the Ryukyu Kingdom, which ruled Okinawa from 1429 to 1879. The castle was destroyed in the Battle of Okinawa in 1945, rebuilt in 1992, and lost its main hall and several other buildings to a fire on 31 October 2019.</p>
<p>The rebuilt Seiden opened to the public at noon on 23 November 2026. The castle grounds stayed open throughout the rebuild, so the gates, walls and lookouts are much as they have been for years. When we last checked, the halls either side of the main hall were still being rebuilt, with no date announced.</p>

<h2 id="tickets">Tickets and Seiden reservations</h2>
<p>There are two kinds of ticket for the paid area, and both cost the same:</p>
<ul>
  <li><strong>With a Seiden reservation:</strong> you pick a date and time slot and can go inside the main hall, plus the rest of the paid area.</li>
  <li><strong>Without a reservation:</strong> the rest of the paid area and the outside of the main hall only. You can't go inside the Seiden on this ticket.</li>
</ul>
<div class="table-wrap"><table>
  <caption>Paid area admission from 23 November 2026</caption>
  <thead><tr><th scope="col">Visitor</th><th scope="col">Price</th></tr></thead>
  <tbody>
    <tr><th scope="row">Adult</th><td>&yen;1,000</td></tr>
    <tr><th scope="row">High school student</th><td>&yen;760</td></tr>
    <tr><th scope="row">Elementary and junior high school</th><td>&yen;370</td></tr>
    <tr><th scope="row">Under 6</th><td>Free</td></tr>
  </tbody>
</table></div>
<p>Adult admission was &yen;400 before the reopening, so older guides and reviews quote the old price.</p>

<h3 id="when-to-book">When reservations open</h3>
<p>Individual tickets go on sale at 13:00 (Japan time) on the 1st of the month, two months before the month you want to visit. February 2027 went on sale on 1 December 2026, and March 2027 goes on sale on 1 January 2027. Book through the castle's official <a href="https://oki-park.jp/shurijo/ticket_guide/" rel="noopener" target="_blank">ticket page</a>.</p>
<div class="notice"><p><strong>No reservation?</strong> If slots are left on the day, you can still book online until 15 minutes before a slot starts, or buy at the K&#333;fukumon ticket window. In the first weeks after the reopening, expect popular slots to sell out.</p></div>
<p>You can change the date of an individual ticket until the day before your visit, and get a refund up to two days before. Annual pass holders and visitors who get in free still need a Seiden reservation to go inside the main hall; only children under 6 don't.</p>

<h3 id="slot">Choosing your time slot</h3>
<p>The walk from the station takes longer than it looks on a map. The castle advises booking a slot that starts 40 to 50 minutes after you expect to arrive at Shuri Station, or 30 to 50 minutes after you park nearby. You show your QR code at the H&#333;shinmon gate.</p>

<h2 id="hours">Opening hours</h2>
<div class="table-wrap"><table>
  <caption>Shuri Castle Park opening hours</caption>
  <thead><tr><th scope="col">Season</th><th scope="col">Free area</th><th scope="col">Paid area</th><th scope="col">Last Seiden slot</th></tr></thead>
  <tbody>
    <tr><th scope="row">April to November</th><td>8:00 to 19:30</td><td>8:30 to 19:00 (tickets until 18:30)</td><td>18:00 to 18:29</td></tr>
    <tr><th scope="row">December to March</th><td>8:00 to 18:30</td><td>8:30 to 18:00 (last entry 17:30)</td><td>17:00 to 17:29</td></tr>
  </tbody>
</table></div>

<h2 id="free">What you can see for free</h2>
<p>You don't need a ticket for the outer part of the castle. The Shureimon and Kankaimon gates, the stone walls and Ky&#333;-no-uchi, a wooded sacred area with walking paths and two lookouts over Naha, are all free. If the main hall slots are sold out, the free area is still worth an hour.</p>
<p>A short walk west of the castle is Tamaudun, the royal mausoleum built in 1501 for the Ryukyu kings. Like the castle, it is part of a UNESCO World Heritage listing.</p>

<h2 id="getting-there">Getting there</h2>
<ul>
  <li><strong>Monorail:</strong> take the Yui Rail from Naha Airport or central Naha to Shuri Station, then walk about 15 minutes to Shureimon. From the airport the whole trip takes about 45 minutes.</li>
  <li><strong>Car:</strong> the park has a car park, but it fills on busy days. Leaving the car at your hotel and taking the monorail is usually easier.</li>
  <li><strong>Tour:</strong> half-day and full-day Naha tours often include Shuri Castle with transport and a guide.</li>
</ul>
<div class="book">
  <h3>Tours that include Shuri Castle</h3>
  <p>If you'd rather not plan the day yourself, compare guided tours of Shuri and Naha. Check whether a tour includes a Seiden reservation or only the outer castle.</p>
  <p><!-- GYG cmp / Viator campaign = okinawaislandguide --><a href="https://www.getyourguide.com/s/?q=Shuri%20Castle&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Shuri Castle tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Shuri%20Castle&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>Shuri Castle tours on Viator</a></p>
</div>

<h2 id="tips">Tips for your visit</h2>
<ul>
  <li>Book your Seiden slot as soon as sales open for your month, especially for weekends and Japanese holidays.</li>
  <li>Wear comfortable shoes. The approach is uphill on stone paving, and slippery after rain.</li>
  <li>Go early or late to avoid tour groups, and save the lookouts at Ky&#333;-no-uchi for the end of the day.</li>
  <li>Combine the castle with Tamaudun and the stone-paved Kinjo-ch&#333; lane, which runs downhill from the castle through old Shuri.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Shuri Castle open now?", "Yes. The grounds stayed open during the rebuild, and the rebuilt main hall (Seiden) reopened on 23 November 2026."),
    ("Do I need a reservation for Shuri Castle?", "Only to go inside the main hall. The free outer area needs no ticket, and a ticket without a reservation covers the rest of the paid area. The Seiden needs a ticket with a timed reservation."),
    ("How much does Shuri Castle cost?", "From 23 November 2026, adult admission to the paid area is &yen;1,000, with or without a Seiden reservation. The reservation itself costs nothing extra."),
    ("How long do you need at Shuri Castle?", "Allow two to three hours for the free area, the paid area and the main hall, plus time to walk from Shuri Station."),
    ("How do I get to Shuri Castle from Naha Airport?", "Take the Yui Rail monorail to Shuri Station and walk about 15 minutes. The whole trip takes about 45 minutes."),
],
"sources": [
    ("Shurijo Castle Park: Seiden ticket guide (official)", "https://oki-park.jp/shurijo/ticket_guide/"),
    ("Shurijo Castle Park (official site)", "https://oki-park.jp/shurijo/en/"),
    ("Visit Okinawa Japan: Seiden reservations notice", "https://visitokinawajapan.com/?p=18945"),
    ("japan-guide.com: Shuri Castle reopening", "https://www.japan-guide.com/news/shuri-castle-reopening.html"),
    ("Edo Legacy Travel: Shuri Castle key points", "https://edolegacytravel.metro.tokyo.lg.jp/spots/shuri-castle/"),
    ("GOOD LUCK TRIP: Shuri Castle access and hours", "https://www.gltjp.com/en/article/item/20342/"),
],
"related": ["/north/churaumi-aquarium/"],
},

# ------------------------------------------------------------- CHURAUMI AQUARIUM
{
"path": "/north/churaumi-aquarium/",
"title": "Okinawa Churaumi Aquarium Guide: Tickets, Hours and Getting There | Okinawa Island Guide",
"h1": "Okinawa Churaumi Aquarium: tickets, hours and how to get there",
"kicker": "Northern Okinawa",
"description": "Plan a visit to Okinawa Churaumi Aquarium: 2026-27 ticket prices, opening hours, the whale shark tank, and how to get there from Naha by car, bus or tour.",
"lead": "Okinawa Churaumi Aquarium is in Ocean Expo Park on the Motobu Peninsula, about two hours' drive north of Naha Airport. Adult tickets cost &yen;2,180, it opens at 8:30 every day, and its giant Kuroshio Sea tank holds whale sharks and manta rays. Most visitors drive or take a day tour, because the bus takes about three hours each way.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Ocean Expo Park, Motobu Peninsula"),
    ("Adult ticket", "&yen;2,180"),
    ("Hours", "8:30 to 18:30 most of the year"),
    ("From Naha Airport", "About 2 hours by car"),
],
"body": """
<h2 id="why-go">Why it's worth the trip</h2>
<p>The aquarium's centrepiece is the Kuroshio Sea tank on the second floor, home to whale sharks, the world's largest fish, and manta rays. The aquarium sits on the coast inside Ocean Expo Park, so most people make a full day of it with the beach, the dolphin and turtle areas outside, and nearby Kouri Island.</p>

<h2 id="tickets">Ticket prices</h2>
<div class="table-wrap"><table>
  <caption>Churaumi Aquarium admission (tax included)</caption>
  <thead><tr><th scope="col">Visitor</th><th scope="col">Day ticket</th><th scope="col">Annual passport</th></tr></thead>
  <tbody>
    <tr><th scope="row">Adult</th><td>&yen;2,180</td><td>&yen;4,360</td></tr>
    <tr><th scope="row">High school student</th><td>&yen;1,440</td><td>&yen;2,880</td></tr>
    <tr><th scope="row">Elementary and junior high school</th><td>&yen;710</td><td>&yen;1,420</td></tr>
    <tr><th scope="row">Under 6</th><td>Free</td><td>Not needed</td></tr>
  </tbody>
</table></div>
<p>The annual passport costs the same as two visits, so it pays off if you'll come back during your trip. Your ticket lets you leave and come back in on the same day, which is handy for lunch or the beach.</p>
<div class="book">
  <h3>Buy tickets before you go</h3>
  <p>Buying online saves queueing at the ticket desk in busy periods. Booking sites often bundle the aquarium with transport from Naha.</p>
  <p><!-- TP sub-IDs oig-churaumi-* --><a href="https://klook.tpx.lu/iv1iawWK" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://kkday.tpx.lu/LyIXDHLs" {AFF}>on KKday</a> &middot; <a href="https://tiqets.tpx.lu/vsqY0Uok" {AFF}>on Tiqets</a></p>
</div>

<h2 id="hours">Opening hours</h2>
<p>The aquarium opens at 8:30 every day. It closes at 18:30 for most of the year (last entry 17:30) and stays open later in the peak season: until 20:00 during Golden Week (late April to early May) and late July, and until 21:00 throughout August. It has no scheduled closing days through March 2027, but it can close at short notice for typhoons.</p>
<p>The outdoor area, with the Okichan Theater dolphin shows, the Dolphin Lagoon, the Sea Turtle Pool and the Manatee Pool, keeps shorter hours: 8:30 to 17:30 off season, and until 19:00 in peak periods. Dolphin shows are sometimes paused for maintenance, so check the aquarium's site before you plan around one.</p>

<h2 id="getting-there">Getting there from Naha</h2>
<div class="table-wrap"><table>
  <caption>Ways to reach the aquarium from Naha Airport</caption>
  <thead><tr><th scope="col">How</th><th scope="col">Time</th><th scope="col">Good for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Rental car</th><td>About 2 hours via the Okinawa Expressway</td><td>Most visitors; lets you add Kouri Island and the north</td></tr>
    <tr><th scope="row">Express bus</th><td>About 3 hours</td><td>Non-drivers on a budget</td></tr>
    <tr><th scope="row">Day tour from Naha</th><td>Full day, round trip</td><td>No driving and no planning</td></tr>
  </tbody>
</table></div>
<ul>
  <li><strong>By car:</strong> parking at Ocean Expo Park is free. The north gate car park (P7) is closest to the aquarium. For a car's navigation, search "Ocean Expo Park" or use mapcode 553075797. To hire a car, see <a href="/plan/car-rental/">Renting a car in Okinawa</a>.</li>
  <li><strong>By bus:</strong> the Yanbaru Express Bus and routes 111 and 117 run from Naha Airport. The Okinawa Airport Shuttle also serves the aquarium, but its departures from Naha Airport are suspended from 15 October 2026 to 31 January 2027. From the aquarium's bus stop it's about a 10-minute walk. Check each company's timetable before you travel.</li>
</ul>
<div class="book">
  <h3>Day tours from Naha</h3>
  <p>Popular day tours combine the aquarium with Kouri Island, the Bise fukugi tree lane and other northern sights, with hotel pick-up in Naha. Check whether admission is included.</p>
  <p><!-- GYG cmp=okinawaislandguide; KKday = oig-churaumi-tour-kkday --><a href="https://www.getyourguide.com/s/?q=Churaumi%20Aquarium&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Churaumi day tours on GetYourGuide</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>on KKday</a></p>
</div>

<h2 id="plan-day">Planning your day</h2>
<ul>
  <li><strong>Go early.</strong> Tour buses arrive mid-morning. At 8:30 you'll often have the Kuroshio Sea tank's viewing window almost to yourself.</li>
  <li><strong>Allow two to three hours</strong> for the aquarium itself, plus time outside for the dolphins and turtles.</li>
  <li><strong>Add nearby sights.</strong> Kouri Island, reached by a long bridge, is about 30 minutes' drive away. The fukugi tree-lined lanes of Bise village are next to the park.</li>
  <li><strong>Make it a two-day trip.</strong> Staying in Motobu or Nago saves four hours of driving and lets you add <a href="/north/junglia/">Junglia</a>, the theme park that opened nearby in 2025.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is Churaumi Aquarium?", "Adult tickets cost &yen;2,180, high school students &yen;1,440 and elementary or junior high students &yen;710. Children under 6 get in free."),
    ("How long does it take to get to Churaumi Aquarium from Naha?", "About two hours by car from Naha Airport, or about three hours by express bus."),
    ("Can you see whale sharks at Churaumi Aquarium?", "Yes. Whale sharks and manta rays live in the Kuroshio Sea tank on the second floor."),
    ("Is Churaumi Aquarium open every day?", "It has no scheduled closing days through March 2027, but it can close temporarily for typhoons."),
    ("Can I leave and come back in?", "Yes, on the same day, with your admission ticket."),
],
"sources": [
    ("Okinawa bus information: service notices", "https://kotsu-okinawa.org/en/"),
    ("Okinawa Churaumi Aquarium: fees (official)", "https://churaumi.okinawa/en/guide/info/"),
    ("Okinawa Churaumi Aquarium: hours and closures (official)", "https://churaumi.okinawa/en/guide/hour/"),
    ("Okinawa Churaumi Aquarium: access (official)", "https://churaumi.okinawa/en/guide/access/"),
    ("Okinawa Churaumi Aquarium (official site)", "https://churaumi.okinawa/en/"),
],
"related": ["/naha/shuri-castle/"],
},
# ------------------------------------------------------------------------ JUNGLIA
{
"path": "/north/junglia/",
"title": "Junglia Okinawa Guide: Tickets, Premium Pass and Getting There | Okinawa Island Guide",
"h1": "Junglia Okinawa: tickets, Premium Pass and how to get there",
"kicker": "Northern Okinawa",
"description": "Junglia, Okinawa's jungle theme park near Nakijin: overseas visitor ticket prices, whether you need a Premium Pass, opening hours, and getting there by car or the Junglia Express bus.",
"lead": "Junglia is a large jungle-themed park in northern Okinawa, opened on 25 July 2025, with a dinosaur safari, rides, shows and a hot-spring spa. Overseas visitors pay &yen;8,800 for an adult 1 Day Ticket. The most popular attractions need a Premium Pass or a lucky draw, so if there's one ride you really want, buy the pass. It's 1.5 to 2 hours' drive from Naha Airport.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Nakijin, near Nago, northern Okinawa"),
    ("Adult 1 Day Ticket", "&yen;8,800 (overseas visitors)"),
    ("Hours", "Often 10:00 to 19:00, varies by day"),
    ("From Naha Airport", "1.5 to 2 hours by car"),
],
"body": """
<h2 id="what-it-is">What Junglia is</h2>
<p>Junglia is a nature-themed park in the forested north of Okinawa's main island, between Nakijin village and Nago. It covers about 60 hectares and opened on 25 July 2025 as Okinawa's first large-scale theme park. Highlights include the Dinosaur Safari, where you ride through jungle past animatronic dinosaurs, the Horizon Balloon, and Spa Junglia, with infinity baths and natural hot springs.</p>

<h2 id="tickets">Tickets for overseas visitors</h2>
<div class="table-wrap"><table>
  <caption>Junglia ticket prices for overseas visitors (tax included)</caption>
  <thead><tr><th scope="col">Ticket</th><th scope="col">Adult (12+)</th><th scope="col">Child (4 to 11)</th></tr></thead>
  <tbody>
    <tr><th scope="row">1 Day Ticket</th><td>&yen;8,800</td><td>&yen;5,940</td></tr>
    <tr><th scope="row">1 Day Ticket with Spa</th><td>&yen;11,550</td><td>&yen;7,480</td></tr>
    <tr><th scope="row">Spa only</th><td>&yen;3,080</td><td>&yen;1,870</td></tr>
    <tr><th scope="row">Premium Pass (add-on)</th><td colspan="2">From &yen;1,870 for one attraction, or &yen;3,630 for a set</td></tr>
  </tbody>
</table></div>
<p>Children under 3 get in free. Overseas visitors pay more than Japan residents, who get a lower price for the same ticket. You can change your visit date for free after buying, and tickets are limited each day, so they can sell out in busy periods.</p>

<h3 id="premium-pass">Do you need a Premium Pass?</h3>
<p>For many visitors, yes. Some of the top attractions can only be ridden with a Premium Pass or by winning the park's lottery, and you can't simply queue for them. The pass also cuts waits on other rides and gives you a set time. Gravity Drop requires a Premium Pass. If there's one attraction you'd be sad to miss, buy its pass when you buy your ticket.</p>
<div class="book">
  <h3>Buy tickets and Premium Passes</h3>
  <p>Junglia's own website sends overseas visitors to Klook for Premium Passes, and Klook sells park tickets too.</p>
  <p><!-- TP sub-ID oig-junglia --><a href="https://klook.tpx.lu/xDiNkqQW" {AFF}>Junglia tickets and Premium Passes on Klook</a></p>
</div>

<h2 id="hours">Opening hours</h2>
<p>Hours change by day, but are often 10:00 to 19:00. There are no regular closing days. Check the park's calendar before you go, especially in winter and on public holidays.</p>

<h2 id="getting-there">Getting there</h2>
<div class="table-wrap"><table>
  <caption>Getting to Junglia from Naha Airport</caption>
  <thead><tr><th scope="col">How</th><th scope="col">Time</th><th scope="col">Notes</th></tr></thead>
  <tbody>
    <tr><th scope="row">Rental car</th><td>1.5 to 2 hours</td><td>Via the Okinawa Expressway. Some car parks need booking ahead</td></tr>
    <tr><th scope="row">Junglia Express bus</th><td>About 2 hours 20 minutes</td><td>From Naha Airport, Kokusai-d&#333;ri and Kench&#333;-mae. Usually reservation-only, &yen;2,500 one way</td></tr>
    <tr><th scope="row">Yanbaru Express bus + Junglia Express</th><td>About 2.5 hours</td><td>Change at Nago City Hall</td></tr>
  </tbody>
</table></div>
<p>Driving gives you the most freedom: the <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a> and Kouri Island are both nearby, so many visitors spend a night in Motobu or Nago and see all three. See <a href="/plan/car-rental/">Renting a car in Okinawa</a>.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Book tickets, Premium Passes, parking and the bus well ahead for weekends, school holidays and summer.</li>
  <li>Download the park's app before you go. It holds your tickets and passes, shows wait times and lets you get numbered tickets for some attractions.</li>
  <li>Bring rain gear in the wet season. Much of the park is outdoors.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is Junglia for foreigners?", "Overseas visitors pay &yen;8,800 for an adult 1 Day Ticket and &yen;5,940 for children aged 4 to 11. Children under 3 are free."),
    ("Is the Junglia Premium Pass worth it?", "If there's a particular attraction you want to ride, usually yes. Some top attractions can only be ridden with a Premium Pass or by winning the park's lottery."),
    ("How do I get to Junglia from Naha?", "Drive for 1.5 to 2 hours, or take the reservation-only Junglia Express bus from Naha Airport, which takes about 2 hours 20 minutes and costs &yen;2,500 one way."),
    ("When did Junglia open?", "Junglia opened on 25 July 2025."),
],
"sources": [
    ("Junglia Okinawa: tickets (official)", "https://www.junglia.jp/en/ticket"),
    ("GOOD LUCK TRIP: complete guide to Junglia Okinawa", "https://www.gltjp.com/en/article/item/21081/"),
    ("FUN! JAPAN: a foreign editor's visit to Junglia", "https://www.fun-japan.jp/en/articles/14466"),
    ("Japan Times: Junglia opening announcement", "https://www.japantimes.co.jp/business/2025/01/29/companies/junglia-theme-park-okinawa"),
    ("Dawn / Japan News: Junglia opens", "https://www.dawn.com/news/1927063"),
    ("SoraNews24: Junglia's two-tier pricing", "https://soranews24.com/2025/07/31/brand-new-theme-park-in-japan-charges-foreign-tourists-25-percent-more-than-locals-for-tickets/"),
],
"related": ["/north/churaumi-aquarium/", "/plan/car-rental/"],
},

# --------------------------------------------------------------------- CAR RENTAL
{
"path": "/plan/car-rental/",
"title": "Renting a Car in Okinawa: Driving Permits, Prices and Tips | Okinawa Island Guide",
"h1": "Renting a car in Okinawa: permits, booking and driving tips",
"kicker": "Plan your trip",
"description": "What you need to rent a car in Okinawa: the 1949 Geneva International Driving Permit rule, Naha Airport pick-up, ETC cards, expressway tips and how to compare prices.",
"lead": "A rental car is the easiest way to see Okinawa's main island beyond Naha. To drive in Japan you need your home licence plus an International Driving Permit issued under the 1949 Geneva Convention, or, for six countries and regions, an official Japanese translation instead. Pick-up is usually a short shuttle ride from Naha Airport, and an ETC card makes the expressway easy.",
"checked": "2026-11-28",
"facts": [
    ("You need", "Licence + 1949 Geneva IDP"),
    ("Drive on the", "Left"),
    ("Expressway limit", "80 km/h"),
    ("Pick-up", "Shuttle from Naha Airport"),
],
"body": """
<h2 id="permit">The permit rule that catches people out</h2>
<p>Japan only accepts International Driving Permits issued under the 1949 Geneva Convention on Road Traffic. A permit issued under the 1968 Vienna Convention is not valid in Japan, even if your country signed the Geneva Convention too. Check the front of your permit before you fly: it should say "Convention on Road Traffic of 19 September 1949".</p>
<ul>
  <li><strong>Canada, the US, the UK, Australia and most other countries:</strong> bring your licence, a 1949 Geneva IDP from your country's issuing body, and your passport.</li>
  <li><strong>Switzerland, Germany, France, Belgium, Monaco and Taiwan:</strong> these don't issue 1949 Geneva permits. Instead, bring your licence with an official Japanese translation from the Japan Automobile Federation (JAF) or your embassy.</li>
</ul>
<p>Without the right document, the rental company can't give you the car. Your permit or translation lets you drive for up to one year from arrival.</p>

<h2 id="booking">Booking a car</h2>
<p>Booking ahead gets better prices and better availability, especially in summer and Golden Week. Comparison sites show the big Japanese firms (Toyota, Nissan, Orix, Times) alongside international brands. Pick a car with an ETC card reader (see below), and add a child seat if you need one: Japan requires them for children under 6.</p>
<div class="book">
  <h3>Compare rental cars at Naha Airport</h3>
  <p>Compare prices across rental companies for your dates, then check the pick-up instructions in your booking.</p>
  <p><!-- AFFILIATE: Discover Cars Okinawa tracking pending; Klook = oig-car-klook --><a href="https://www.discovercars.com/japan/okinawa?a_aid=panamaexpatlife" {AFF}>Compare cars on Discover Cars</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Okinawa car rentals on Klook</a></p>
</div>

<h2 id="pick-up">Picking up at Naha Airport</h2>
<p>Most rental offices are a few minutes from the terminal. After you collect your bags, follow signs to the rental car shuttle stop across the road from the domestic arrivals hall, where each company's bus collects its customers. Waits are often 15 to 20 minutes and can stretch to 40 at busy times, so add your flight number to the booking and allow time on your first day.</p>

<h2 id="driving">Driving in Okinawa</h2>
<ul>
  <li><strong>Drive on the left.</strong> Take it slowly for the first hour, especially at junctions and car parks.</li>
  <li><strong>Use the expressway.</strong> The Okinawa Expressway runs from Naha to Nago, with the Naha Airport Expressway linking the airport. It's a toll road with an 80 km/h limit, and it avoids the slow traffic on Route 58.</li>
  <li><strong>Get an ETC card.</strong> Many rental cars can come with an electronic toll card, so you drive through the ETC lanes and settle tolls when you return the car. Cash lanes work too.</li>
  <li><strong>Avoid driving in central Naha.</strong> Kokusai-d&#333;ri and the surrounding streets are narrow and congested. Within Naha the <a href="/plan/getting-around/">Yui Rail monorail</a> is easier.</li>
  <li><strong>Never drink and drive.</strong> Japan's limit is effectively zero, and passengers can be penalised too.</li>
</ul>

<h2 id="islands">Cars on the outer islands</h2>
<p>Ishigaki and Miyako both have rental companies at or near the airport, and a car is the best way to see either island. On the smaller islands, such as Taketomi or the Kerama Islands, people use bicycles, scooters or buses instead.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do I need an International Driving Permit for Okinawa?", "Yes, unless your licence is from Switzerland, Germany, France, Belgium, Monaco or Taiwan. Japan only accepts permits issued under the 1949 Geneva Convention; others need an official Japanese translation of their licence."),
    ("Which side of the road does Okinawa drive on?", "The left, like the rest of Japan."),
    ("Is it easy to drive in Okinawa?", "Outside central Naha, yes. Roads are well signposted in English, and the expressway runs most of the length of the main island."),
    ("Do I need a car in Okinawa?", "Not in Naha, where the monorail and taxis work well. For beaches, the aquarium and the north, a car is by far the easiest option."),
],
"sources": [
    ("Japan Automobile Federation: driving in Japan (official)", "https://english.jaf.or.jp/use-jaf-more/drive-in-japan"),
    ("Tokyo Metropolitan Police: valid International Driving Permits", "https://www.keishicho.metro.tokyo.lg.jp/multilingual/english/traffic_safety/drivers_licenses/index.files/kokusaimenkyo_english.pdf"),
    ("japan-guide.com: driving in Japan", "https://www.japan-guide.com/e/e2022.html"),
    ("Visit Okinawa Japan: rental vehicles and driving tips (official)", "https://visitokinawajapan.com/?p=1554"),
    ("Avis Naha Airport: shuttle details", "https://www.avis.com/en/locations/as/jp/okinawa/oka"),
],
"related": ["/north/churaumi-aquarium/", "/north/junglia/"],
},
# ---------------------------------------------------------------- BEST TIME TO VISIT
{
"path": "/plan/best-time-to-visit/",
"title": "Best Time to Visit Okinawa: Weather, Rainy Season and Typhoons by Month | Okinawa Island Guide",
"h1": "Best time to visit Okinawa: weather, rainy season and typhoons",
"kicker": "Plan your trip",
"description": "When to visit Okinawa: beach season from March, the mid-May to late June rainy season, typhoon risk from June to September, sea temperatures and winter whale watching.",
"lead": "For beaches, the best times to visit Okinawa are April to early May and late June to early July, after the rainy season ends. The rainy season usually runs from mid-May to late June, and typhoons can hit from June to September, peaking in August. Winter (December to February) is cooler and quieter, with whale watching and Japan's earliest cherry blossoms.",
"checked": "2026-11-28",
"facts": [
    ("Beach season", "From March to late October"),
    ("Rainy season", "Mid-May to late June"),
    ("Typhoon risk", "June to September, peak in August"),
    ("Sea temperature", "About 21&deg;C (Feb) to 30&deg;C (Aug)"),
],
"body": """
<h2 id="at-a-glance">Okinawa by season</h2>
<div class="table-wrap"><table>
  <caption>Okinawa's seasons at a glance</caption>
  <thead><tr><th scope="col">Season</th><th scope="col">Weather</th><th scope="col">Good for</th><th scope="col">Watch out for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Spring (Mar to mid-May)</th><td>Warm days, cooler evenings</td><td>Beaches open, hiking, comfortable sightseeing</td><td>Golden Week crowds and prices (late April to early May)</td></tr>
    <tr><th scope="row">Rainy season (mid-May to late June)</th><td>Humid, frequent showers</td><td>Lower prices, quieter beaches</td><td>Rain on many days, but rarely all day</td></tr>
    <tr><th scope="row">Summer (late June to Sep)</th><td>Hot, sunny, humid</td><td>Swimming, diving, festivals and fireworks</td><td>Typhoons, school holiday crowds, strong sun</td></tr>
    <tr><th scope="row">Autumn (Oct to Nov)</th><td>Warm, drier</td><td>Swimming into October, fewer crowds, festivals</td><td>Beaches close for swimming in late October</td></tr>
    <tr><th scope="row">Winter (Dec to Feb)</th><td>Mild, windy, often cloudy</td><td>Whale watching, cherry blossoms, low prices</td><td>Too cool for most swimmers</td></tr>
  </tbody>
</table></div>

<h2 id="beaches">Beach and swimming season</h2>
<p>Many of Okinawa's popular resort beaches open for swimming in March, with lifeguards, nets and beach shops, and stay open until mid to late October. The sea warms from about 21&deg;C in February to nearly 30&deg;C in August. For the warmest water with less rain, aim for late June to early July or September to early October, and see <a href="/things-to-do/beaches/">the best beaches in Okinawa</a>.</p>
<p>Box jellyfish are a risk in summer, roughly July to October. Swim at beaches with jellyfish nets, and follow the lifeguards' flags and signs.</p>

<h2 id="rainy-season">The rainy season</h2>
<p>Okinawa's rainy season starts earlier than the rest of Japan. It typically runs from mid-May to late June, according to the prefecture's tourism body, and the Japan Meteorological Agency gives early May to late June as the usual span. Expect short, heavy showers rather than days of steady rain, with sunny breaks in between. May and June are among the wettest months, with roughly 250 to 270 mm of rain each.</p>

<h2 id="typhoons">Typhoon season</h2>
<p>Typhoons can reach Okinawa from June to September, and the number approaching the islands peaks in August. A typhoon usually means one to three days of cancelled flights and ferries and closed attractions, with everyone staying indoors. If you travel in summer:</p>
<ul>
  <li>Buy <a href="/plan/travel-insurance/">travel insurance</a> that covers weather delays.</li>
  <li>Leave a spare day at the end of your trip before an international flight.</li>
  <li>Book refundable hotels and tours where you can, and check the Japan Meteorological Agency's forecasts.</li>
</ul>

<h2 id="winter">Winter: whales and cherry blossoms</h2>
<p>Winter is mild compared with mainland Japan. January, the coolest month in Naha, averages highs around 19&deg;C and lows around 16&deg;C, but the northerly wind can make it feel colder, so pack a light jacket. Humpback whales winter around the Kerama Islands, and whale-watching boats run from Naha and the islands. Okinawa also has Japan's earliest cherry blossoms, usually in late January and February; Nakijin Castle ruins is a favourite spot.</p>
<div class="book">
  <h3>Winter whale watching</h3>
  <p>Whale-watching tours leave from Naha and the Kerama Islands in the winter season. Compare tours and check their sighting guarantees.</p>
  <p><!-- GYG cmp=okinawaislandguide; Klook = oig-whales-klook --><a href="https://klook.tpx.lu/LXPNdYeP" {AFF}>Whale watching on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20whale%20watching&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="crowds">Crowds and prices</h2>
<p>Prices and crowds peak during Japan's holidays: Golden Week (late April to early May), the summer school holidays (late July and August) and New Year. January and February, and the weeks after the summer holidays, are usually the cheapest times to book hotels and flights.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the best month to visit Okinawa?", "For beaches with less rain, late June to early July (after the rainy season) or September to early October. For comfortable sightseeing, April and November."),
    ("When is the rainy season in Okinawa?", "Typically from mid-May to late June, earlier than the rest of Japan. Showers are usually short and heavy rather than all-day rain."),
    ("When is typhoon season in Okinawa?", "Typhoons can affect Okinawa from June to September, with the most in August."),
    ("Can you swim in Okinawa in winter?", "Some people do, but the sea is around 21&deg;C in February and most beaches don't have lifeguards then. Beach season runs from March to late October."),
],
"sources": [
    ("Visit Okinawa Japan: when to visit (official)", "https://visitokinawajapan.com/plan-your-trip/when-to-visit-climate-seasons"),
    ("Japan Meteorological Agency: climate of Okinawa", "https://www.data.jma.go.jp/gmd/cpd/longfcst/en/tourist/file/Okinawa.html"),
    ("WeatherSpark: Naha Airport climate", "https://weatherspark.com/y/149317/Average-Weather-at-Naha-Airport-Japan-Year-Round"),
    ("weather2travel: Naha monthly rainfall", "https://www.weather2travel.com/climate-guides/japan/naha.php"),
    ("Activity Japan: Okinawa beach season", "https://en.activityjapan.com/feature/okinawa_seabathing_season"),
],
"related": ["/things-to-do/beaches/", "/plan/car-rental/"],
},

# -------------------------------------------------------------------------- ESIM
{
"path": "/plan/esim/",
"title": "Best eSIM for Okinawa and Japan: Staying Connected | Okinawa Island Guide",
"h1": "eSIMs for Okinawa: staying connected on the islands",
"kicker": "Plan your trip",
"description": "How to get mobile data in Okinawa: travel eSIMs vs pocket Wi-Fi vs roaming, which phones work, how to set up an eSIM before you fly, and coverage on the outer islands.",
"lead": "The easiest way to get mobile data in Okinawa is a travel eSIM for Japan, bought and installed before you leave home. It works on most phones made since 2019, costs far less than most roaming plans, and connects as soon as you land at Naha. Japan's networks cover the main island and the populated parts of the outer islands well.",
"checked": "2026-11-28",
"facts": [
    ("Easiest option", "Travel eSIM for Japan"),
    ("Set up", "At home, before you fly"),
    ("Works on", "Most phones since 2019 (unlocked)"),
    ("Coverage", "Good on main and outer islands' towns"),
],
"body": """
<h2 id="options">Your three options</h2>
<div class="table-wrap"><table>
  <caption>Ways to get mobile data in Okinawa</caption>
  <thead><tr><th scope="col">Option</th><th scope="col">Best for</th><th scope="col">Downsides</th></tr></thead>
  <tbody>
    <tr><th scope="row">Travel eSIM</th><td>Most travellers with a recent, unlocked phone</td><td>Usually data only, with no Japanese phone number</td></tr>
    <tr><th scope="row">Pocket Wi-Fi router</th><td>Groups sharing one connection, older phones</td><td>One more device to charge, carry and return</td></tr>
    <tr><th scope="row">Your home roaming plan</th><td>Short trips if your plan includes Japan</td><td>Often expensive per day</td></tr>
  </tbody>
</table></div>

<h2 id="esim">Why an eSIM is the easy choice</h2>
<p>An eSIM is a digital SIM you download to your phone. You buy a Japan plan online, scan a QR code or tap to install, and switch it on when you land. Your normal SIM can stay active for calls and texts if you want, or you can turn it off to avoid roaming charges.</p>
<ul>
  <li><strong>Check your phone first.</strong> It must support eSIM and be unlocked by your carrier. Most iPhones from the XS onwards and recent Google Pixel and Samsung Galaxy phones do.</li>
  <li><strong>Install before you fly,</strong> while you have home Wi-Fi, but don't switch on the data plan until you land if its validity starts on first use.</li>
  <li><strong>Pick enough data.</strong> Maps, translation apps and photos add up. For a week of normal use, most people are comfortable with 5 to 10 GB.</li>
</ul>
<div class="book">
  <h3>Japan eSIMs we suggest comparing</h3>
  <p>All three sell Japan plans that work across Okinawa, with set-up in a few minutes.</p>
  <p><!-- TP sub-IDs oig-esim-* --><a href="https://airalo.tpx.lu/8ZLIxBZ3" {AFF}>Airalo</a> &middot; <a href="https://saily.tpx.lu/M7WYrAUT" {AFF}>Saily</a> &middot; <a href="https://yesim.tpx.lu/PntVpmaa" {AFF}>Yesim</a></p>
</div>

<h2 id="coverage">Coverage on the islands</h2>
<p>Coverage is strong across Naha, the expressway corridor and the resort coast. In the far north (Yanbaru), on hiking trails and on boats between islands you may lose signal for a while. Download offline maps of Okinawa before you set off, so navigation keeps working without data.</p>

<h2 id="wifi">Free Wi-Fi</h2>
<p>Naha Airport, most hotels and many cafes and convenience stores have free Wi-Fi. It's handy as a backup, but not something to rely on for navigation while driving.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do I need an eSIM for Okinawa?", "You don't have to have one, but it's the cheapest and easiest way for most travellers to have data for maps, translation and bookings."),
    ("Does my phone support eSIM?", "Most iPhones from the XS onwards and recent Google Pixel and Samsung Galaxy phones do, as long as the phone is unlocked."),
    ("Is there mobile coverage on Okinawa's outer islands?", "Yes, in towns and most populated areas of islands such as Ishigaki and Miyako. Expect gaps on remote trails and at sea."),
],
"sources": [
    ("Airalo: Japan eSIM", "https://www.airalo.com/japan-esim"),
    ("Saily: Japan eSIM", "https://saily.com/esim-japan/"),
    ("Apple: about eSIM on iPhone", "https://support.apple.com/en-us/118669"),
],
"related": ["/plan/car-rental/", "/plan/best-time-to-visit/"],
},

# ------------------------------------------------------------------- BEACHES
{
"path": "/things-to-do/beaches/",
"title": "Best Beaches in Okinawa 2026: Swimming Season, Nets and Where to Go | Okinawa Island Guide",
"h1": "Okinawa's best beaches, and how to swim safely",
"kicker": "Things to do",
"description": "The best beaches on Okinawa's main island and nearby islands, when the swimming season runs, which beaches have jellyfish nets and lifeguards, and what entry and parking cost.",
"lead": "Okinawa's managed beaches open for swimming from spring to October, with lifeguards and jellyfish nets during the season. On the main island, Emerald Beach (Motobu), Sunset Beach (Chatan) and Zampa Beach (Yomitan) are free and easy to reach. For the clearest water, take a boat from Naha to the Kerama Islands, where Furuzamami Beach is about an hour away.",
"checked": "2026-11-28",
"facts": [
    ("Swimming season", "Spring to October (varies by beach)"),
    ("Warmest sea", "About 30&deg;C in summer"),
    ("Box jellyfish", "Most common June to October"),
    ("Safest choice", "A managed beach, inside the nets"),
],
"body": """
<h2 id="main-island">Main island beaches</h2>
<p>These are managed beaches with set swimming areas and facilities in season. Hours shorten outside July and August.</p>
<div class="table-wrap"><table>
  <caption>Popular main island beaches</caption>
  <thead><tr><th scope="col">Beach</th><th scope="col">Area</th><th scope="col">Season</th><th scope="col">Entry and parking</th><th scope="col">Good to know</th></tr></thead>
  <tbody>
    <tr><th scope="row">Emerald Beach</th><td>Motobu, inside Ocean Expo Park</td><td>April to October</td><td>Free</td><td>Next to Churaumi Aquarium; three sections for swimming, resting and views</td></tr>
    <tr><th scope="row">Sunset Beach</th><td>Chatan, by American Village</td><td>Mid-April to November</td><td>Free</td><td>Small, sheltered man-made bay; sunsets and barbecue facilities</td></tr>
    <tr><th scope="row">Zampa Beach</th><td>Yomitan, central west coast</td><td>April to October</td><td>Free (&yen;200 for showers)</td><td>About 200 m, set swimming area</td></tr>
    <tr><th scope="row">Mibaru Beach</th><td>Southeast coast</td><td>Late April to September</td><td>Free entry; parking &yen;500; facilities &yen;500 Jul&ndash;Sep</td><td>Over 1 km long, quieter, simpler facilities</td></tr>
    <tr><th scope="row">Manza Beach</th><td>Onna, at the ANA InterContinental resort</td><td>Resort season</td><td>Free; &yen;500 for facilities in main season</td><td>Soft sand, about 300 m; bus 120 from Naha</td></tr>
    <tr><th scope="row">Okuma Beach</th><td>Kunigami, far north</td><td>All year (hours vary)</td><td>&yen;1,500</td><td>Over 1 km long, resort facilities and water sports</td></tr>
  </tbody>
</table></div>
<p>Moon Beach in Onna is lovely but small and busy, and charges &yen;3,000 entry plus parking. Hotel beaches like this are often better value if you're staying there.</p>

<h2 id="islands">Beaches on the outer islands</h2>
<ul>
  <li><strong>Furuzamami Beach, Zamami (Kerama Islands).</strong> White sand, clear shallows and coral close to shore. The express boat from Tomari Port in Naha takes 50 minutes to 1 hour 10 minutes; the regular ferry about 2 hours. It makes a full day trip or an easy overnight stay.</li>
  <li><strong>Yonaha Maehama, Miyako Island.</strong> About 7 km of white sand and shallow water, often named Japan's best beach. Miyako is a short flight from Naha.</li>
</ul>
<p>Express boats to the Kerama Islands sell out on summer weekends, so book ahead. Weather can cancel sailings at short notice.</p>

<h2 id="snorkelling">Snorkelling</h2>
<p>Cape Maeda in Onna is the main island's best-known snorkelling and diving spot, with a sea cave (the &ldquo;Blue Cave&rdquo;) and plenty of fish. It's free to enter, with paid parking (&yen;100 an hour), and it gets busy. The sea there is open and can be rough, so most first-timers join a guided tour, which supplies gear and checks conditions. For quieter, rockier water try Odo Kaigan in the far south.</p>
<div class="book">
  <h3>Snorkelling and island tours</h3>
  <p>Guided snorkel tours handle gear, transport and safety checks, and go only when the sea allows.</p>
  <p><!-- TP sub-IDs oig-beaches-* --><a href="https://klook.tpx.lu/xg6zwA8D" {AFF}>Blue Cave snorkelling on Klook</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama Islands trips on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20snorkeling&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="safety">Staying safe in the water</h2>
<ul>
  <li><strong>Swim inside the nets.</strong> Many managed beaches put up nets in season to keep out box jellyfish (<em>habu kurage</em>). The prefecture issues an advisory each summer, running to 30 September in 2026. Small jellyfish can still get through, so cover up with a rash guard.</li>
  <li><strong>Carry vinegar.</strong> If you're stung, pour vinegar over the sting, remove any tentacles without touching them with bare hands, and get medical help. A box jellyfish sting can become life-threatening.</li>
  <li><strong>Watch for currents</strong> at reef edges and channels, which can pull swimmers out to sea. Most natural beaches have no lifeguard.</li>
  <li><strong>Don't touch</strong> unfamiliar sea creatures, including cone shells and sea snakes, and don't stand on coral.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("When can you swim in Okinawa?", "Managed beaches open from spring (usually April) to October. The sea stays above 20&deg;C all year, but lifeguards and nets are only in place during the season."),
    ("Are Okinawa beaches free?", "Most public beaches are free, with small charges for parking, showers or lockers. Some resort-run beaches, such as Moon Beach and Okuma Beach, charge entry."),
    ("Which Okinawa beach is best for families?", "Emerald Beach at Ocean Expo Park and Sunset Beach in Chatan are calm, free and well equipped, with set swimming areas in season."),
    ("What is the best beach near Naha?", "For a quick swim, Naminoue Beach is in the city itself. For clearer water, take the express boat to the Kerama Islands for the day."),
],
"sources": [
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
    ("Visit Okinawa Japan: habu jellyfish advisory 2026 (official)", "https://visitokinawajapan.com/news-media/habu-jellyfish-outbreak-advisory/"),
    ("Okinawa Prefecture: jellyfish safety (PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/005/048/english.pdf"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Rakuten Travel: best beaches in Okinawa", "https://travel.rakuten.com/contents/usa/en-us/guide/best-beaches-okinawa/"),
],
"related": ["/plan/best-time-to-visit/", "/north/churaumi-aquarium/", "/plan/car-rental/"],
},

# --------------------------------------------------------------- GETTING THERE
{
"path": "/plan/getting-there/",
"title": "How to Get to Okinawa: Flights to Naha and Getting into the City | Okinawa Island Guide",
"h1": "Getting to Okinawa",
"kicker": "Plan your trip",
"description": "How to fly to Okinawa: direct international routes to Naha, connections via Tokyo and Osaka, flight times, and getting from Naha Airport into the city by monorail, taxi or rental car.",
"lead": "Almost everyone reaches Okinawa by flying into Naha Airport (OKA). There are direct flights from Taiwan, South Korea, Hong Kong, mainland China and Thailand, and frequent flights from most big Japanese cities, about 2.5 hours from Tokyo. From other regions you connect through one of these hubs. Naha Airport is only about 4.5 km from the city centre, so you can be on the monorail minutes after you land.",
"checked": "2026-11-28",
"facts": [
    ("Main airport", "Naha (OKA)"),
    ("From Tokyo", "About 2 h 30 min"),
    ("From Osaka", "About 2 h 10 min"),
    ("Airport to city", "Yui Rail, about 12 minutes"),
],
"body": """
<h2 id="international">Direct international flights</h2>
<p>Naha has around a dozen international routes. When we checked, direct flights ran from:</p>
<ul>
  <li><strong>Taiwan:</strong> Taipei, the busiest international route, plus Kaohsiung</li>
  <li><strong>South Korea:</strong> Seoul (Incheon) and Busan</li>
  <li><strong>Hong Kong</strong></li>
  <li><strong>Mainland China:</strong> Shanghai and others</li>
  <li><strong>Thailand:</strong> Bangkok</li>
</ul>
<p>Routes change with the seasons, so check before you book. From North America, Europe or Australia, the usual way is to fly to Tokyo, Osaka, Seoul, Taipei or Hong Kong and take a short connecting flight. Connecting in Japan is often simplest if you're also visiting the mainland.</p>

<h2 id="domestic">Flights from mainland Japan</h2>
<p>Naha has around two dozen domestic routes. Full-service airlines and low-cost carriers such as Peach and Jetstar Japan fly from Tokyo (Haneda and Narita), Osaka (Kansai and Itami), Nagoya, Fukuoka and many smaller cities. Book early for Golden Week, the summer holidays and New Year, when fares climb.</p>
<p>Miyako and Ishigaki also have some direct flights from the mainland, so if you're only visiting those islands you may not need to go through Naha.</p>
<div class="book">
  <h3>Compare flights to Okinawa</h3>
  <p><!-- TP sub-ID oig-gettingthere-aviasales --><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Search flights to Naha on Aviasales</a></p>
</div>

<h2 id="ferry">By sea</h2>
<p>A long-distance ferry runs between Kagoshima and Naha, calling at the Amami islands and Motobu on the way. It takes about 25 hours, so it's for travellers who want the journey itself rather than the fastest route.</p>

<h2 id="airport">From Naha Airport into the city</h2>
<div class="table-wrap"><table>
  <caption>Naha Airport to central Naha</caption>
  <thead><tr><th scope="col">Option</th><th scope="col">Time</th><th scope="col">Cost (adult)</th><th scope="col">Best for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Yui Rail monorail to Kencho-mae</th><td>About 12 minutes</td><td>About &yen;290</td><td>Kokusai-dori and most central hotels</td></tr>
    <tr><th scope="row">Taxi</th><td>About 15 minutes</td><td>From about &yen;1,400</td><td>Heavy bags, late arrivals, groups</td></tr>
    <tr><th scope="row">Rental car</th><td>Shuttle to the rental office first</td><td>Varies</td><td>Heading straight to the north or the resort coast</td></tr>
  </tbody>
</table></div>
<p>The Yui Rail starts at Naha Airport Station, connected to the terminal, and runs to Shuri and on to Urasoe. Trains come every 10 minutes or so. A 1-day pass costs &yen;1,000 and a 2-day pass &yen;1,800, valid for 24 or 48 hours from purchase. It can also get you discounts at some sights, including Shuri Castle.</p>
<p>If you're renting a car, rental companies collect you from the airport by shuttle bus. See our <a href="/plan/car-rental/">car rental guide</a> for the wait times and the licence you'll need.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you fly direct to Okinawa from the US, Canada or Europe?", "Not usually. Most travellers connect through Tokyo, Osaka, Seoul, Taipei or Hong Kong, then take a short flight to Naha."),
    ("How long is the flight from Tokyo to Okinawa?", "About 2 hours 30 minutes to Naha."),
    ("How do I get from Naha Airport to Kokusai-dori?", "Take the Yui Rail monorail to Kencho-mae Station (about 12 minutes), then walk about 5 minutes."),
    ("Is there a train on Okinawa?", "Only the Yui Rail monorail, which runs through Naha to Urasoe. Elsewhere you'll need buses, tours or a car."),
],
"sources": [
    ("Yui Rail: tickets and passes (official)", "https://yui-rail.co.jp/en/guide/"),
    ("Aerocorner: Naha Airport routes", "https://aerocorner.com/airports/oka/"),
    ("FlightConnections: flights from Okinawa", "https://www.flightconnections.com/flights-from-okinawa-oka"),
    ("Activity Japan: Naha Airport to Naha city", "https://en.activityjapan.com/feature/naha_airport_access"),
    ("Visit Okinawa Japan: ferries (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/plan/car-rental/", "/plan/esim/", "/where-to-stay/"],
},

# --------------------------------------------------------------- WHERE TO STAY
{
"path": "/where-to-stay/",
"title": "Where to Stay in Okinawa: Best Areas for Every Trip | Okinawa Island Guide",
"h1": "Where to stay in Okinawa",
"kicker": "Where to stay",
"description": "The best areas to stay on Okinawa's main island compared: Naha, Chatan, Onna, Nago and Motobu. Which suits you with or without a car, and how to split a longer trip.",
"lead": "Stay in Naha if you won't have a car: it has the airport, the monorail, the most restaurants and the most tour pick-ups. Chatan is a livelier seaside base 30 minutes north. If you're driving and want beaches, stay on the Onna resort coast, and for Churaumi Aquarium and the north, stay in Motobu or Nago. On a week-long trip, most people split their nights between Naha and one northern base.",
"checked": "2026-11-28",
"facts": [
    ("No car", "Naha or Chatan"),
    ("Beach resort", "Onna"),
    ("Aquarium and north", "Motobu or Nago"),
    ("One week", "Split Naha + a northern base"),
],
"body": """
<h2 id="compare">The areas at a glance</h2>
<div class="table-wrap"><table>
  <caption>Main island areas to stay</caption>
  <thead><tr><th scope="col">Area</th><th scope="col">Drive from Naha</th><th scope="col">Best for</th><th scope="col">Car needed?</th></tr></thead>
  <tbody>
    <tr><th scope="row">Naha</th><td>&ndash;</td><td>First and last nights, food, shopping, Shuri Castle, boats to the Kerama Islands</td><td>No</td></tr>
    <tr><th scope="row">Chatan</th><td>About 30 min</td><td>Sunsets, American Village, beach walks, evenings without driving</td><td>Helpful, not essential</td></tr>
    <tr><th scope="row">Onna</th><td>About 1 h by expressway</td><td>Resort hotels, beaches, snorkelling at Cape Maeda</td><td>Yes, or resort buses and taxis</td></tr>
    <tr><th scope="row">Nago</th><td>Between Onna and Motobu</td><td>Junglia, Kouri Island, Yanbaru forest</td><td>Yes</td></tr>
    <tr><th scope="row">Motobu</th><td>About 1 h 45 min</td><td>Churaumi Aquarium, Emerald Beach, Nakijin Castle, families</td><td>Yes</td></tr>
  </tbody>
</table></div>

<h2 id="naha">Naha: the easy base</h2>
<p>Naha is Okinawa's only real city. The Yui Rail links the airport, Kokusai-dori and Shuri, buses and tours leave from here, and Tomari Port has the boats to the Kerama Islands. Hotels near Kencho-mae, Asahibashi or Makishi stations are the most convenient. The trade-off is that the north is a long day trip.</p>

<h2 id="chatan">Chatan: the seaside middle ground</h2>
<p>Chatan has American Village, Sunset Beach, cafes and a sea wall that's busy at sunset. You can walk to dinner, and it's closer to central and northern sights than Naha. Without a car you'll rely on buses for anything beyond the area.</p>

<h2 id="onna">Onna: the resort coast</h2>
<p>Most of Okinawa's large beach resorts line the Onna coast, many with their own beaches, pools and water sports. It's the best choice for a relaxing beach stay, and handy for Cape Manzamo and Cape Maeda. Restaurants are spread out, so plan on a car, resort shuttles or taxis.</p>

<h2 id="north">Nago and Motobu: the north</h2>
<p>Staying up north saves you about four hours of driving on the day you visit Churaumi Aquarium. Motobu is closest to the aquarium and Emerald Beach; Nago is more central for Junglia, Kouri Island and the Yanbaru forest. Both are quiet in the evening.</p>

<h2 id="split">Splitting your stay</h2>
<ul>
  <li><strong>3 to 4 nights:</strong> one base. Naha without a car, or Onna with one.</li>
  <li><strong>5 to 7 nights:</strong> two bases, such as 3 nights in Naha and the rest in Onna or Motobu.</li>
  <li><strong>Adding islands:</strong> spend a night or two on Zamami or Tokashiki, or fly to Ishigaki or Miyako.</li>
</ul>
<p>Hotel prices rise sharply in Golden Week, July and August, and New Year, so book those dates early.</p>
<!-- AFFILIATE: hotel links (Rakuten Travel pending; Booking.com/Agoda locked on Travelpayouts until traffic) -->
""".replace("{AFF}", AFF),
"faq": [
    ("Where should I stay in Okinawa without a car?", "Naha. It has the airport monorail, buses, tour pick-ups and the ferry port. Chatan also works if you mostly stay local."),
    ("Is it better to stay in Naha or Onna?", "Naha for convenience and food, Onna for a beach resort holiday. With a week, do both."),
    ("Where should I stay to visit Churaumi Aquarium?", "Motobu, which is closest, or Nago. From Naha it's about 2 hours each way by car."),
],
"sources": [
    ("Explorer Tom: where to stay in Okinawa (Oct 2026)", "https://explorertom.com/en/where-to-stay-okinawa/"),
    ("Avygeo: where to stay in Okinawa, driving times", "https://www.avygeo.com/en/guide/asia/japan/r-792-okinawa/where-to-stay"),
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
],
"related": ["/plan/car-rental/", "/plan/getting-there/", "/things-to-do/beaches/"],
},

# -------------------------------------------------------------- GETTING AROUND
{
"path": "/plan/getting-around/",
"title": "Getting Around Okinawa: Car, Bus, Monorail and Tours | Okinawa Island Guide",
"h1": "Getting around Okinawa",
"kicker": "Plan your trip",
"description": "How to get around Okinawa's main island without stress: when you need a rental car, how the Yui Rail and buses work, day tours, taxis, and ferries and flights to the outer islands.",
"lead": "Outside Naha, a rental car is the easiest way to see Okinawa's main island. In Naha itself you don't need one: the Yui Rail monorail links the airport, Kokusai-dori and Shuri Castle. Without a car, buses and day tours cover the main sights in the centre and north, but they're slower and less frequent. Ferries from Naha's Tomari Port and short flights reach the outer islands.",
"checked": "2026-11-28",
"facts": [
    ("In Naha", "Yui Rail monorail and walking"),
    ("Rest of main island", "Rental car, bus or day tour"),
    ("Monorail day pass", "&yen;1,000 (24 hours)"),
    ("Outer islands", "Ferry from Tomari Port, or fly"),
],
"body": """
<h2 id="choose">Which way to travel</h2>
<div class="table-wrap"><table>
  <caption>Ways to get around the main island</caption>
  <thead><tr><th scope="col">Option</th><th scope="col">Good for</th><th scope="col">Watch out for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Rental car</th><td>The north, beaches, families, flexible plans</td><td>Traffic around Naha; you need the right licence</td></tr>
    <tr><th scope="row">Yui Rail monorail</th><td>Airport, central Naha, Shuri Castle</td><td>Only serves Naha and Urasoe</td></tr>
    <tr><th scope="row">Route buses</th><td>Budget travel along the main roads</td><td>Slow, less frequent in the north, timetables change</td></tr>
    <tr><th scope="row">Day tours</th><td>The north without driving</td><td>Fixed times and stops</td></tr>
    <tr><th scope="row">Taxi</th><td>Short hops, late nights</td><td>Expensive over long distances</td></tr>
  </tbody>
</table></div>

<h2 id="car">Driving</h2>
<p>A car lets you reach Churaumi Aquarium, Kouri Island, Cape Manzamo and the Yanbaru forest at your own pace. Most visitors pick one up near the airport and skip the car while they're staying in Naha. Our <a href="/plan/car-rental/">car rental guide</a> explains the international driving permit rules, expressway tolls and how to book.</p>

<h2 id="monorail">Yui Rail monorail</h2>
<p>The Yui Rail runs from Naha Airport through central Naha to Shuri and on to Urasoe. It's quick and avoids the city's traffic. A 1-day pass costs &yen;1,000 and a 2-day pass &yen;1,800, valid for 24 or 48 hours from purchase. The prepaid OKICA card also works at the gates.</p>

<h2 id="bus">Buses</h2>
<p>Four bus companies run routes across the main island. Express route 111 and the Yanbaru Express connect the airport and Naha with Nago and the north. Timetables change often, so check the official bus site before you travel.</p>
<ul>
  <li>The <strong>Okinawa Airport Shuttle</strong> to Onna, Nago and the aquarium is suspended from Naha Airport from 15 October 2026 to 31 January 2027.</li>
  <li>A <strong>1-day pass</strong> covering the four bus companies and the Yui Rail is on sale until 31 March 2027 for &yen;3,500 (children &yen;1,750). It doesn't cover routes 111 and 117, airport limousine buses or sightseeing buses.</li>
  <li>The Okinawa Multilingual Contact Center can help in English, Chinese, Korean and Thai.</li>
</ul>

<h2 id="tours">Day tours</h2>
<p>If you don't want to drive, a day tour from Naha is the simplest way to see the north in one go. Most combine Churaumi Aquarium with stops such as Cape Manzamo, Kouri Island and the Nakijin or Bise areas.</p>
<div class="book">
  <h3>Northern Okinawa day tours</h3>
  <p><a href="https://www.getyourguide.com/s/?q=Okinawa%20day%20tour&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Day tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20day%20tour&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>on KKday</a></p>
</div>

<h2 id="islands">Reaching the outer islands</h2>
<div class="table-wrap"><table>
  <caption>Ferries from Naha (Tomari Port)</caption>
  <thead><tr><th scope="col">Island</th><th scope="col">Express boat</th><th scope="col">Regular ferry</th></tr></thead>
  <tbody>
    <tr><th scope="row">Tokashiki</th><td>40 min</td><td>1 h 10 min</td></tr>
    <tr><th scope="row">Aka</th><td>50 min</td><td>1 h 30 min</td></tr>
    <tr><th scope="row">Zamami</th><td>50 min to 1 h 10 min</td><td>2 h</td></tr>
    <tr><th scope="row">Kume</th><td>1 h 30 min</td><td>3 h</td></tr>
  </tbody>
</table></div>
<p>Smaller ferries leave from other ports: Motobu to Ie Island (30 minutes) and Azama in Nanjo to Kudaka Island (15 minutes by express boat). For Miyako, Ishigaki and the Yaeyama islands, fly from Naha. From Ishigaki Port, express boats reach Taketomi in 15 minutes and Iriomote in 40 to 50 minutes. Weather can cancel sailings, so leave slack in your plans.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do I need a car in Okinawa?", "Not in Naha. To see the north and the beaches in a short trip, a car is much easier, though buses and day tours work if you don't drive."),
    ("Is there a train in Okinawa?", "Only the Yui Rail monorail in Naha and Urasoe. There's no train line to the rest of the island."),
    ("Can you get to Churaumi Aquarium by bus?", "Yes. Route 111 or the Yanbaru Express goes to Nago, with connections to the aquarium. The Airport Shuttle doesn't leave from Naha Airport until February 2027."),
],
"sources": [
    ("Okinawa bus information: routes, passes and notices", "https://kotsu-okinawa.org/en/"),
    ("Yui Rail: tickets and passes (official)", "https://yui-rail.co.jp/en/guide/"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/plan/car-rental/", "/plan/getting-there/", "/north/churaumi-aquarium/"],
},

# ------------------------------------------------------------ TRAVEL INSURANCE
{
"path": "/plan/travel-insurance/",
"title": "Travel Insurance for Okinawa and Japan: Do You Need It? | Okinawa Island Guide",
"h1": "Travel insurance for Okinawa",
"kicker": "Plan your trip",
"description": "Why Japan's government strongly recommends travel insurance for visitors, what to look for in a policy for Okinawa (medical cover, cashless treatment, typhoon delays), and when to buy it.",
"lead": "Japan's government strongly recommends that every visitor has private travel insurance with medical cover. Your home country's health cover doesn't pay Japanese hospitals, so without insurance you pay the full bill yourself, and visitors with unpaid medical bills can be refused entry to Japan in future. For Okinawa, also check that the policy covers trip delays, because typhoons can cancel flights and ferries.",
"checked": "2026-11-28",
"facts": [
    ("Recommended by", "Japan's government and JNTO"),
    ("Home health cover", "Not accepted by Japanese hospitals"),
    ("Look for", "Medical, cashless treatment, delays"),
    ("Can buy after arrival", "Yes, some policies"),
],
"body": """
<h2 id="why">Why it matters in Japan</h2>
<p>Treatment in Japan is good, but visitors aren't covered by Japan's national health insurance. If you're hurt or ill and have no travel insurance, you pay the full cost, which can be a large sum even for a minor injury. Since 2021, foreign visitors with unpaid medical bills may be refused entry to Japan on a later trip.</p>

<h2 id="what">What to look for</h2>
<ul>
  <li><strong>Medical cover</strong> high enough for hospital treatment and an emergency evacuation from a small island.</li>
  <li><strong>Cashless treatment,</strong> where the insurer pays the hospital directly, plus help finding a hospital and medical interpreting. Japan's tourism authorities specifically recommend these.</li>
  <li><strong>Trip delay and cancellation</strong> for typhoons. Okinawa's typhoon season runs from June to September, peaking in August.</li>
  <li><strong>Water sports.</strong> Check that snorkelling and diving are covered, and to what depth.</li>
  <li><strong>The emergency phone number</strong> saved in your phone and written down.</li>
</ul>
<p>Some policies, such as those for pregnancy and childbirth care, have exclusions that can be expensive in Japan, so read the details before you buy.</p>

<h2 id="when">When to buy</h2>
<p>Buy it when you book, so cancellation cover starts early. If you've already arrived, Japan's tourism agency lists policies you can buy after entering Japan.</p>
<div class="book">
  <h3>Travel medical insurance</h3>
  <p>SafetyWing covers medical costs for travellers and digital nomads, bought online by the week or month. Check its limits and exclusions against the list above.</p>
  <p><!-- SafetyWing: shared NGM referenceID + utm_campaign=okinawaislandguide --><a href="https://safetywing.com/nomad-insurance?referenceID=26645558&utm_source=26645558&utm_medium=Ambassador&utm_campaign=okinawaislandguide" {AFF}>SafetyWing Nomad Insurance</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Is travel insurance mandatory for Japan?", "No, but Japan's government strongly recommends it for all visitors, because foreign health insurance isn't accepted by Japanese hospitals."),
    ("What happens if I can't pay a hospital bill in Japan?", "You remain liable for it, and since 2021 visitors with unpaid medical bills may be refused entry to Japan in future."),
    ("Can I buy travel insurance after arriving in Japan?", "Yes, some policies can be bought after you arrive. JNTO's safe-travel site lists them."),
],
"sources": [
    ("JNTO: travel insurance (official)", "https://www.japan.travel/en/plan/travel-insurance-in-japan/"),
    ("JNTO: private medical insurance for visitors", "https://www.jnto.go.jp/emergency/eng/do_travel_insurance04.html"),
    ("Government of Japan: information for international visitors (Dec 2025)", "https://www.gov-online.go.jp/hlj/en/december_2025/december_2025-09.html"),
    ("Embassy of Japan in the US: travel insurance", "https://www.us.emb-japan.go.jp/itpr_ja/travel.insurance.html"),
],
"related": ["/plan/best-time-to-visit/", "/plan/getting-there/"],
},

# ------------------------------------------------------------------------ NAHA
{
"path": "/naha/",
"title": "Naha Travel Guide: Things to Do in Okinawa's Capital | Okinawa Island Guide",
"h1": "Naha: things to do in Okinawa's capital",
"kicker": "Main island",
"description": "What to see and do in Naha: Kokusai-dori, Makishi Public Market, Tsuboya pottery street, Shuri Castle, Tamaudun, Shikinaen Garden and Naminoue, with prices, hours and how to get around.",
"lead": "Naha is Okinawa's capital and the easiest place to start a trip: the airport is next door and the Yui Rail monorail runs through the centre. Give it at least a full day. Walk Kokusai-dori and the covered market streets, eat at Makishi Public Market, browse the pottery shops of Tsuboya, then spend a morning in Shuri for the castle, the royal mausoleum and Shikinaen Garden.",
"checked": "2026-11-28",
"facts": [
    ("Time needed", "1 to 2 days"),
    ("Getting around", "Yui Rail, walking, buses"),
    ("Royal sites", "Shuri Castle, Tamaudun, Shikinaen"),
    ("Car needed?", "No"),
],
"body": """
<h2 id="kokusai">Kokusai-dori and the market streets</h2>
<p>Kokusai-dori (&ldquo;International Street&rdquo;) is Naha's main shopping street, about a 5-minute walk from Kencho-mae Station. It's lined with souvenir shops, restaurants and bars. The covered arcades that branch off it, such as Heiwa-dori, lead into the older market area.</p>

<h2 id="makishi">Makishi Public Market</h2>
<p>Naha City First Makishi Public Market is Okinawa's largest market. It was rebuilt and reopened in March 2023. The ground floor sells fish, meat and local produce, and the restaurants upstairs will cook what you buy for a small fee, usually around &yen;500 for up to three items. Pay the stall for the ingredients and the restaurant for the cooking.</p>
<ul>
  <li><strong>Hours:</strong> roughly 8:00 to 22:00, varying by shop; last orders upstairs around 20:00</li>
  <li><strong>Tip:</strong> pick your restaurant first and check its cooking fee before you buy, and bring cash</li>
</ul>

<h2 id="tsuboya">Tsuboya pottery street</h2>
<p>Tsuboya is the home of Okinawan pottery (<em>yachimun</em>). Its stone-paved main street has kilns, workshops and shops selling everything from cups to <em>shisa</em> lion-dogs. The Naha Municipal Tsuboya Pottery Museum (&yen;350, 10:00&ndash;18:00, closed Mondays) explains the history. It's about a 10-minute walk from Makishi Station.</p>

<h2 id="shuri">Shuri: castle, mausoleum and garden</h2>
<p>Shuri, at the eastern end of the monorail, was the royal capital of the Ryukyu Kingdom. Three of its sites are part of a UNESCO World Heritage listing.</p>
<div class="table-wrap"><table>
  <caption>Royal sites in Shuri</caption>
  <thead><tr><th scope="col">Site</th><th scope="col">Adult entry</th><th scope="col">Hours</th><th scope="col">Closed</th></tr></thead>
  <tbody>
    <tr><th scope="row"><a href="/naha/shuri-castle/">Shuri Castle</a></th><td>&yen;1,000 (paid area)</td><td>See our guide</td><td>&ndash;</td></tr>
    <tr><th scope="row">Tamaudun Royal Mausoleum</th><td>&yen;300</td><td>9:00&ndash;18:00 (last entry 17:30)</td><td>Open daily</td></tr>
    <tr><th scope="row">Shikinaen Garden</th><td>&yen;400</td><td>9:00&ndash;18:00 Apr&ndash;Sep; 9:00&ndash;17:30 Oct&ndash;Mar</td><td>Wednesdays</td></tr>
  </tbody>
</table></div>
<p>Tamaudun, built in 1501, is a short walk from the castle. Shikinaen, the royal family's former villa and garden, isn't on the monorail: take a taxi or a bus (lines 2, 3, 5 or 14) to the Shikinaen-mae stop. Shuri Castle's main hall reopened in November 2026 with timed reservations, so read our <a href="/naha/shuri-castle/">Shuri Castle guide</a> before you go.</p>

<h2 id="more">More to see</h2>
<ul>
  <li><strong>Naminoue Shrine and beach:</strong> a shrine on a cliff above the city's own small beach.</li>
  <li><strong>Okinawa Prefectural Museum and Art Museum</strong> in Omoromachi, for Ryukyu history and culture.</li>
  <li><strong>Tomari Port,</strong> where boats leave for the Kerama Islands. See our <a href="/things-to-do/beaches/">beaches guide</a>.</li>
</ul>
<div class="book">
  <h3>Naha tours and experiences</h3>
  <p><a href="https://www.getyourguide.com/s/?q=Naha&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Naha tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Naha&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>

<h2 id="stay">Staying in Naha</h2>
<p>Naha is the best base if you don't have a car. Hotels near Kencho-mae, Asahibashi or Makishi stations put you within walking distance of Kokusai-dori. See <a href="/where-to-stay/">where to stay</a> for other areas.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How many days do you need in Naha?", "One full day covers Kokusai-dori, the market and Tsuboya; add a morning for Shuri Castle, Tamaudun and Shikinaen."),
    ("Is Shikinaen Garden open every day?", "No. It closes on Wednesdays (or the next day if Wednesday is a public holiday)."),
    ("How does the Makishi Public Market cooking work?", "Buy seafood or meat downstairs, then take it to a restaurant upstairs, which cooks it for a fee of around &yen;500 for up to three items."),
],
"sources": [
    ("Government of Japan: Makishi Public Market (Nov 2025)", "https://www.gov-online.go.jp/hlj/en/november_2025/november_2025-07.html"),
    ("Enjoy Okinawa: Makishi Public Market hours", "https://enjoyokinawa.cerulean-blue.co.jp/en/tourism/81"),
    ("Yui Rail: Tsuboya Pottery Museum", "https://www.yui-rail.co.jp/navi/en/?p=1483"),
    ("GLT Japan: Tamaudun", "https://www.gltjp.com/en/directory/item/13319/"),
    ("GLT Japan: Shikinaen Royal Garden", "https://www.gltjp.com/en/directory/item/13316/"),
    ("Navitime: Shikinaen hours and fees", "https://travel.navitime.com/en/area/jp/spot/02301-1300669/"),
],
"related": ["/naha/shuri-castle/", "/where-to-stay/", "/plan/getting-around/"],
},

# --------------------------------------------------------------------- ISHIGAKI
{
"path": "/islands/ishigaki/",
"title": "Ishigaki Island Guide: Kabira Bay, Taketomi and Iriomote | Okinawa Island Guide",
"h1": "Ishigaki Island and the Yaeyama Islands",
"kicker": "Islands",
"description": "How to visit Ishigaki: flights, Kabira Bay's glass-bottom boats (no swimming), snorkelling, and day trips by fast ferry to Taketomi and Iriomote.",
"lead": "Ishigaki is the gateway to the Yaeyama Islands, about 400 km south-west of Okinawa's main island and an hour's flight from Naha. Its best-known sight, Kabira Bay, is for looking rather than swimming: you see the coral from a glass-bottom boat. Ishigaki Port is the hub for fast ferries to Taketomi, Iriomote and the smaller islands, so plan at least three nights to make the most of it.",
"checked": "2026-11-28",
"facts": [
    ("Flight from Naha", "About 1 hour"),
    ("Kabira Bay", "No swimming; glass-bottom boats"),
    ("To Taketomi", "15 min by fast ferry"),
    ("To Iriomote", "40 to 50 min by fast ferry"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>Ishigaki is reached by air. Flights from Naha take about an hour, and there are direct flights from Tokyo (about 3 to 3.5 hours), Osaka (about 2.5 hours), Nagoya and Fukuoka. The airport is on the east coast; most hotels are in the town near the port or along the coast. A rental car is the easiest way to get around the island itself.</p>

<h2 id="kabira">Kabira Bay</h2>
<p>Kabira Bay's turquoise water and small islets are Ishigaki's postcard view. Swimming and snorkelling from the beach aren't allowed, because of strong currents and boat traffic. Instead, take a glass-bottom boat: trips last about 30 minutes and cost roughly &yen;1,300 to &yen;2,000 depending on the operator. Looking at the bay from the shore and the Kabira Park lookout is free.</p>

<h2 id="sea">Snorkelling and diving</h2>
<p>Swimming, snorkelling and diving are among the island's most popular activities elsewhere around the coast. Shiraho Reef on the south-east shore has the largest community of blue coral in the Northern Hemisphere, with glass-bottom boat tours of its own. Boat snorkel tours also go out to sandbars and reefs off the island.</p>

<h2 id="islands">Day trips to the Yaeyama islands</h2>
<div class="table-wrap"><table>
  <caption>Fast ferries from Ishigaki Port</caption>
  <thead><tr><th scope="col">Island</th><th scope="col">Time</th><th scope="col">Known for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Taketomi</th><td>15 min</td><td>Traditional village of red-tiled houses and white sand lanes</td></tr>
    <tr><th scope="row">Kohama</th><td>30 min</td><td>Quiet island with resorts and views</td></tr>
    <tr><th scope="row">Kuroshima</th><td>30 min</td><td>Flat cattle-farming island, good by bicycle</td></tr>
    <tr><th scope="row">Iriomote (Ohara / Uehara)</th><td>40 / 50 min</td><td>Jungle, mangrove rivers and waterfalls</td></tr>
    <tr><th scope="row">Hateruma</th><td>1 h</td><td>Japan's southernmost inhabited island</td></tr>
  </tbody>
</table></div>
<p>Ferries can be cancelled in rough seas, especially on the longer routes to Hateruma. Iriomote is big enough to deserve a night or two; a guided kayak or mangrove tour is the easiest way to see it.</p>
<div class="book">
  <h3>Ishigaki tours</h3>
  <p><!-- TP sub-IDs oig-ishigaki-* --><a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/WZwRDx2S" {AFF}>on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Ishigaki&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="when">When to go</h2>
<p>The Yaeyama Islands are warm all year. Summer brings the calmest, clearest water but also typhoon risk; see <a href="/plan/best-time-to-visit/">the best time to visit</a> and leave a spare day in case flights or ferries are cancelled.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you swim at Kabira Bay?", "No. Swimming and snorkelling from the beach aren't permitted. Take a glass-bottom boat to see the coral instead."),
    ("How long is the flight from Naha to Ishigaki?", "About an hour."),
    ("Can you visit Taketomi as a day trip from Ishigaki?", "Yes. The fast ferry takes about 15 minutes, so a half or full day is plenty."),
    ("How many days do you need on Ishigaki?", "At least three nights to see Ishigaki itself and take a day trip to Taketomi or Iriomote."),
],
"sources": [
    ("Visit Okinawa Japan: Ishigaki Island (official)", "https://visitokinawajapan.com/?p=1720"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("ANA: Kabira Bay glass-bottom boats", "https://www.ana.co.jp/en/us/japan-travel-planner/okinawa/0000007.html"),
    ("Watabi: Ishigaki and Yaeyama guide (glass boat fares)", "https://watabi.org/en/articles/ishigaki-yaeyama-guide"),
    ("Jeepe: Ishigaki travel guide (flight times)", "https://www.jeepe.jp/en/articles/ishigaki-island-travel-guide-1480"),
],
"related": ["/islands/miyako/", "/things-to-do/beaches/", "/plan/getting-around/"],
},

# ----------------------------------------------------------------------- MIYAKO
{
"path": "/islands/miyako/",
"title": "Miyako Island Guide: Yonaha Maehama, Irabu Bridge and Beaches | Okinawa Island Guide",
"h1": "Miyako Island: beaches and bridges",
"kicker": "Islands",
"description": "How to visit Miyako Island: flights from Naha and mainland Japan, Yonaha Maehama Beach, the Irabu Bridge and bridge-linked islands, Cape Higashi-Hennazaki and 17END.",
"lead": "Miyako Island is a beach island about 45 to 50 minutes by air from Naha, with some of Japan's clearest water. Its best-known beach, Yonaha Maehama, has about 7 km of white sand. Bridges link Miyako to Irabu, Shimoji, Kurima and Ikema islands, so with a rental car you can drive across several islands in a day, including the 3.5 km Irabu Bridge, Japan's longest toll-free bridge.",
"checked": "2026-11-28",
"facts": [
    ("Flight from Naha", "About 45 to 50 minutes"),
    ("Best beach", "Yonaha Maehama (about 7 km)"),
    ("Irabu Bridge", "3,540 m, toll-free"),
    ("Getting around", "Rental car"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>Miyako is only reachable by plane. Flights from Naha take about 45 to 50 minutes, and there are direct flights from Tokyo Haneda, Osaka Kansai, Nagoya and Fukuoka. The island has two airports: Miyako Airport, near the main town of Hirara, and Shimojishima Airport on Shimoji Island, handy for Irabu and 17END.</p>
<p>The island is compact: driving between its two furthest capes takes about 45 minutes. A rental car is by far the easiest way to see it.</p>

<h2 id="beaches">Beaches</h2>
<ul>
  <li><strong>Yonaha Maehama:</strong> about 7 km of white sand and shallow water, regularly named one of Japan's best beaches, and a good sunset spot.</li>
  <li><strong>Sunayama Beach:</strong> reached over a sand hill, with a natural rock arch.</li>
  <li><strong>Yoshino Beach:</strong> known for snorkelling close to shore.</li>
</ul>
<p>As on the main island, swim at beaches with set swimming areas in season and follow local signs. See our <a href="/things-to-do/beaches/#safety">beach safety tips</a>.</p>

<h2 id="bridges">The bridges and outer islands</h2>
<ul>
  <li><strong>Irabu Bridge</strong> (3,540 m) to Irabu and Shimoji islands, about 15 to 20 minutes' drive from Hirara.</li>
  <li><strong>17END,</strong> at the north end of Shimojishima Airport's runway, is famous for its clear water and for the white sandbars that appear at low tide. Whether they show depends on the tide and the weather; keep to the marked areas.</li>
  <li><strong>Kurima Bridge</strong> to Kurima Island, opposite Yonaha Maehama.</li>
  <li><strong>Ikema Bridge</strong> to Ikema Island at the northern tip.</li>
</ul>

<h2 id="cape">Cape Higashi-Hennazaki</h2>
<p>This long, thin cape at the island's eastern tip has cliffs, a lighthouse and wide-open sea views. It's also one of the island's best spots for stargazing.</p>
<div class="book">
  <h3>Miyako tours</h3>
  <p><!-- TP sub-ID oig-miyako-klook --><a href="https://klook.tpx.lu/nVDWcWjt" {AFF}>Miyako tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Miyakojima&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="food">Food</h2>
<p>Try Miyako soba, local mangoes in early summer, and <em>yukishio</em>, a fine &ldquo;snow salt&rdquo; made on the island.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How do you get to Miyako Island?", "By plane: about 45 to 50 minutes from Naha, or direct from Tokyo, Osaka, Nagoya or Fukuoka."),
    ("Do I need a car on Miyako?", "It's strongly recommended. The beaches, capes and bridge-linked islands are spread out and buses are limited."),
    ("What is the longest bridge on Miyako?", "The Irabu Bridge, 3,540 m, Japan's longest toll-free bridge."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("japan-guide.com: Miyako Island", "https://www.japan-guide.com/e/e7300.html"),
    ("Watabi: Miyakojima guide", "https://watabi.org/en/articles/miyakojima-guide"),
    ("Veltra: Miyako sightseeing guide", "https://cruise.veltra.com/magazine/articles/miyako-port-sightseeing-guide"),
    ("JAL: Miyakojima beaches", "https://www.jal.co.jp/br/en/guide-to-japan/destinations/articles/okinawa/miyakojima-island-best-bearches-of-okinawa.html"),
],
"related": ["/islands/ishigaki/", "/things-to-do/beaches/", "/plan/best-time-to-visit/"],
},

# ------------------------------------------------------------------ ITINERARY
{
"path": "/plan/okinawa-itinerary-5-days/",
"title": "5 Days in Okinawa: A Practical Itinerary | Okinawa Island Guide",
"h1": "5 days in Okinawa: an itinerary",
"kicker": "Plan your trip",
"description": "A practical 5-day Okinawa itinerary: Naha and Shuri, the Kerama Islands by boat, the Onna coast, Churaumi Aquarium and the north, with a rental car for days 3 to 5.",
"lead": "Five days is enough to see the best of Okinawa's main island and one outer island. Spend two days in Naha (including a boat day to the Kerama Islands) without a car, then pick up a rental car and spend three days heading north via the Onna coast, Churaumi Aquarium and the Motobu Peninsula. Stay two nights in Naha and three in the north.",
"checked": "2026-11-28",
"facts": [
    ("Bases", "Naha (2 nights), north (3 nights)"),
    ("Car", "Days 3 to 5 only"),
    ("Book ahead", "Shuri Castle, Kerama boat, car"),
    ("Swap", "Junglia for a beach day"),
],
"body": """
<h2 id="day1">Day 1: Naha and Shuri</h2>
<ul>
  <li><strong>Morning:</strong> take the Yui Rail to Shuri. Visit <a href="/naha/shuri-castle/">Shuri Castle</a> (book a timed Seiden slot) and Tamaudun.</li>
  <li><strong>Afternoon:</strong> Shikinaen Garden (closed Wednesdays), then Tsuboya pottery street.</li>
  <li><strong>Evening:</strong> dinner at <a href="/naha/#makishi">Makishi Public Market</a> and a walk along Kokusai-dori.</li>
</ul>

<h2 id="day2">Day 2: the Kerama Islands</h2>
<p>Take an early express boat from Tomari Port to Zamami (50 minutes to 1 hour 10 minutes) for Furuzamami Beach, or join a snorkel tour. Book the boat ahead in summer, and keep a backup plan in Naha in case rough seas cancel sailings.</p>

<h2 id="day3">Day 3: Onna coast</h2>
<p>Pick up your <a href="/plan/car-rental/">rental car</a> and drive north. Stop at American Village in Chatan, then Cape Maeda for snorkelling or a Blue Cave tour, and Cape Manzamo at sunset. Stay on the Onna coast or continue to Nago.</p>

<h2 id="day4">Day 4: Churaumi Aquarium and Motobu</h2>
<p>Arrive at <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a> when it opens to beat the crowds. Afterwards, swim at Emerald Beach next door, then drive over the bridge to Kouri Island. Stay in Motobu or Nago.</p>

<h2 id="day5">Day 5: the north, then back to Naha</h2>
<p>Choose between <a href="/north/junglia/">Junglia</a>, the new theme park near Nago, or a quieter morning in the Yanbaru forest. Allow about 2 hours to drive back to Naha Airport, and longer at rush hour.</p>

<h2 id="tweaks">Ways to change it</h2>
<ul>
  <li><strong>No car?</strong> Stay in Naha all five nights and replace days 3 to 5 with a northern <a href="/plan/getting-around/#tours">day tour</a>, a second island day and a beach day in Chatan.</li>
  <li><strong>More beach time?</strong> Swap the Kerama day for a flight to <a href="/islands/miyako/">Miyako</a> or <a href="/islands/ishigaki/">Ishigaki</a> and add two nights there.</li>
  <li><strong>Winter (January to March)?</strong> Add a <a href="/plan/best-time-to-visit/">whale-watching</a> trip from Naha.</li>
</ul>
<div class="book">
  <h3>Book the key pieces</h3>
  <p><a href="https://klook.tpx.lu/iv1iawWK" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama trips on Klook</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Car rental on Klook</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Is 5 days enough for Okinawa?", "Yes for the main island and one boat trip. For Ishigaki or Miyako as well, plan a week or more."),
    ("Do I need a car for 5 days in Okinawa?", "Not for Naha. For the north and the aquarium, a car for the last three days saves a lot of time."),
    ("Where should I stay on a 5-day trip?", "Two nights in Naha, then three in Onna, Nago or Motobu."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Avygeo: driving times from Naha", "https://www.avygeo.com/en/guide/asia/japan/r-792-okinawa/where-to-stay"),
],
"related": ["/where-to-stay/", "/plan/car-rental/", "/plan/getting-around/"],
},

# ---------------------------------------------------------------------- CHATAN
{
"path": "/central/chatan/",
"title": "Chatan and American Village: Okinawa Travel Guide | Okinawa Island Guide",
"h1": "Chatan and American Village",
"kicker": "Main island",
"description": "A guide to Chatan on Okinawa's west coast: Mihama American Village and Depot Island, Sunset and Araha beaches, the sunset sea wall, parking and how to get there from Naha.",
"lead": "Chatan is a seaside town about 30 minutes' drive north of Naha, best known for Mihama American Village, a shopping and dining area modelled on the American West Coast. It has a big Ferris wheel, two beaches in walking distance and some of the best sunset views on the island. It's an easy half-day trip from Naha and a good base if you want evenings out without driving.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 30 min by car"),
    ("Main sight", "Mihama American Village"),
    ("Beaches", "Sunset Beach, Araha Beach"),
    ("Best time", "Late afternoon to evening"),
],
"body": """
<h2 id="american-village">Mihama American Village</h2>
<p>American Village is a resort-style area of shops, restaurants, a cinema, hotels and a hot spring, with a Ferris wheel as its landmark. The busiest part is Depot Island, five connected buildings (Depot A to E) full of clothing stores, cafes and photo spots. Its seaside boardwalk is the place to be at sunset. Restaurants cover everything from Okinawan food to Indian, Thai and Italian.</p>
<ul>
  <li><strong>Parking:</strong> there are several car parks. If you're unsure, use the Chatan Town car park, which holds about 1,500 cars.</li>
  <li><strong>Timing:</strong> come in the late afternoon, watch the sunset, then stay for dinner. Shops stay open after dark.</li>
</ul>

<h2 id="beaches">Beaches</h2>
<div class="table-wrap"><table>
  <caption>Chatan's beaches</caption>
  <thead><tr><th scope="col">Beach</th><th scope="col">Good for</th><th scope="col">Notes</th></tr></thead>
  <tbody>
    <tr><th scope="row">Sunset Beach</th><td>Sunsets, a quick swim, barbecues</td><td>Free; swimming season mid-April to November; right next to American Village</td></tr>
    <tr><th scope="row">Araha Beach</th><td>Families, water sports</td><td>Man-made but natural-looking, with palm trees, cafes and barbecue areas</td></tr>
  </tbody>
</table></div>
<p>Both beaches have netted swimming areas in season. See our <a href="/things-to-do/beaches/">beaches guide</a> for jellyfish safety.</p>

<h2 id="sea">On the water</h2>
<p>Chatan Fisharena, next to American Village, is the base for sunset cruises, diving, kayaking and stand-up paddleboarding.</p>
<div class="book">
  <h3>Chatan activities</h3>
  <p><a href="https://www.getyourguide.com/s/?q=Chatan&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Chatan tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Chatan%20Okinawa&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>

<h2 id="getting-there">Getting there</h2>
<p>American Village is about 15 km north of Naha, roughly 30 minutes by car outside rush hour. Without a car, local buses run along Route 58 from Naha. If you'd like to stay, see <a href="/where-to-stay/#chatan">where to stay</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is American Village worth visiting?", "Yes, especially in the late afternoon and evening for the sunset, the boardwalk and dinner."),
    ("Is there parking at American Village?", "Yes. There are several car parks; the Chatan Town car park holds about 1,500 cars."),
    ("How far is Chatan from Naha?", "About 15 km, or roughly 30 minutes by car."),
],
"sources": [
    ("ANA: Mihama American Village", "https://www.ana.co.jp/en/jp/japan-travel-planner/okinawa/0000010.html"),
    ("GLT Japan: American Village guide", "https://www.gltjp.com/en/article/item/21095/"),
    ("Veltra: American Village parking", "https://www.veltra.com/jp/yokka/article/american-village-en/"),
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
],
"related": ["/where-to-stay/", "/things-to-do/beaches/", "/naha/"],
},

# ---------------------------------------------------------------------- MOTOBU
{
"path": "/north/motobu/",
"title": "Motobu Peninsula Guide: Churaumi, Kouri Island and Nakijin Castle | Okinawa Island Guide",
"h1": "The Motobu Peninsula",
"kicker": "Main island",
"description": "A guide to the Motobu Peninsula in northern Okinawa: Churaumi Aquarium and Emerald Beach, the Bise fukugi tree lanes, Nakijin Castle ruins, Kouri Island and ferries to Minna and Ie islands.",
"lead": "The Motobu Peninsula, about 2 hours' drive north of Naha, packs many of northern Okinawa's highlights into a small area. Churaumi Aquarium and Emerald Beach are in Ocean Expo Park, the Bise fukugi tree lanes are a short walk away, the Nakijin Castle ruins are about 10 minutes by car, and the 1,960 m Kouri Bridge leads to Kouri Island. Stay a night or two to see it without rushing.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 2 hours by car"),
    ("Must-see", "Churaumi Aquarium"),
    ("Kouri Bridge", "1,960 m, free to cross"),
    ("Car needed?", "Yes, or a day tour"),
],
"body": """
<h2 id="expo-park">Ocean Expo Park: Churaumi and Emerald Beach</h2>
<p>Ocean Expo Park is free to enter and holds <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a>, with its whale sharks and manta rays, and Emerald Beach, a free beach with netted swimming from April to October. Go to the aquarium early, then swim in the afternoon.</p>

<h2 id="bise">Bise fukugi tree lanes</h2>
<p>Next to Ocean Expo Park, the village of Bise has quiet sandy lanes lined with fukugi trees, some estimated to be around 300 years old. It's lovely on foot or by rented bicycle, and shady on a hot day.</p>

<h2 id="nakijin">Nakijin Castle ruins</h2>
<p>Nakijin Castle is one of Okinawa's UNESCO-listed castle sites. Its stone walls run for about 1.5 km and reach 8 m high, with views over the sea towards Kouri Island. In January and February it's one of the island's best-known spots for early cherry blossoms.</p>
<ul>
  <li><strong>Hours:</strong> 8:00 to 18:00 (to 19:00 May to August)</li>
  <li><strong>Entry:</strong> a paid ticket; check the official site for the current price</li>
  <li><strong>Getting there:</strong> about 10 minutes by car from the aquarium; the Yanbaru Express bus stops at the ruins</li>
</ul>

<h2 id="kouri">Kouri Island</h2>
<p>The Kouri Bridge, 1,960 m long and free to cross, runs over shallow turquoise water to Kouri Island, about 20 minutes' drive from Nakijin. The island has beaches, cafes and viewpoints, and it's a short loop to drive.</p>

<h2 id="islands">Ferries to Minna and Ie islands</h2>
<ul>
  <li><strong>Minna Island:</strong> about 15 minutes by fast boat from Toguchi Port, a small flat island known for its beach.</li>
  <li><strong>Ie Island:</strong> about 30 minutes by ferry from Motobu Port.</li>
</ul>
<div class="book">
  <h3>Northern Okinawa tours</h3>
  <p><a href="https://klook.tpx.lu/iv1iawWK" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>Churaumi day tours on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Motobu%20Okinawa&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="getting-there">Getting there</h2>
<p>Drive via the Okinawa Expressway to its end at Kyoda, then follow the coast; allow about 2 hours from Naha Airport. By bus, the Yanbaru Express runs from Naha Airport to the aquarium and Nakijin Castle. See <a href="/plan/getting-around/">getting around</a> for bus details and <a href="/where-to-stay/#north">where to stay</a> in the north.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long does it take to drive from Naha to Motobu?", "About 2 hours from Naha Airport, using the Okinawa Expressway."),
    ("Is the Kouri Bridge free?", "Yes. The 1,960 m bridge to Kouri Island has no toll."),
    ("What is near Churaumi Aquarium?", "Emerald Beach and the Bise fukugi lanes are walking distance; Nakijin Castle and Kouri Island are a short drive."),
],
"sources": [
    ("Nakijin Village: tourist guidebook (PDF)", "https://www.nakijinson.jp/images/pamphlet/guide_book_en.pdf"),
    ("GLT Japan: Nakijin Castle Ruins (supervised by the site)", "https://www.gltjp.com/en/directory/item/15471/"),
    ("japan-guide.com: Nakijin Castle Ruins", "https://www.japan-guide.com/e/e7110.html"),
    ("Jeepe: Churaumi and northern Okinawa course", "https://www.jeepe.jp/en/articles/churaumi-northern-okinawa-course-2137"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/north/churaumi-aquarium/", "/north/junglia/", "/plan/okinawa-itinerary-5-days/"],
},

# ----------------------------------------------------------- BATTLE OF OKINAWA
{
"path": "/south/battle-of-okinawa-peace-memorials/",
"title": "Battle of Okinawa Sites and Peace Memorials: A Visitor's Guide | Okinawa Island Guide",
"h1": "Battle of Okinawa: peace memorials and museums",
"kicker": "History",
"description": "A respectful guide to visiting Okinawa's Second World War sites: Peace Memorial Park and the Cornerstone of Peace, the Prefectural Peace Memorial Museum, the Himeyuri Peace Museum and the former Navy Underground Headquarters.",
"lead": "The Battle of Okinawa in 1945 was one of the deadliest of the Second World War, and it killed a large share of Okinawa's civilians. The main memorials are in the south of the main island, within about 30 minutes of Naha by car. Peace Memorial Park in Itoman, with the Cornerstone of Peace and the Prefectural Peace Memorial Museum, is the most important. The Himeyuri Peace Museum and the former Navy Underground Headquarters are nearby, so the sites fit into one day.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Southern main island (Itoman, Tomigusuku)"),
    ("Time needed", "Half a day to a full day"),
    ("Memorial Day", "23 June (Okinawa Irei no Hi)"),
    ("Getting there", "Car recommended; some buses"),
],
"body": """
<h2 id="history">Why these sites matter</h2>
<p>American forces landed on Okinawa's main island on 1 April 1945. The fighting lasted almost three months and ended in the south of the island, around Mabuni in present-day Itoman, where Peace Memorial Park now stands. Soldiers from both sides died, and so did a very large number of Okinawan civilians, many of them caught between the armies in caves and villages in the south. Every year on 23 June, Okinawa Memorial Day, a ceremony is held at the park.</p>
<p>These are places of mourning for many local families. Visit quietly, dress respectfully, and follow any request not to take photos.</p>

<h2 id="sites">The main sites</h2>
<div class="table-wrap"><table>
  <caption>War memorials and museums in southern Okinawa</caption>
  <thead><tr><th scope="col">Site</th><th scope="col">Adult entry</th><th scope="col">Hours</th></tr></thead>
  <tbody>
    <tr><th scope="row">Peace Memorial Park and Cornerstone of Peace (Itoman)</th><td>Free</td><td>Park open daily</td></tr>
    <tr><th scope="row">Okinawa Prefectural Peace Memorial Museum (in the park)</th><td>&yen;300 for the permanent exhibition</td><td>9:00&ndash;17:00 (exhibition entry until 16:30); closed 29 Dec&ndash;3 Jan</td></tr>
    <tr><th scope="row">Himeyuri Peace Museum (Itoman)</th><td>&yen;450</td><td>9:00&ndash;17:25 (last entry 17:00); open daily</td></tr>
    <tr><th scope="row">Former Japanese Navy Underground Headquarters (Tomigusuku)</th><td>&yen;600</td><td>9:00&ndash;17:00 (last entry 16:30)</td></tr>
  </tbody>
</table></div>

<h3 id="peace-park">Peace Memorial Park and the Cornerstone of Peace</h3>
<p>The park sits on the cliffs at Mabuni, overlooking the sea. The Cornerstone of Peace is a set of black granite walls carved with the names of those who died in the battle, regardless of nationality or whether they were soldiers or civilians. It's free to visit. The National Okinawa War Cemetery and a Peace Statue are also in the park.</p>

<h3 id="museum">Okinawa Prefectural Peace Memorial Museum</h3>
<p>The museum tells the story of the battle from the point of view of Okinawa's people, including testimonies from survivors. The building is free to enter; only the permanent exhibition rooms charge admission. Allow at least an hour and a half.</p>

<h3 id="himeyuri">Himeyuri Peace Museum</h3>
<p>This museum remembers the Himeyuri student corps, schoolgirls and teachers mobilised as nurses, most of whom died in the final weeks of the battle. It's about 10 minutes by car from Peace Memorial Park. The Himeyuri Cenotaph outside can be visited even when the museum is closed. Online tickets are sold at a discount.</p>

<h3 id="navy-hq">Former Japanese Navy Underground Headquarters</h3>
<p>Dug by hand in 1944, this tunnel complex was the Japanese navy's command centre. Of about 450 m of tunnels, around 300 m are open to visitors. It's in Tomigusuku, between Naha and the southern sites, and has a lookout over Naha.</p>

<h2 id="visiting">Planning your visit</h2>
<ul>
  <li><strong>By car</strong> the three southern sites fit into one day from Naha. Start at the Navy Headquarters, then Himeyuri, then Peace Memorial Park.</li>
  <li><strong>By bus,</strong> route 82 links Himeyuri and the Heiwa-kinendo-iriguchi stop by Peace Memorial Park (about 15 minutes).</li>
  <li>These sites are emotionally heavy. Many visitors pair them with a quieter afternoon on the southern coast rather than a theme park.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Where is the Okinawa Peace Memorial Park?", "In Mabuni, Itoman, in the south of the main island, about 30 minutes or more by car from Naha."),
    ("Is the Cornerstone of Peace free to visit?", "Yes. The park and the Cornerstone of Peace are free; the Prefectural Peace Memorial Museum charges &yen;300 for its permanent exhibition."),
    ("What is Okinawa Memorial Day?", "23 June, when Okinawa remembers those who died in the Battle of Okinawa, with a ceremony at Peace Memorial Park."),
    ("Can you visit the Battle of Okinawa sites without a car?", "Yes, by bus, though it's slower. Route 82 connects the Himeyuri Peace Museum with Peace Memorial Park."),
],
"sources": [
    ("Himeyuri Peace Museum: visitor information (official)", "https://www.himeyuri.or.jp/?p=2384"),
    ("Himeyuri Peace Museum: access (official)", "https://www.himeyuri.or.jp/info-2/"),
    ("Okinawa Peace Memorial Museum: hours and fees", "https://okinawa-tourism.pages.dev/en/spots/okinawa-peace-memorial-museum/"),
    ("Navitime: former Navy Underground Headquarters", "https://travel.navitime.com/en/area/jp/spot/02301-1800233/"),
    ("Okinawa Prefectural Peace Memorial Museum (official)", "https://peace-museum.okinawa.jp/"),
],
"related": ["/naha/", "/naha/shuri-castle/", "/plan/okinawa-itinerary-5-days/"],
},

# ------------------------------------------------------------- KERAMA ISLANDS
{
"path": "/islands/kerama/",
"title": "Kerama Islands Guide: Zamami, Aka and Tokashiki from Naha | Okinawa Island Guide",
"h1": "The Kerama Islands: Zamami, Aka and Tokashiki",
"kicker": "Islands",
"description": "How to visit the Kerama Islands from Naha: express boats and ferries from Tomari Port, fares, which island to choose, Furuzamami Beach, snorkelling and winter whale watching.",
"lead": "The Kerama Islands are the easiest outer islands to reach from Naha: express boats from Tomari Port take 40 minutes to Tokashiki and 50 minutes to just over an hour to Aka and Zamami. They're part of Keramashoto National Park, known for very clear water, coral and sea turtles. Go for a day trip, but a night or two lets you enjoy the islands after the day visitors leave.",
"checked": "2026-11-28",
"facts": [
    ("From", "Tomari Port, Naha"),
    ("Express boat", "40 min (Tokashiki) to about 1 h (Zamami)"),
    ("Best beach", "Furuzamami (Zamami)"),
    ("Book ahead", "Express boats, especially in summer"),
],
"body": """
<h2 id="which">Which island?</h2>
<div class="table-wrap"><table>
  <caption>The main Kerama islands</caption>
  <thead><tr><th scope="col">Island</th><th scope="col">Express boat</th><th scope="col">Regular ferry</th><th scope="col">Best for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Tokashiki</th><td>40 min (Marine Liner)</td><td>1 h 10 min</td><td>The quickest trip; Aharen and Tokashiku beaches</td></tr>
    <tr><th scope="row">Aka</th><td>50 min</td><td>1 h 30 min</td><td>Small and quiet, with diving shops; bridges to Geruma and Fukaji</td></tr>
    <tr><th scope="row">Zamami</th><td>50 min to 1 h 10 min</td><td>2 h</td><td>Furuzamami Beach, viewpoints, whale watching in winter</td></tr>
  </tbody>
</table></div>

<h2 id="boats">Boats and fares</h2>
<ul>
  <li><strong>Zamami and Aka</strong> are served by the village-run express boat Queen Zamami and the slower Ferry Zamami. The Queen has cost about &yen;3,140 one way for adults and the ferry about &yen;2,120, with children half price. Fares have risen slightly in recent seasons, so check the village website.</li>
  <li><strong>Tokashiki</strong> is served by the Marine Liner Tokashiki express (about &yen;2,490 one way) and the Ferry Tokashiki (about &yen;1,660), plus a small environmental tax.</li>
  <li><strong>Departures</strong> are from Tomari Port (&ldquo;Tomarin&rdquo;) in Naha, but the express boats and ferries leave from different piers, so check which one your ticket is for.</li>
  <li><strong>Booking</strong> opens two months ahead. Timetables change month by month and boats are cancelled in rough seas.</li>
</ul>

<h2 id="zamami">Zamami</h2>
<p>Furuzamami Beach, about 20 minutes' walk or a short bus ride from the port, has white sand, shallow water and coral close to shore. The island's lookouts give views over the whole Kerama chain. From late December to early April, Zamami is one of Okinawa's main bases for whale watching, as humpback whales visit to breed.</p>

<h2 id="aka">Aka</h2>
<p>Aka is tiny and relaxed, with Nishihama Beach and dive shops that take you to some of the islands' best reefs. Bridges link it to the smaller islands of Geruma and Fukaji.</p>

<h2 id="tokashiki">Tokashiki</h2>
<p>The largest of the islands and the closest to Naha. Aharen Beach, on the far side from the port, is the main beach for swimming and snorkelling, reached by bus from the port.</p>
<div class="book">
  <h3>Kerama trips and snorkel tours</h3>
  <p>A tour from Naha takes care of boats, gear and timing, which is easiest on a day trip.</p>
  <p><a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama Islands trips on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Kerama%20Islands&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p>See our <a href="/things-to-do/beaches/#safety">beach safety tips</a> before you swim.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How do you get to the Kerama Islands?", "By express boat or ferry from Tomari Port in Naha: 40 minutes to Tokashiki and about an hour to Zamami on the fastest boats."),
    ("Can you do the Kerama Islands as a day trip?", "Yes. Take a morning express boat out and an afternoon boat back, or join a day tour from Naha."),
    ("Which Kerama island is best?", "Zamami for Furuzamami Beach and whale watching, Aka for diving and quiet, Tokashiki for the shortest trip."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Zamami English Guide: ferry fares", "https://zamamienglishguide.com/ferries"),
    ("Okinawa Island Guide (oki-islandguide.com): Tomari to Zamami and Aka", "https://www.oki-islandguide.com/getting-here-and-around/from-tomari-port-naha-city-to-zamami-aka-port"),
    ("Activity Japan: getting to Tokashiki", "https://en.activityjapan.com/feature/tokashikijima_access"),
    ("Rakuten Travel: best beaches in Okinawa", "https://travel.rakuten.com/contents/usa/en-us/guide/best-beaches-okinawa/"),
],
"related": ["/things-to-do/beaches/", "/islands/", "/plan/getting-around/"],
},

# --------------------------------------------------------------------- FOOD
{
"path": "/things-to-do/okinawan-food/",
"title": "Okinawan Food: 10 Dishes to Try and Where to Eat Them | Okinawa Island Guide",
"h1": "Okinawan food: what to eat",
"kicker": "Things to do",
"description": "A guide to Okinawan food: Okinawa soba, goya champuru, rafute, taco rice, sea grapes, sata andagi, awamori and more, with tips on where to try them.",
"lead": "Okinawan food is different from the rest of Japan's, shaped by the Ryukyu Kingdom's trade with China and South-East Asia and, more recently, by American influence. Start with three everyday dishes you'll find everywhere: Okinawa soba noodles, goya champuru stir-fry and taco rice. Then try rafute (slow-braised pork belly), sea grapes and a glass of awamori, the local spirit.",
"checked": "2026-11-28",
"facts": [
    ("Must-try", "Okinawa soba, goya champuru, taco rice"),
    ("Local drink", "Awamori, Orion beer"),
    ("Sweet", "Sata andagi doughnuts"),
    ("Where", "Shokudo diners, izakaya, markets"),
],
"body": """
<h2 id="dishes">Dishes to try</h2>
<div class="table-wrap"><table>
  <caption>Okinawan dishes</caption>
  <thead><tr><th scope="col">Dish</th><th scope="col">What it is</th></tr></thead>
  <tbody>
    <tr><th scope="row">Okinawa soba</th><td>Thick wheat noodles (not buckwheat) in a pork and bonito broth, topped with pork, fish cake, green onion and pickled ginger. With stewed pork ribs it's called soki soba.</td></tr>
    <tr><th scope="row">Goya champuru</th><td>A stir-fry of bitter melon with tofu, egg and pork or Spam. &ldquo;Champuru&rdquo; means &ldquo;mixed&rdquo;; tofu and fu (wheat gluten) versions are common too.</td></tr>
    <tr><th scope="row">Rafute</th><td>Pork belly simmered for hours in soy sauce, sugar and awamori until it's meltingly tender. Once a royal-court dish.</td></tr>
    <tr><th scope="row">Taco rice</th><td>Taco filling, lettuce, tomato and cheese on rice. Created in Okinawa from Mexican-American tacos, and now a local comfort food.</td></tr>
    <tr><th scope="row">Umibudo (sea grapes)</th><td>Small, salty, popping seaweed, eaten with a dipping sauce.</td></tr>
    <tr><th scope="row">Tebichi and mimiga</th><td>Braised pig's trotters and sliced pig's ear, both popular izakaya dishes.</td></tr>
    <tr><th scope="row">Okinawan tempura</th><td>Thick, fluffy batter, eaten as a snack rather than with a dipping sauce.</td></tr>
    <tr><th scope="row">Sata andagi</th><td>Dense, round Okinawan doughnuts.</td></tr>
    <tr><th scope="row">Beni imo</th><td>Purple sweet potato, in tarts, ice cream and sweets.</td></tr>
    <tr><th scope="row">Shikuwasa</th><td>A small, sour local citrus, drunk as juice or squeezed over food.</td></tr>
  </tbody>
</table></div>

<h2 id="drinks">Drinks</h2>
<p><strong>Awamori</strong> is Okinawa's own distilled spirit, made from long-grain rice with black koji mould and often aged in clay pots. It's strong, so drink it with water or on the rocks. <strong>Orion</strong> is the local beer. Chilli-infused awamori (<em>koregusu</em>) is the table condiment for Okinawa soba.</p>

<h2 id="where">Where to eat</h2>
<ul>
  <li><strong>Shokudo</strong> (local diners) for cheap set meals of soba and champuru.</li>
  <li><strong>Izakaya</strong> for rafute, tebichi, sea grapes and awamori in the evening.</li>
  <li><a href="/naha/#makishi"><strong>Makishi Public Market</strong></a> in Naha, where you buy seafood downstairs and have it cooked upstairs.</li>
  <li><strong>Motobu</strong> has a cluster of long-running soba shops; see our <a href="/north/motobu/">Motobu guide</a>.</li>
</ul>
<div class="book">
  <h3>Food tours and cooking classes</h3>
  <p><a href="https://www.getyourguide.com/s/?q=Okinawa%20food%20tour&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Food tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20food&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("What is Okinawa's most famous food?", "Okinawa soba and goya champuru are the dishes you'll find everywhere, followed by taco rice and rafute."),
    ("Is Okinawa soba made from buckwheat?", "No. Despite the name, it's made from wheat flour, more like a thick ramen or udon."),
    ("What is awamori?", "Okinawa's traditional distilled spirit, made from long-grain rice with black koji mould and often aged in clay pots."),
],
"sources": [
    ("japan-guide.com: Okinawa food guide", "https://www.japan-guide.com/e/e7128.html"),
    ("JNTO: Okinawa cuisine (official)", "https://www.japan.travel/en/ca/cuisine/okinawa/"),
    ("JETRO: Okinawa gourmet", "https://japan-food.jetro.go.jp/campaign2023/en/gourmet/okinawa"),
    ("OIST: Okinawan food", "https://groups.oist.jp/node/34227"),
],
"related": ["/naha/", "/north/motobu/", "/plan/okinawa-itinerary-5-days/"],
},

# --------------------------------------------------------------------- YANBARU
{
"path": "/north/yanbaru/",
"title": "Yanbaru National Park Guide: Okinawa's Northern Forest | Okinawa Island Guide",
"h1": "Yanbaru: Okinawa's northern forest",
"kicker": "Main island",
"description": "A guide to Yanbaru National Park, the UNESCO-listed subtropical forest of northern Okinawa: Hiji Falls, Cape Hedo, Daisekirinzan, the Okinawa rail and the Gesashi mangroves.",
"lead": "Yanbaru is the forested north of Okinawa's main island, a national park since 2016 and part of a UNESCO World Natural Heritage site since July 2021. It's home to rare wildlife found nowhere else, including the flightless Okinawa rail. The easiest highlights are the 1.5 km walk to Hiji Falls, the cliffs of Cape Hedo at the island's northern tip, and the rock trails of Daisekirinzan. A car is essential.",
"checked": "2026-11-28",
"facts": [
    ("Status", "National park (2016), UNESCO (2021)"),
    ("From Naha", "About 2.5 hours to Cape Hedo"),
    ("Easy walk", "Hiji Falls, about 1.5 km"),
    ("Car needed?", "Yes, or a guided tour"),
],
"body": """
<h2 id="about">About Yanbaru</h2>
<p>Yanbaru National Park covers the mountainous northern end of the main island, with some of Japan's largest evergreen broad-leaved forests, rugged cliffs, karst rock near Cape Hedo and a mangrove forest at Gesashi Bay. In 2021 it was inscribed by UNESCO together with Amami-Oshima, Tokunoshima and Iriomote for its biodiversity. Rare species include the Okinawa rail (<em>yanbaru kuina</em>), the Okinawa woodpecker and the Yanbaru long-armed scarab beetle.</p>

<h2 id="highlights">Highlights</h2>
<div class="table-wrap"><table>
  <caption>Main sights in Yanbaru</caption>
  <thead><tr><th scope="col">Sight</th><th scope="col">What to expect</th></tr></thead>
  <tbody>
    <tr><th scope="row">Hiji Falls</th><td>The main island's tallest waterfall (about 26 m), at the end of an easy, well-kept 1.5 km riverside path. There's a campsite and an entry fee.</td></tr>
    <tr><th scope="row">Cape Hedo</th><td>The northernmost point of the main island, with cliffs and sea views. On clear days you can see Yoron Island in Kagoshima Prefecture.</td></tr>
    <tr><th scope="row">Daisekirinzan</th><td>Karst rock formations with four walking trails and a lookout towards Cape Hedo. Paid entry.</td></tr>
    <tr><th scope="row">Okinawa Rail Ecology Center</th><td>The best place to learn about, and sometimes see, the rare flightless rail.</td></tr>
    <tr><th scope="row">Gesashi Bay</th><td>Mangrove forest on the east coast, explored by canoe or kayak tour.</td></tr>
    <tr><th scope="row">Mt Yonaha</th><td>The highest peak on the main island; walking with a guide is recommended.</td></tr>
  </tbody>
</table></div>

<h2 id="visiting">Visiting tips</h2>
<ul>
  <li><strong>Drive carefully.</strong> Okinawa rails and other wildlife are killed by cars every year. Keep to the speed limits on forest roads, and report injured rails.</li>
  <li><strong>Start early.</strong> Cape Hedo is about 2.5 hours from Naha Airport. Stay in Nago or Motobu to make it an easier day.</li>
  <li><strong>Wear proper shoes</strong> and bring water and insect repellent; trails can be muddy.</li>
  <li><strong>Consider a guide</strong> for night wildlife walks, mangrove kayaking or Mt Yonaha.</li>
</ul>
<div class="book">
  <h3>Yanbaru tours</h3>
  <p><!-- TP sub-ID oig-yanbaru-klook --><a href="https://klook.tpx.lu/G11ArYvV" {AFF}>Yanbaru tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Yanbaru&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p>Combine Yanbaru with <a href="/north/junglia/">Junglia</a>, the new theme park on its edge, or the <a href="/north/motobu/">Motobu Peninsula</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Yanbaru a World Heritage Site?", "Yes. Since July 2021 it has been part of the UNESCO World Natural Heritage site 'Amami-Oshima Island, Tokunoshima Island, Northern part of Okinawa Island, and Iriomote Island'."),
    ("How long is the walk to Hiji Falls?", "About 1.5 km each way on a well-maintained path."),
    ("Can you see the Okinawa rail?", "It's shy and rare. The Okinawa Rail Ecology Center is the best place to learn about it; drivers sometimes see one crossing forest roads."),
],
"sources": [
    ("Ministry of the Environment: Yambaru National Park highlights (official)", "https://www.env.go.jp/en/nature/nps/park/yambaru/guide/view.html"),
    ("JNTO National Parks: Yambaru", "https://www.japan.travel/national-parks/parks/yambaru/explore/"),
    ("nippon.com: Yanbaru, northern Okinawa's natural heritage", "https://nippon.com/en/guide-to-japan/gu900206"),
    ("Ministry of the Environment: Amami-Okinawa World Heritage (PDF)", "https://kyushu.env.go.jp/okinawa/amami-okinawa/en/plans/area/pdf/a-5-e.pdf"),
    ("Jeepe: Churaumi and Yanbaru guide (drive times)", "https://www.jeepe.jp/en/articles/okinawa-churaumi-yanbaru-guide-2157"),
],
"related": ["/north/junglia/", "/north/motobu/", "/plan/car-rental/"],
},

]
