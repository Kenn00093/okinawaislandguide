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
  <p><!-- AFFILIATE: GetYourGuide + Viator Shuri Castle / Naha tours (Okinawa sub-IDs) --><a href="https://www.getyourguide.com/s/?q=Shuri%20Castle&partner_id=FSCTQJQ&utm_medium=online_publisher" {AFF}>Shuri Castle tours on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Shuri%20Castle&pid=P00334768&medium=link" {AFF}>Shuri Castle tours on Viator</a></p>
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
<p>The aquarium's centrepiece is the Kuroshio Sea tank on the second floor, home to whale sharks, the world's largest fish, and manta rays. The aquarium sits on the coast inside Ocean Expo Park, so most people make a full day of it with the beach, the free dolphin and turtle areas outside, and nearby Kouri Island.</p>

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
  <p><!-- AFFILIATE: Klook, KKday, Tiqets Churaumi tickets (Okinawa sub-IDs) --><a href="https://www.klook.com/en-US/search/result/?query=churaumi" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://www.kkday.com/en/product/productlist?keyword=churaumi" {AFF}>on KKday</a> &middot; <a href="https://www.tiqets.com/en/search?q=churaumi" {AFF}>on Tiqets</a></p>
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
  <p><!-- AFFILIATE: Klook/KKday/GetYourGuide northern Okinawa day tours (Okinawa sub-IDs) --><a href="https://www.getyourguide.com/s/?q=Churaumi%20Aquarium&partner_id=FSCTQJQ&utm_medium=online_publisher" {AFF}>Churaumi day tours on GetYourGuide</a> &middot; <a href="https://www.kkday.com/en/product/productlist?keyword=okinawa%20churaumi%20tour" {AFF}>on KKday</a></p>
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
]
