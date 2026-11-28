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
  <li><strong>By bus:</strong> the Yanbaru Express Bus, the Okinawa Airport Shuttle and routes 111 and 117 run from Naha Airport. From the aquarium's bus stop it's about a 10-minute walk. Check each company's timetable before you travel.</li>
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
]
