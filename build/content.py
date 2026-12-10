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
from booking import booking_link, booking_url  # noqa: E402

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
<p class="see-also">Nearby: <a href="/things-to-do/awamori/">Zuisen awamori distillery</a> is a short walk away, and the castle is one of Okinawa's <a href="/things-to-do/ryukyu-castles/">UNESCO-listed gusuku</a>. Back in town, explore <a href="/naha/kokusai-dori/">Kokusai-dori</a> and <a href="/naha/makishi-market/">Makishi Market</a>, or try <a href="/things-to-do/karate/">karate</a> at the Karate Kaikan, the art's birthplace.</p>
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
<p class="see-also">Make a day of it: <a href="/north/kouri-island/">Kouri Island</a> is about 20 minutes away, <a href="/islands/minna/">Minna Island</a> is a 15-minute boat ride from Toguchi Port, and Motobu is famous for <a href="/things-to-do/okinawa-soba/">Okinawa soba</a>. Staying nearby? See <a href="/north/nago/">Nago</a>.</p>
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
  <p><!-- Discover Cars direct (data1=okinawaislandguide); QEEQ oig-car-qeeq; Klook oig-car-klook --><a href="https://www.discovercars.com/japan/naha/oka?a_aid=panamaexpatlife&amp;data1=okinawaislandguide" {AFF}>Compare Naha Airport cars on Discover Cars</a> &middot; <a href="https://qeeq.tpx.lu/ubjxveuH" {AFF}>on QEEQ</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Okinawa car rentals on Klook</a></p>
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
<p>Box jellyfish are a risk in summer, mainly June to September (see <a href="/plan/dangerous-sea-life/">staying safe</a>). Swim at beaches with jellyfish nets, and follow the lifeguards' flags and signs.</p>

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
<p class="see-also">Season by season: <a href="/plan/okinawa-in-spring/">spring</a>, <a href="/plan/rainy-season/">the rainy season</a>, <a href="/plan/okinawa-in-summer/">summer</a>, <a href="/plan/okinawa-in-autumn/">autumn</a> and <a href="/plan/okinawa-in-winter/">winter</a>.</p>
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
<p class="see-also">More beach guides: <a href="/central/blue-cave/">the Blue Cave</a>, <a href="/islands/zamami/">Zamami</a>, <a href="/islands/tokashiki/">Tokashiki</a>, <a href="/islands/yonaha-maehama/">Yonaha Maehama</a> and <a href="/islands/kabira-bay/">Kabira Bay</a>. Before you swim, read <a href="/plan/dangerous-sea-life/">box jellyfish and staying safe</a>.</p>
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
<p>From Hokkaido, Peach runs a direct flight from New Chitose (Sapporo) to Naha, about three and a half to four hours. See <a href="https://hokkaidovisitorguide.com/plan/new-chitose-airport/" rel="noopener" target="_blank">New Chitose Airport</a> on our sister site, Hokkaido Visitor Guide.</p>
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
<div class="book">
  <h3>Prefer to be met at the airport?</h3>
  <p>A pre-booked private transfer meets you in arrivals, handy with children, lots of luggage or a resort in the north. See the <a href="/plan/naha-airport/">Naha Airport guide</a>.</p>
  <p><a href="https://tpx.lu/lAsj8Poc" {AFF}>Welcome Pickups</a> &middot; <a href="https://kiwitaxi.tpx.lu/kXYNijvJ" {AFF}>Kiwitaxi</a> &middot; <a href="https://klook.tpx.lu/tZBUoYXt" {AFF}>Klook airport transfers</a></p>
</div>
<p>If you're renting a car, rental companies collect you from the airport by shuttle bus. See our <a href="/plan/car-rental/">car rental guide</a> for the wait times and the licence you'll need.</p>
<p class="see-also">Arriving from Asia? See <a href="/plan/okinawa-from-taiwan-korea-hong-kong/">Taiwan, Korea and Hong Kong</a>. Also check <a href="/plan/entry-requirements/">entry requirements</a>, the <a href="/plan/naha-airport/">Naha Airport guide</a> and, by sea, the <a href="/plan/naha-cruise-port/">cruise port</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you fly direct to Okinawa from the US, Canada or Europe?", "Not usually. Most travellers connect through Tokyo, Osaka, Seoul, Taipei or Hong Kong, then take a short flight to Naha."),
    ("How long is the flight from Tokyo to Okinawa?", "About 2 hours 30 minutes to Naha."),
    ("How do I get from Naha Airport to Kokusai-dori?", "Take the Yui Rail monorail to Kencho-mae Station (about 12 minutes), then walk about 5 minutes."),
    ("Is there a train on Okinawa?", "Only the Yui Rail monorail, which runs through Naha to Urasoe. Elsewhere you'll need buses, tours or a car."),
],
"sources": [("FlightConnections: Sapporo to Okinawa flights", "https://www.flightconnections.com/flights-from-cts-to-oka"), 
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
<p>More detail: <a href="/where-to-stay/naha/">where to stay in Naha</a>, <a href="/where-to-stay/ishigaki/">on Ishigaki</a> and <a href="/where-to-stay/miyako/">on Miyako</a>.</p>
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
{BOOKING}
<p class="see-also">Planning a special trip? See <a href="/plan/okinawa-honeymoon/">an Okinawa honeymoon</a> and <a href="/plan/okinawa-with-kids/">Okinawa with kids</a>. Arriving late or leaving early? See <a href="/plan/naha-layover/">a layover in Naha</a> and <a href="/plan/luggage-storage/">luggage storage</a>.</p>
""".replace("{AFF}", AFF).replace("{BOOKING}", '<p class="book">Compare hotels on Booking.com by area: ' + booking_link("Naha, Okinawa", "Naha") + ", " + booking_link("Chatan, Okinawa", "Chatan") + ", " + booking_link("Onna, Okinawa", "Onna") + ", " + booking_link("Nago, Okinawa", "Nago") + " and " + booking_link("Motobu, Okinawa", "Motobu") + ". Each listing shows recent guest reviews, parking and the cancellation terms before you book.</p>"),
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
<p class="see-also">More detail: <a href="/plan/buses/">buses</a>, <a href="/plan/driving-in-okinawa/">driving</a>, <a href="/plan/okinawa-without-a-car/">Okinawa without a car</a> and <a href="/islands/island-hopping/">island hopping</a>.</p>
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
<div class="book">
  <h3>Monthly travel health insurance</h3>
  <p>Genki Traveler is travel health insurance sold as a monthly subscription for people up to 69, covering up to 12 months. You can cancel after the first month, so it suits both a short holiday and a longer stay in Japan.</p>
  <p><a href="https://genki.world/products/traveler?with=panamaexpatlife" {AFF}>Genki Traveler</a></p>
</div>
<div class="book">
  <h3>Flight disruption cover</h3>
  <p>If you fly several times a year, an annual AirHelp membership pays set amounts for covered flight disruptions and lowers or removes AirHelp's fee on airline compensation claims; some plans add Fast Track and airport lounge access. Most plans don't include medical cover, so treat it as an extra, not a replacement for travel insurance.</p>
  <p><a href="https://airhelp.tpx.lu/yQipetBm" {AFF}>AirHelp+ and TravelPass memberships</a></p>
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
<p class="see-also">In-depth guides: <a href="/naha/kokusai-dori/">Kokusai-dori</a>, <a href="/naha/makishi-market/">Makishi Public Market</a>, <a href="/naha/nightlife/">Naha nightlife</a>, <a href="/where-to-stay/naha/">where to stay in Naha</a> and <a href="/plan/naha-cruise-port/">the cruise port</a>.</p>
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
<p class="see-also">More on Ishigaki: <a href="/islands/kabira-bay/">Kabira Bay</a>, <a href="/islands/ishigaki-itinerary-3-days/">a 3-day itinerary</a>, <a href="/where-to-stay/ishigaki/">where to stay</a>, the <a href="/islands/small-yaeyama-islands/">smaller Yaeyama islands</a> and the <a href="/plan/okinawa-from-taiwan-korea-hong-kong/">ferry from Taiwan</a>.</p>
<p class="book">Staying over? Compare hotels on Ishigaki on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Ishigaki, Okinawa")).replace("{AFF}", AFF),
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
<p class="see-also">More on Miyako: <a href="/islands/yonaha-maehama/">Yonaha Maehama</a>, <a href="/islands/kurima-and-ikema/">Kurima and Ikema</a>, <a href="/islands/irabu-and-shimoji/">Irabu and Shimoji</a>, <a href="/islands/miyako-itinerary-3-days/">a 3-day itinerary</a> and <a href="/where-to-stay/miyako/">where to stay</a>.</p>
<p class="book">Staying over? Compare hotels on Miyako on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Miyakojima, Okinawa")).replace("{AFF}", AFF),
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
<p class="see-also">Planning? Read <a href="/plan/is-okinawa-worth-visiting/">is Okinawa worth visiting?</a>, the <a href="/plan/packing-list/">packing list</a> and <a href="/plan/okinawa-without-a-car/">Okinawa without a car</a>.</p>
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
"lead": "Chatan is a seaside town about 30 minutes' drive north of Naha, best known for Mihama American Village, a shopping and dining area modelled on the American West Coast. It has two beaches in walking distance and some of the best sunset views on the island. It's an easy half-day trip from Naha and a good base if you want evenings out without driving.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 30 min by car"),
    ("Main sight", "Mihama American Village"),
    ("Beaches", "Sunset Beach, Araha Beach"),
    ("Best time", "Late afternoon to evening"),
],
"body": """
<h2 id="american-village">Mihama American Village</h2>
<p>American Village is a resort-style area of shops, restaurants, a cinema, hotels and a hot spring, anchored by the Depot Island clock tower (the old Ferris wheel has been taken down). See our <a href="/central/american-village/">American Village guide</a>. The busiest part is Depot Island, five connected buildings (Depot A to E) full of clothing stores, cafes and photo spots. Its seaside boardwalk is the place to be at sunset. Restaurants cover everything from Okinawan food to Indian, Thai and Italian.</p>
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
<p class="see-also">See our full <a href="/central/american-village/">American Village guide</a>, and nearby <a href="/central/ginowan/">Ginowan</a>.</p>
<p class="book">Staying over? Compare hotels in Chatan on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Chatan, Okinawa")).replace("{AFF}", AFF),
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
<p class="book">Staying over? Compare hotels in Motobu on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Motobu, Okinawa")).replace("{AFF}", AFF),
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
<p class="see-also">Island guides: <a href="/islands/zamami/">Zamami</a> and <a href="/islands/tokashiki/">Tokashiki</a>. Combining several islands? See <a href="/islands/island-hopping/">island hopping</a>.</p>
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
<p class="see-also">More food: <a href="/things-to-do/okinawa-soba/">Okinawa soba shops</a>, <a href="/naha/makishi-market/">Makishi Market</a>, <a href="/naha/nightlife/">izakaya in Naha</a> and <a href="/things-to-do/awamori/">awamori</a>. Curious about the island's longevity story? See <a href="/things-to-do/okinawan-diet-and-longevity/">the Okinawan diet</a>.</p>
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
<p class="see-also">Get active: <a href="/things-to-do/hiking-and-waterfalls/">hiking and Hiji Falls</a> and <a href="/things-to-do/kayaking-and-sup/">mangrove kayaking</a>.</p>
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

# ------------------------------------------------------------ WHALE WATCHING
{
"path": "/things-to-do/whale-watching/",
"title": "Whale Watching in Okinawa 2027: Season, Tours and Prices | Okinawa Island Guide",
"h1": "Whale watching in Okinawa",
"kicker": "Things to do",
"description": "When and where to see humpback whales in Okinawa: the December to April season, tours from Naha, Chatan and Motobu, Zamami's whale-watching association, prices and tips.",
"lead": "Humpback whales come to the warm waters around Okinawa's Kerama Islands from December to April to breed and raise their calves, and the peak is February to March. You can join a tour from Naha, Chatan or Motobu on the main island, or base yourself on Zamami, where the village whale-watching association runs trips at a standard price of &yen;6,600 for adults. Many operators offer a refund or a free retry if you don't see a whale during the peak weeks.",
"checked": "2026-11-28",
"facts": [
    ("Season", "Late December to early April"),
    ("Peak", "February to mid-March"),
    ("Where", "Kerama Islands, off Naha and Motobu"),
    ("Zamami tour", "&yen;6,600 adults, &yen;3,300 children"),
],
"body": """
<h2 id="season">When to go</h2>
<p>Humpback whales arrive in Okinawan waters around December and stay until about April. Zamami's whale-watching season runs from late December to early April. Sightings are most reliable from February to mid-March, which is when many tour companies offer a sighting guarantee (a refund or a free second trip if you don't see a whale).</p>

<h2 id="where">Where to go from</h2>
<div class="table-wrap"><table>
  <caption>Whale-watching departure points</caption>
  <thead><tr><th scope="col">Departure</th><th scope="col">Good for</th><th scope="col">Notes</th></tr></thead>
  <tbody>
    <tr><th scope="row">Naha</th><td>The easiest option; many tours include hotel pick-up</td><td>Usually about 3 hours; several sailings a day</td></tr>
    <tr><th scope="row">Chatan</th><td>Staying in central Okinawa or Chatan</td><td>English-language tours leave from Hamagawa fishing port</td></tr>
    <tr><th scope="row">Motobu</th><td>Staying in the north, near Churaumi</td><td>Whales seen near Ie Island; fewer boats</td></tr>
    <tr><th scope="row">Zamami (Kerama Islands)</th><td>The closest to the whales</td><td>About 2-hour trips run by local shops; standard price &yen;6,600 adults</td></tr>
  </tbody>
</table></div>
<p>If you go to Zamami, take the morning express boat from Tomari Port in Naha (see our <a href="/islands/kerama/">Kerama Islands guide</a>), join a trip, and return on an afternoon boat, or stay the night.</p>
<div class="book">
  <h3>Book a whale-watching tour</h3>
  <p>Tours sell out on weekends in February. Book early and choose one with a sighting guarantee.</p>
  <p><!-- TP oig-whales-* --><a href="https://klook.tpx.lu/LXPNdYeP" {AFF}>Whale watching on Klook</a> &middot; <a href="https://kkday.tpx.lu/gHVBjNXB" {AFF}>on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20whale%20watching&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="tips">Tips</h2>
<ul>
  <li><strong>Seasickness:</strong> winter seas can be rough. Take medication beforehand if you're prone to it, and choose a larger boat if offered.</li>
  <li><strong>Dress warmly:</strong> it's windy at sea in winter, even when it's mild on land. Bring a jacket and something waterproof.</li>
  <li><strong>Weather:</strong> trips are cancelled in strong winds, so don't leave it to your last day.</li>
  <li><strong>Morning or afternoon:</strong> both work; whales are there all day, and operators share sightings by radio.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("When is whale watching season in Okinawa?", "From late December to early April, with the best chances from February to mid-March."),
    ("How much does whale watching cost in Okinawa?", "The Zamami whale-watching association's standard price is &yen;6,600 for adults and &yen;3,300 for children. Tours from Naha vary by operator."),
    ("Is whale watching in Okinawa guaranteed?", "Not always, but many operators offer a refund or free retry if you don't see a whale during the peak weeks."),
],
"sources": [
    ("Navitime: Zamami Island Whale Watching Association", "https://japantravel.navitime.com/en/area/jp/spot/02301-1300682/"),
    ("Kerama Kayak Center: Zamami whale-watching tours", "https://keramakayak-drifter-okinawa.book.ntmg.com/products/eb931590-c75d-5c85-83e3-eefbbf28afc8?lng=en-US"),
    ("Klook: Okinawa whale watching from Naha, Chatan and Motobu", "https://www.klook.com/activity/132053-okinawa-whale-watching-tour-from-naha/"),
    ("Expedia: whale-watching tour from Naha or Chatan", "https://www.expedia.com/es/things-to-do/null.a571162.detalles-actividades"),
],
"related": ["/islands/kerama/", "/plan/okinawa-in-winter/", "/plan/best-time-to-visit/"],
},

# ------------------------------------------------------------ CHERRY BLOSSOMS
{
"path": "/things-to-do/cherry-blossoms/",
"title": "Okinawa Cherry Blossoms 2027: When and Where to See Them | Okinawa Island Guide",
"h1": "Cherry blossoms in Okinawa",
"kicker": "Things to do",
"description": "Okinawa has Japan's earliest cherry blossoms, blooming from mid-January to early February. The best spots (Yaedake, Nago Castle Park, Nakijin Castle) and the 2027 festival dates.",
"lead": "Okinawa's cherry blossoms bloom earlier than anywhere else in Japan, from mid-to-late January into early February. The local variety, kanhizakura, has deep pink, bell-shaped flowers rather than the pale blossoms of mainland Japan. The three best-known spots are all on or near the Motobu Peninsula: Mount Yaedake, Nago Castle Park and the Nakijin Castle ruins. For 2027, the Nago festival is on 30 and 31 January and the Nakijin Castle festival runs from 30 January to 7 February.",
"checked": "2026-11-28",
"facts": [
    ("Bloom", "Mid-January to early February"),
    ("Variety", "Kanhizakura (deep pink)"),
    ("Best spots", "Yaedake, Nago Castle Park, Nakijin"),
    ("2027 festivals", "Nago 30&ndash;31 Jan; Nakijin 30 Jan&ndash;7 Feb"),
],
"body": """
<h2 id="when">When they bloom</h2>
<p>Kanhizakura bloom from the north of the island southwards, starting in January. Most festivals fall in the last weeks of January and the first week of February, which is the safest time to plan around.</p>

<h2 id="spots">The best spots</h2>
<div class="table-wrap"><table>
  <caption>Cherry blossom spots in northern Okinawa</caption>
  <thead><tr><th scope="col">Spot</th><th scope="col">Why go</th><th scope="col">2027 festival</th></tr></thead>
  <tbody>
    <tr><th scope="row">Mount Yaedake (Motobu)</th><td>About 7,000 trees line a road of over 4 km up the mountain; billed as Japan's earliest cherry blossom festival</td><td>Usually late January to early February; 2027 dates not yet announced</td></tr>
    <tr><th scope="row">Nago Castle Park (Nago)</th><td>About 2,000 trees on the hillside above Nago Bay; one of Japan's &ldquo;100 best&rdquo; cherry blossom spots</td><td>30&ndash;31 January 2027</td></tr>
    <tr><th scope="row">Nakijin Castle ruins (Nakijin)</th><td>Blossoms against UNESCO-listed castle walls, lit up in the evening</td><td>30 January&ndash;7 February 2027</td></tr>
  </tbody>
</table></div>
<p>Nakijin Castle charges admission; Yaedake and Nago Castle Park are free. Yaedake is about 25 minutes by car from central Nago.</p>

<h2 id="getting-there">Getting there</h2>
<p>All three are about 2 hours' drive from Naha, so a <a href="/plan/car-rental/">rental car</a> makes it easy to see them in a day. Without a car, Yaedake has a free festival shuttle and Nakijin Castle is on the Yanbaru Express bus route. Festival car parks fill up, so arrive early or late in the day.</p>
<p>Combine the blossoms with <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a>, the <a href="/north/motobu/">Motobu Peninsula</a> or a <a href="/things-to-do/whale-watching/">whale-watching trip</a>, which is in season at the same time.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("When do cherry blossoms bloom in Okinawa?", "From mid-to-late January to early February, the earliest in Japan."),
    ("Where is the best place to see cherry blossoms in Okinawa?", "Mount Yaedake in Motobu, Nago Castle Park and the Nakijin Castle ruins, all in the north of the main island."),
    ("Are Okinawa's cherry blossoms different?", "Yes. The local kanhizakura have deep pink, bell-shaped flowers that hang downwards."),
],
"sources": [
    ("Watabi: Okinawa sakura 2027 (festival dates)", "https://watabi.org/en/articles/okinawa-sakura-2027"),
    ("Government of Japan: Ryukyu kanhizakura and the Yaedake festival", "https://gov-online.go.jp/eng/publicity/book/hlj/html/202404/202404_06_en.html"),
    ("Japan Experience: cherry blossoms in Okinawa", "https://www.japan-experience.com/all-about-japan/okinawa/attractions-excursions/cherry-blossoms-in-okinawa"),
    ("JAL Japan Travel: Motobu Yaedake festival", "https://jal.japantravel.com/okinawa/motobu-yaedake-cherry-blossom-festival-2027/69484"),
],
"related": ["/north/motobu/", "/plan/okinawa-in-winter/", "/things-to-do/whale-watching/"],
},

# ------------------------------------------------------------ WINTER
{
"path": "/plan/okinawa-in-winter/",
"title": "Okinawa in Winter (December to February): Weather and What to Do | Okinawa Island Guide",
"h1": "Okinawa in winter",
"kicker": "Plan your trip",
"description": "What Okinawa is like from December to February: weather, sea temperature, whale watching, cherry blossoms, what's open and what to pack.",
"lead": "Okinawa's winter is mild: daytime highs are around 19 to 21&deg;C from December to February, with lows of about 13 to 15&deg;C. It's often cloudy and windy, so it's not beach weather for most people, but it's one of the best times for sightseeing, with fewer crowds and lower prices. Winter is also the season for humpback whale watching and Japan's earliest cherry blossoms.",
"checked": "2026-11-28",
"facts": [
    ("Daytime highs", "About 19&ndash;21&deg;C"),
    ("Sea", "About 22&ndash;24&deg;C"),
    ("Highlights", "Whales, cherry blossoms"),
    ("Pack", "Light jacket, layers"),
],
"body": """
<h2 id="weather">Winter weather in Naha</h2>
<div class="table-wrap"><table>
  <caption>Average winter weather in Naha</caption>
  <thead><tr><th scope="col">Month</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Sea</th><th scope="col">Rain</th><th scope="col">Sun per day</th></tr></thead>
  <tbody>
    <tr><th scope="row">December</th><td>21&deg;C</td><td>15&deg;C</td><td>24&deg;C</td><td>116 mm</td><td>4 h</td></tr>
    <tr><th scope="row">January</th><td>19&deg;C</td><td>13&deg;C</td><td>22&deg;C</td><td>120 mm</td><td>3 h</td></tr>
    <tr><th scope="row">February</th><td>19&deg;C</td><td>14&deg;C</td><td>22&deg;C</td><td>117 mm</td><td>3 h</td></tr>
  </tbody>
</table></div>
<p>Expect grey skies and a cool wind off the sea on many days, with sunny breaks. Rain usually comes as drizzle or showers rather than downpours.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong><a href="/things-to-do/whale-watching/">Whale watching</a></strong> from late December to early April, best in February and March.</li>
  <li><strong><a href="/things-to-do/cherry-blossoms/">Cherry blossoms</a></strong> from mid-January to early February in the north.</li>
  <li><strong>Sightseeing without the heat:</strong> <a href="/naha/shuri-castle/">Shuri Castle</a>, the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a>, <a href="/north/yanbaru/">Yanbaru</a> hikes and castle ruins are far more comfortable than in summer.</li>
  <li><strong>Indoor favourites:</strong> <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a> and <a href="/south/okinawa-world/">Okinawa World's cave</a>.</li>
  <li><strong>Diving</strong> continues all year; most divers wear thicker wetsuits in winter.</li>
</ul>

<p>Want real snow as well? At the other end of Japan, Hokkaido has its ski season and the Sapporo Snow Festival at the same time, and Peach flies direct between Naha and New Chitose (Sapporo) in about three and a half to four hours. See our sister site's guides to <a href="https://hokkaidovisitorguide.com/ski/best-ski-resorts-hokkaido/" rel="noopener" target="_blank">Hokkaido's best ski resorts</a> and <a href="https://hokkaidovisitorguide.com/plan/hokkaido-winter-itinerary/" rel="noopener" target="_blank">a 7-day Hokkaido winter trip</a>.</p>

<h2 id="beaches">Can you swim in winter?</h2>
<p>The sea is around 22&deg;C, warmer than the air on some days, but most beaches don't have lifeguards or nets outside the season, which generally runs from spring to October. Hotel pools (some heated) and snorkel tours are the easier options.</p>

<h2 id="pack">What to pack</h2>
<ul>
  <li>A light jacket or fleece and a windproof layer, especially for boat trips</li>
  <li>Long trousers and short-sleeved tops for layering</li>
  <li>A small umbrella</li>
</ul>
<p>Prices rise again over New Year, so book flights and hotels early if you're travelling then.</p>
<p class="see-also">Also see <a href="/plan/okinawa-in-autumn/">autumn</a>, <a href="/plan/okinawa-in-spring/">spring</a> and <a href="/things-to-do/golf/">golf</a>, which is best in the cooler months.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa warm in winter?", "Mild rather than warm: daytime highs of about 19 to 21&deg;C, often cloudy and windy."),
    ("Can you go to the beach in Okinawa in December?", "You can walk on the beaches, but most aren't staffed for swimming outside the season. Most visitors swim in hotel pools instead."),
    ("Is winter a good time to visit Okinawa?", "Yes, for sightseeing, whale watching and cherry blossoms, with fewer crowds and lower prices than summer."),
],
"sources": [("FlightConnections: Sapporo to Okinawa flights", "https://www.flightconnections.com/flights-from-cts-to-oka"), 
    ("weather2travel: Naha monthly climate", "https://www.weather2travel.com/climate-guides/japan/naha.php"),
    ("Japan Meteorological Agency: climate of Okinawa", "https://www.data.jma.go.jp/gmd/cpd/longfcst/en/tourist/file/Okinawa.html"),
    ("Navitime: Zamami Whale Watching Association", "https://japantravel.navitime.com/en/area/jp/spot/02301-1300682/"),
],
"related": ["/plan/okinawa-weather-by-month/", "/things-to-do/whale-watching/", "/things-to-do/cherry-blossoms/"],
},

# ------------------------------------------------------------ SNORKELLING & DIVING
{
"path": "/things-to-do/snorkelling-and-diving/",
"title": "Snorkelling and Diving in Okinawa: Blue Cave, Kerama and Beginner Dives | Okinawa Island Guide",
"h1": "Snorkelling and diving in Okinawa",
"kicker": "Things to do",
"description": "Where to snorkel and dive in Okinawa: the Blue Cave at Cape Maeda, the Kerama Islands, Ishigaki and Miyako, plus how beginner (no-licence) dives work and how to choose a tour.",
"lead": "Okinawa is one of Japan's best places to snorkel and dive, and you don't need experience or a licence to try either. The most popular trip is the Blue Cave at Cape Maeda in Onna, about an hour from Naha, where light glows blue inside a sea cave. For the clearest water and the best chance of turtles, head to the Kerama Islands. Guided snorkel tours to the Blue Cave cost from around &yen;7,700 with pick-up from Naha.",
"checked": "2026-11-28",
"facts": [
    ("Most popular", "Blue Cave, Cape Maeda (Onna)"),
    ("Clearest water", "Kerama Islands"),
    ("Licence needed?", "No, for snorkel tours and trial dives"),
    ("Season", "All year (best Apr&ndash;Oct)"),
],
"body": """
<h2 id="blue-cave">The Blue Cave (Cape Maeda)</h2>
<p>The Blue Cave is a sea cave at Cape Maeda in Onna, about 40 to 50 minutes' drive from Naha Airport. Sunlight bounces off the white sand floor and lights the water inside a vivid blue. Tours reach it either from the shore at Cape Maeda (a walk down steps and a short swim) or by boat, which is easier for weaker swimmers and when the sea is rough.</p>
<ul>
  <li><strong>Go early:</strong> the 7 am tours usually have clearer water and fewer people.</li>
  <li><strong>Parking</strong> at Cape Maeda is small and fills quickly in peak season; tours with pick-up avoid this.</li>
  <li><strong>Showers</strong> at Cape Maeda are coin-operated.</li>
</ul>

<h2 id="where">Other places to snorkel and dive</h2>
<div class="table-wrap"><table>
  <caption>Okinawa's top underwater spots</caption>
  <thead><tr><th scope="col">Area</th><th scope="col">Highlights</th><th scope="col">Guide</th></tr></thead>
  <tbody>
    <tr><th scope="row">Kerama Islands</th><td>Very clear water, coral, sea turtles</td><td><a href="/islands/kerama/">Kerama Islands</a></td></tr>
    <tr><th scope="row">Ishigaki</th><td>Manta rays, Shiraho blue coral reef</td><td><a href="/islands/ishigaki/">Ishigaki</a></td></tr>
    <tr><th scope="row">Miyako</th><td>Snorkelling close to shore at Yoshino Beach; caves for divers</td><td><a href="/islands/miyako/">Miyako</a></td></tr>
    <tr><th scope="row">Onna coast</th><td>Blue Cave, reef dives for beginners</td><td><a href="/central/onna/">Onna and Cape Manzamo</a></td></tr>
  </tbody>
</table></div>

<h2 id="beginners">Trying diving without a licence</h2>
<p>An introductory (&ldquo;experience&rdquo;) dive lets you scuba dive without a certificate, under an instructor's close supervision. Most include a short briefing, all equipment and photos. You'll need to fill in a medical form; some conditions mean a doctor must sign it, and you shouldn't fly within the next day after diving.</p>

<h2 id="choose">Choosing a tour</h2>
<ul>
  <li>Small groups and a stated maximum per guide</li>
  <li>Boat entry if you're not a confident swimmer</li>
  <li>Wetsuit, mask and photos included</li>
  <li>A clear cancellation policy for bad weather</li>
</ul>
<div class="book">
  <h3>Book a snorkel or dive tour</h3>
  <p><!-- TP oig-snorkel/diving-* --><a href="https://klook.tpx.lu/qSckODoc" {AFF}>Snorkel tours on Klook</a> &middot; <a href="https://klook.tpx.lu/tBYD2i19" {AFF}>Diving on Klook</a> &middot; <a href="https://kkday.tpx.lu/qJJ6zPvL" {AFF}>Diving on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20Blue%20Cave&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Blue Cave on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20snorkeling&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p>Box jellyfish are a summer risk; see our <a href="/things-to-do/beaches/#safety">beach safety tips</a>.</p>
<p class="see-also">Related: <a href="/central/blue-cave/">the Blue Cave</a>, <a href="/islands/zamami/">Zamami</a>, <a href="/plan/dangerous-sea-life/">staying safe in the water</a> and <a href="/things-to-do/kayaking-and-sup/">kayaking and SUP</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do I need a licence to dive in Okinawa?", "Not for an introductory dive with an instructor. You need a certificate to join regular fun dives."),
    ("How do you get to the Blue Cave?", "Join a tour from Cape Maeda in Onna, about an hour north of Naha; tours enter from the shore or by boat."),
    ("Can you snorkel in Okinawa in winter?", "Yes, tours run all year, though most people wear a thicker wetsuit from December to March."),
],
"sources": [
    ("Veltra: Blue Cave snorkelling from Cape Maeda", "https://www.veltra.com/en/a_8y6dsa65n9ww-blue-cave-snorkeling-adventure-from-cape-maeda-beach-entry"),
    ("Veltra: Blue Cave snorkelling with Naha pick-up (price)", "https://www.veltra.com/en/a_q7wtfabjcwac-blue-cave-snorkeling"),
    ("KKday: Blue Cave introductory diving (access and parking)", "https://www.kkday.com/en/product/604858"),
    ("japan-guide.com: Okinawa Honto snorkelling spots", "https://www.japan-guide.com/e/e7119.html"),
    ("Visit Okinawa Japan: Ishigaki Island (official)", "https://visitokinawajapan.com/?p=1720"),
],
"related": ["/things-to-do/beaches/", "/islands/kerama/", "/central/onna/"],
},

# ------------------------------------------------------------ DAY TRIPS
{
"path": "/plan/day-trips-from-naha/",
"title": "Best Day Trips from Naha, Okinawa (With or Without a Car) | Okinawa Island Guide",
"h1": "Day trips from Naha",
"kicker": "Plan your trip",
"description": "The best day trips from Naha: Churaumi Aquarium and the north, the Kerama Islands by boat, the Blue Cave, the southern peace memorials and Okinawa World, Chatan, and whale watching in winter.",
"lead": "Naha makes a good base even without a car, because most of Okinawa's highlights work as day trips. The most popular is a bus tour north to Churaumi Aquarium, Cape Manzamo and Kouri Island. For sea and sand, take the express boat to the Kerama Islands. The south, with the peace memorials and Okinawa World, is closer and works well by car or tour.",
"checked": "2026-11-28",
"facts": [
    ("Most popular", "Churaumi and the north (tour)"),
    ("Best island trip", "Kerama Islands by boat"),
    ("Closest", "Chatan, the south"),
    ("Winter extra", "Whale watching"),
],
"body": """
<h2 id="list">Day trips at a glance</h2>
<div class="table-wrap"><table>
  <caption>Day trips from Naha</caption>
  <thead><tr><th scope="col">Trip</th><th scope="col">Time each way</th><th scope="col">Without a car</th><th scope="col">Guide</th></tr></thead>
  <tbody>
    <tr><th scope="row">Churaumi Aquarium, Cape Manzamo, Kouri Island</th><td>About 2 h</td><td>Bus tour (easiest) or express bus</td><td><a href="/north/motobu/">Motobu</a></td></tr>
    <tr><th scope="row">Kerama Islands</th><td>40 min to 1 h 10 min by express boat</td><td>Yes, boat from Tomari Port</td><td><a href="/islands/kerama/">Kerama</a></td></tr>
    <tr><th scope="row">Blue Cave snorkelling (Onna)</th><td>About 1 h</td><td>Tours with Naha pick-up</td><td><a href="/things-to-do/snorkelling-and-diving/">Snorkelling</a></td></tr>
    <tr><th scope="row">Peace memorials (south)</th><td>About 30 to 45 min</td><td>Possible by bus, easier by car</td><td><a href="/south/battle-of-okinawa-peace-memorials/">Memorials</a></td></tr>
    <tr><th scope="row">Okinawa World and Gyokusendo Cave</th><td>About 30 to 40 min</td><td>Bus or tour</td><td><a href="/south/okinawa-world/">Okinawa World</a></td></tr>
    <tr><th scope="row">Chatan and American Village</th><td>About 30 min</td><td>Local bus along Route 58</td><td><a href="/central/chatan/">Chatan</a></td></tr>
    <tr><th scope="row">Whale watching (Dec&ndash;Apr)</th><td>Leaves from Naha</td><td>Yes, many include pick-up</td><td><a href="/things-to-do/whale-watching/">Whale watching</a></td></tr>
  </tbody>
</table></div>

<h2 id="north">The north by bus tour</h2>
<p>Northern day tours are the simplest way to see Churaumi Aquarium without driving. Most combine it with Cape Manzamo, Kouri Island, the Bise fukugi lanes or Nakijin Castle, and return to Naha in the evening (about 10 hours). Check whether aquarium tickets are included.</p>

<h2 id="islands">The Kerama Islands</h2>
<p>An early express boat gets you to Zamami or Aka in about an hour, with time for a beach and snorkelling before the afternoon boat back. Book ahead in summer and watch the weather.</p>

<h2 id="south">The south</h2>
<p>Pair the Himeyuri Peace Museum and Peace Memorial Park with Okinawa World and its cave, all within about an hour of Naha. A car makes this easy; tours also run.</p>
<div class="book">
  <h3>Day tours from Naha</h3>
  <p><!-- TP oig-daytrips-klook --><a href="https://klook.tpx.lu/F8BKF7M2" {AFF}>Day tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>Churaumi tours on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20day%20trip&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20day%20trip&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p class="see-also">Also from Naha: <a href="/islands/tokashiki/">Tokashiki</a> by fast boat, <a href="/south/senagajima/">Senagajima</a> and <a href="/south/ryukyu-glass-village/">Ryukyu Glass Village</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the best day trip from Naha?", "A tour to Churaumi Aquarium and the north is the most popular; for beaches, the Kerama Islands by boat."),
    ("Can you see Okinawa without a car?", "Yes, by basing yourself in Naha and using day tours, buses and the boats to the Kerama Islands."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Trip.com: northern Okinawa day tour (duration)", "https://sg.trip.com/things-to-do/detail/104433128/"),
    ("Tokyo Weekender: Okinawa World", "https://www.tokyoweekender.com/location/okinawa-world/"),
],
"related": ["/plan/getting-around/", "/plan/okinawa-itinerary-5-days/", "/naha/"],
},

# ------------------------------------------------------------ ISLAND COMPARISON
{
"path": "/islands/which-okinawa-island/",
"title": "Okinawa Main Island vs Ishigaki vs Miyako: Which Island Should You Choose? | Okinawa Island Guide",
"h1": "Which Okinawa island should you visit?",
"kicker": "Islands",
"description": "Okinawa's main island, Ishigaki, Miyako and the Kerama Islands compared: getting there, beaches, sights, getting around and who each suits best.",
"lead": "Choose Okinawa's main island for the widest mix of history, food, sights and easy flights, especially on a first trip. Choose Miyako for the best beaches and a relaxed, drive-yourself holiday. Choose Ishigaki for island-hopping to Taketomi and Iriomote and for diving. The Kerama Islands are a short boat ride from Naha and can be added to a main-island trip.",
"checked": "2026-11-28",
"facts": [
    ("First trip", "Main island (plus Kerama)"),
    ("Best beaches", "Miyako"),
    ("Island-hopping", "Ishigaki"),
    ("No car", "Main island (Naha base)"),
],
"body": """
<h2 id="compare">Side by side</h2>
<div class="table-wrap"><table>
  <caption>Okinawa's main destinations compared</caption>
  <thead><tr><th scope="col"></th><th scope="col">Main island</th><th scope="col">Miyako</th><th scope="col">Ishigaki</th><th scope="col">Kerama Islands</th></tr></thead>
  <tbody>
    <tr><th scope="row">From Naha</th><td>&ndash;</td><td>45&ndash;50 min flight</td><td>About 1 h flight</td><td>40 min&ndash;2 h by boat</td></tr>
    <tr><th scope="row">Direct from Tokyo</th><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr>
    <tr><th scope="row">Beaches</th><td>Good, best in the north and on nearby islands</td><td>Excellent (Yonaha Maehama)</td><td>Very good; Kabira Bay is no-swim</td><td>Excellent (Furuzamami)</td></tr>
    <tr><th scope="row">Sights and culture</th><td>Most: Shuri Castle, aquarium, memorials, Junglia</td><td>Bridges, capes</td><td>Taketomi village, Iriomote jungle</td><td>Viewpoints, whales in winter</td></tr>
    <tr><th scope="row">Without a car</th><td>Easy in Naha; tours elsewhere</td><td>Hard</td><td>Possible with tours and ferries</td><td>Easy on foot and by bus</td></tr>
    <tr><th scope="row">Best for</th><td>First-timers, families, history</td><td>Beach holidays, couples</td><td>Island-hopping, diving, nature</td><td>Day trips, snorkelling</td></tr>
  </tbody>
</table></div>

<h2 id="main">Choose the main island if&hellip;</h2>
<p>it's your first visit, you have less than a week, or you want variety: Naha's food and markets, <a href="/naha/shuri-castle/">Shuri Castle</a>, <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a>, the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a> and beaches. It also has the most flights and the most hotels at every price.</p>

<h2 id="miyako">Choose Miyako if&hellip;</h2>
<p>beaches are the point of your trip. <a href="/islands/miyako/">Miyako</a> has some of Japan's clearest water and long white beaches, linked by bridges to smaller islands. You'll need a rental car.</p>

<h2 id="ishigaki">Choose Ishigaki if&hellip;</h2>
<p>you want to hop between islands: <a href="/islands/ishigaki/">Ishigaki</a> is the hub for fast ferries to <a href="/islands/taketomi/">Taketomi</a> and <a href="/islands/iriomote/">Iriomote</a>, and it's known for diving with manta rays.</p>

<h2 id="combine">Combining islands</h2>
<p>With a week or more, many people spend three or four nights on the main island (including a <a href="/islands/kerama/">Kerama</a> day trip) and the rest on Miyako or Ishigaki. Miyako and Ishigaki are about 30 minutes apart by air, so you can visit both on a longer trip.</p>
<p class="see-also">Comparing destinations? See <a href="/plan/okinawa-vs-hawaii/">Okinawa vs Hawaii</a>, <a href="/plan/okinawa-vs-bali/">vs Bali</a> and <a href="/plan/okinawa-vs-mainland-japan/">vs mainland Japan</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Ishigaki or Miyako better?", "Miyako for beaches and a relaxed drive-around holiday; Ishigaki for island-hopping, diving and jungle on Iriomote."),
    ("Which Okinawa island is best for a first trip?", "The main island, for its mix of sights, food, history and easy access, ideally with a day trip to the Kerama Islands."),
    ("Can you visit Miyako and Ishigaki on the same trip?", "Yes, they're about 30 minutes apart by air."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("japan-guide.com: Miyako Island (flight times)", "https://www.japan-guide.com/e/e7300.html"),
    ("Visit Okinawa Japan: Ishigaki Island (official)", "https://visitokinawajapan.com/?p=1720"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/islands/miyako/", "/islands/ishigaki/", "/islands/kerama/"],
},

# ------------------------------------------------------------ KIDS
{
"path": "/plan/okinawa-with-kids/",
"title": "Okinawa with Kids: Family Guide to Beaches, Aquarium and More | Okinawa Island Guide",
"h1": "Okinawa with kids",
"kicker": "Plan your trip",
"description": "A family guide to Okinawa: the best things to do with children, calm netted beaches, Churaumi Aquarium, Junglia, Okinawa World, rainy-day ideas, where to stay and tips for getting around.",
"lead": "Okinawa is one of the easiest places in Japan to travel with children: short distances, calm netted beaches in season, and big family attractions such as Churaumi Aquarium, Junglia and Okinawa World. Under-6s go free at many sights and on the monorail. A rental car makes life much easier with young children, and a base on the Onna coast or in Motobu puts you near the beaches and the aquarium.",
"checked": "2026-11-28",
"facts": [
    ("Top pick", "Churaumi Aquarium"),
    ("Calm beaches", "Emerald, Sunset, Araha"),
    ("Rainy day", "Aquarium, Okinawa World cave"),
    ("Getting around", "Rental car recommended"),
],
"body": """
<h2 id="top">The best things to do with kids</h2>
<div class="table-wrap"><table>
  <caption>Family favourites in Okinawa</caption>
  <thead><tr><th scope="col">Attraction</th><th scope="col">Ages</th><th scope="col">Why kids love it</th></tr></thead>
  <tbody>
    <tr><th scope="row"><a href="/north/churaumi-aquarium/">Churaumi Aquarium</a></th><td>All</td><td>Whale sharks and manta rays in a giant tank; under-6s free</td></tr>
    <tr><th scope="row"><a href="/north/junglia/">Junglia</a></th><td>Older kids and teens</td><td>Dinosaur safari, rides and big jungle views; under-3s free</td></tr>
    <tr><th scope="row"><a href="/south/okinawa-world/">Okinawa World</a></th><td>All</td><td>A walk-through limestone cave, Eisa drum shows and crafts</td></tr>
    <tr><th scope="row"><a href="/things-to-do/beaches/">Netted beaches</a></th><td>All</td><td>Emerald, Sunset and Araha beaches have calm, netted swimming in season</td></tr>
    <tr><th scope="row">Glass-bottom boats</th><td>All</td><td>See coral without swimming, at Kabira Bay on Ishigaki and elsewhere</td></tr>
    <tr><th scope="row"><a href="/things-to-do/whale-watching/">Whale watching</a></th><td>School age</td><td>Humpbacks from December to April (check age limits)</td></tr>
  </tbody>
</table></div>

<h2 id="beaches">Beaches for families</h2>
<p>Stick to managed beaches with lifeguards and jellyfish nets during the season. Emerald Beach next to the aquarium and Sunset and Araha beaches in <a href="/central/chatan/">Chatan</a> are calm, free and have facilities. Pack rash guards for everyone, and keep children inside the nets.</p>

<h2 id="rain">Rainy-day ideas</h2>
<ul>
  <li>Churaumi Aquarium (allow half a day)</li>
  <li>Okinawa World's Gyokusendo Cave, which stays the same temperature all year</li>
  <li>Makishi Public Market in Naha for an interactive lunch</li>
  <li>Craft workshops, such as shisa painting or glassblowing; see <a href="/things-to-do/ryukyu-culture-experiences/">culture experiences</a></li>
</ul>

<h2 id="practical">Practical tips</h2>
<ul>
  <li><strong>Car seats:</strong> Japanese law requires child seats for children under 6. Rental companies supply them; request them when you book.</li>
  <li><strong>Monorail:</strong> up to two children under 6 ride free with each adult on the Yui Rail.</li>
  <li><strong>Where to stay:</strong> Onna and Motobu for beach resorts; Naha if you won't drive. See <a href="/where-to-stay/">where to stay</a>.</li>
  <li><strong>Sun and heat:</strong> plan outdoor time for mornings and late afternoons from June to September.</li>
</ul>
<div class="book">
  <h3>Family tickets and tours</h3>
  <p><a href="https://klook.tpx.lu/iv1iawWK" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://klook.tpx.lu/xDiNkqQW" {AFF}>Junglia on Klook</a> &middot; <a href="https://klook.tpx.lu/SUboHzz2" {AFF}>Okinawa World on Klook</a></p>
</div>
<p class="see-also">More ideas: <a href="/south/ryukyu-glass-village/">glass-making</a>, <a href="/things-to-do/kayaking-and-sup/">mangrove kayaking</a> and <a href="/islands/tokashiki/">an easy island day trip</a>. Before the beach, read <a href="/plan/dangerous-sea-life/">staying safe</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa good for kids?", "Yes. Distances are short, beaches are calm in season, and there are big family attractions such as Churaumi Aquarium and Junglia."),
    ("Do kids need car seats in Okinawa?", "Yes, children under 6 must use a child seat. Rental companies provide them on request."),
    ("What can kids do in Okinawa when it rains?", "Churaumi Aquarium, Okinawa World's cave and craft workshops are good indoor options."),
],
"sources": [
    ("Okinawa Churaumi Aquarium: prices (official)", "https://churaumi.okinawa/en/"),
    ("Yui Rail: tickets (children's fares)", "https://yui-rail.co.jp/en/guide/"),
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
    ("GLT Japan: Okinawa World", "https://www.gltjp.com/en/directory/item/13967/"),
],
"related": ["/north/churaumi-aquarium/", "/north/junglia/", "/where-to-stay/"],
},

# ------------------------------------------------------------ OKINAWA WORLD
{
"path": "/south/okinawa-world/",
"title": "Okinawa World and Gyokusendo Cave: Tickets, Shows and Tips | Okinawa Island Guide",
"h1": "Okinawa World and Gyokusendo Cave",
"kicker": "Main island",
"description": "Okinawa World in Nanjo: the 5 km Gyokusendo limestone cave, the Ryukyu Kingdom village, Super Eisa shows, crafts, tickets (&yen;2,000 adults), hours and how to get there from Naha.",
"lead": "Okinawa World is a theme park in Nanjo, about 30 km south of Naha, built around Gyokusendo, Okinawa's largest limestone cave. A walkway takes you through part of the 5 km cave, past countless stalactites formed over some 300,000 years. Above ground there's a recreated Ryukyu village with craft workshops and Super Eisa drum-dance shows. Adult tickets cost &yen;2,000 (children &yen;1,000) and it's open daily from 9:00 to 17:30.",
"checked": "2026-11-28",
"facts": [
    ("Adults", "&yen;2,000 (ages 15+)"),
    ("Children", "&yen;1,000 (ages 4&ndash;14)"),
    ("Hours", "9:00&ndash;17:30 (last entry 16:00)"),
    ("Allow", "2.5 to 3.5 hours"),
],
"body": """
<h2 id="cave">Gyokusendo Cave</h2>
<p>Gyokusendo is Okinawa's largest limestone cave, about 5 km long and formed over roughly 300,000 years. A section is open to visitors, with lit walkways past stalactites, underground pools and rock formations. It stays a similar temperature all year, so it's a good choice on a hot or rainy day. See it first, before the tour groups arrive.</p>

<h2 id="village">Kingdom Village and shows</h2>
<p>The Ryukyu Kingdom village has traditional houses where you can try crafts such as bingata dyeing, glassblowing and pottery (extra charges apply). The park's Super Eisa drum-dance show is a highlight; when we checked, it ran at 10:30, 12:30 and 14:30. There's also a habu (snake) museum.</p>

<h2 id="tickets">Tickets and hours</h2>
<ul>
  <li><strong>Adults (15+):</strong> &yen;2,000; <strong>children (4&ndash;14):</strong> &yen;1,000; under-4s free</li>
  <li><strong>Hours:</strong> 9:00 to 17:30, last admission 16:00, open daily</li>
  <li>Online tickets are often a little cheaper</li>
</ul>
<div class="book">
  <h3>Okinawa World tickets</h3>
  <p><!-- TP oig-okinawaworld-klook --><a href="https://klook.tpx.lu/SUboHzz2" {AFF}>Okinawa World on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20World&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="getting-there">Getting there</h2>
<p>Okinawa World is in Tamagusuku, Nanjo, about 30 km south of Naha, and easiest by car. Buses stop at Gyokusendo-mae, and several sightseeing tours from Naha include it. Combine it with the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a> in Itoman for a full day in the south.</p>
<p class="see-also">Also in the south: <a href="/south/itoman/">Itoman</a>, <a href="/south/ryukyu-glass-village/">Ryukyu Glass Village</a>, <a href="/south/sefa-utaki/">Sefa-utaki</a> and <a href="/south/senagajima/">Senagajima</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is Okinawa World?", "&yen;2,000 for adults (15 and over) and &yen;1,000 for children aged 4 to 14."),
    ("How long do you need at Okinawa World?", "About 2.5 to 3.5 hours to see the cave, the village and a show."),
    ("How far is Okinawa World from Naha?", "About 30 km south, in Nanjo."),
],
"sources": [
    ("GLT Japan: Okinawa World (hours and prices)", "https://www.gltjp.com/en/directory/item/13967/"),
    ("Okinawa World: Gyokusendo ticket (official booking)", "https://okinawaworld.book.ntmg.com/products/13a9defd-0aeb-52fb-91b3-209e39af0f9e?lng=en-US"),
    ("Veltra: Okinawa World show times", "https://www.veltra.com/en/a_a0tc6n4fmz6a-explore-okinawa-world-with-optional-craft-experience-from-4"),
    ("Tokyo Weekender: Okinawa World", "https://www.tokyoweekender.com/location/okinawa-world/"),
],
"related": ["/south/battle-of-okinawa-peace-memorials/", "/plan/okinawa-with-kids/", "/plan/day-trips-from-naha/"],
},

# ------------------------------------------------------------ WEATHER BY MONTH
{
"path": "/plan/okinawa-weather-by-month/",
"title": "Okinawa Weather by Month: Temperatures, Rain and Sea | Okinawa Island Guide",
"h1": "Okinawa weather by month",
"kicker": "Plan your trip",
"description": "Average temperatures, sea temperatures, rainfall and sunshine in Naha for every month, with what each month is like for beaches, sightseeing, typhoons and events.",
"lead": "Okinawa is subtropical: daytime highs range from about 19&deg;C in January and February to 31&deg;C in July and August, and the sea stays between about 22 and 29&deg;C all year. The wettest months are May and June (the rainy season) and August, when typhoons peak. For beaches with less rain, aim for late June to early July or September to early October.",
"checked": "2026-11-28",
"facts": [
    ("Warmest", "July and August (31&deg;C)"),
    ("Coolest", "January and February (19&deg;C)"),
    ("Wettest", "June (about 273 mm)"),
    ("Sea", "22&deg;C to 29&deg;C"),
],
"body": """
<h2 id="table">Naha weather by month</h2>
<div class="table-wrap"><table>
  <caption>Average weather in Naha</caption>
  <thead><tr><th scope="col">Month</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Sea</th><th scope="col">Rain</th><th scope="col">Sun/day</th></tr></thead>
  <tbody>
    <tr><th scope="row">Jan</th><td>19&deg;C</td><td>13&deg;C</td><td>22&deg;C</td><td>120 mm</td><td>3 h</td></tr>
    <tr><th scope="row">Feb</th><td>19&deg;C</td><td>14&deg;C</td><td>22&deg;C</td><td>117 mm</td><td>3 h</td></tr>
    <tr><th scope="row">Mar</th><td>21&deg;C</td><td>16&deg;C</td><td>22&deg;C</td><td>153 mm</td><td>4 h</td></tr>
    <tr><th scope="row">Apr</th><td>24&deg;C</td><td>18&deg;C</td><td>23&deg;C</td><td>166 mm</td><td>5 h</td></tr>
    <tr><th scope="row">May</th><td>27&deg;C</td><td>21&deg;C</td><td>25&deg;C</td><td>251 mm</td><td>5 h</td></tr>
    <tr><th scope="row">Jun</th><td>29&deg;C</td><td>24&deg;C</td><td>27&deg;C</td><td>273 mm</td><td>6 h</td></tr>
    <tr><th scope="row">Jul</th><td>31&deg;C</td><td>26&deg;C</td><td>29&deg;C</td><td>183 mm</td><td>8 h</td></tr>
    <tr><th scope="row">Aug</th><td>31&deg;C</td><td>26&deg;C</td><td>29&deg;C</td><td>268 mm</td><td>7 h</td></tr>
    <tr><th scope="row">Sep</th><td>30&deg;C</td><td>25&deg;C</td><td>28&deg;C</td><td>168 mm</td><td>7 h</td></tr>
    <tr><th scope="row">Oct</th><td>27&deg;C</td><td>22&deg;C</td><td>27&deg;C</td><td>159 mm</td><td>6 h</td></tr>
    <tr><th scope="row">Nov</th><td>24&deg;C</td><td>19&deg;C</td><td>25&deg;C</td><td>128 mm</td><td>4 h</td></tr>
    <tr><th scope="row">Dec</th><td>21&deg;C</td><td>15&deg;C</td><td>24&deg;C</td><td>116 mm</td><td>4 h</td></tr>
  </tbody>
</table></div>
<p>Rain figures are monthly averages; Okinawa's rain usually comes in short, heavy showers rather than all-day downpours.</p>

<h2 id="months">Month by month</h2>
<ul>
  <li><strong>January&ndash;February:</strong> mild, cloudy and windy. <a href="/things-to-do/cherry-blossoms/">Cherry blossoms</a> and <a href="/things-to-do/whale-watching/">whale watching</a>. See <a href="/plan/okinawa-in-winter/">Okinawa in winter</a>.</li>
  <li><strong>March&ndash;April:</strong> warming up; many beaches open for the season. Golden Week (late April to early May) is busy and expensive.</li>
  <li><strong>May&ndash;June:</strong> the rainy season, usually from mid-May to late June. Lower prices and greener landscapes.</li>
  <li><strong>July&ndash;August:</strong> hot, sunny and the best sea, but typhoon season and summer holiday crowds.</li>
  <li><strong>September&ndash;October:</strong> still hot with warm sea, fewer crowds, some typhoon risk; festivals such as the Naha Great Tug-of-War. See <a href="/things-to-do/festivals-and-events/">festivals</a>.</li>
  <li><strong>November&ndash;December:</strong> comfortable for sightseeing; beaches close for swimming.</li>
</ul>
<p>For typhoons, see <a href="/plan/typhoons/">what to do if a typhoon hits</a>, and for an overview, <a href="/plan/best-time-to-visit/">the best time to visit</a>.</p>
<p class="see-also">Seasonal guides: <a href="/plan/okinawa-in-spring/">spring</a>, <a href="/plan/rainy-season/">rainy season</a>, <a href="/plan/okinawa-in-summer/">summer</a>, <a href="/plan/okinawa-in-autumn/">autumn</a>, <a href="/plan/okinawa-in-winter/">winter</a>. Then check the <a href="/plan/packing-list/">packing list</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the hottest month in Okinawa?", "July and August, with average highs of about 31&deg;C."),
    ("What is the rainiest month in Okinawa?", "June, during the rainy season, followed by August and May."),
    ("How warm is the sea in Okinawa?", "From about 22&deg;C in winter to 29&deg;C in July and August."),
],
"sources": [
    ("weather2travel: Naha monthly climate", "https://www.weather2travel.com/climate-guides/japan/naha.php"),
    ("Japan Meteorological Agency: climate of Okinawa", "https://www.data.jma.go.jp/gmd/cpd/longfcst/en/tourist/file/Okinawa.html"),
],
"related": ["/plan/best-time-to-visit/", "/plan/okinawa-in-winter/", "/plan/typhoons/"],
},

# ------------------------------------------------------------ TYPHOONS
{
"path": "/plan/typhoons/",
"title": "Typhoons in Okinawa: What to Do If One Hits Your Trip | Okinawa Island Guide",
"h1": "Typhoons in Okinawa: what to do",
"kicker": "Plan your trip",
"description": "What happens when a typhoon hits Okinawa: flights and ferries cancelled, shops closed, how to prepare, where to get updates in English, and how insurance and rebooking work.",
"lead": "Typhoons can reach Okinawa from June to October, most often in August and September. When one approaches, flights and ferries are cancelled, buses and the monorail may stop, and most shops and attractions close, often for one to three days. The safest plan is to stay in your hotel, stock up early at a convenience store, follow official updates, and have travel insurance that covers delays.",
"checked": "2026-11-28",
"facts": [
    ("Season", "June to October (peak Aug&ndash;Sep)"),
    ("Typical disruption", "1 to 3 days"),
    ("Updates", "JMA, Visit Okinawa, airline apps"),
    ("Multilingual help", "Okinawa Multilingual Contact Center"),
],
"body": """
<h2 id="what-happens">What happens during a typhoon</h2>
<ul>
  <li><strong>Flights and ferries</strong> to and from Okinawa may be cancelled; Naha Airport has closed completely during strong typhoons.</li>
  <li><strong>Buses and the monorail</strong> can stop running, and power cuts may stop traffic lights. Bridges and expressways may close.</li>
  <li><strong>Shops, restaurants and attractions</strong> close so staff can get home safely. Convenience stores are usually the last to close and the first to reopen.</li>
  <li><strong>Afterwards</strong> things reopen quickly, and the day after a typhoon is often clear and calm.</li>
</ul>

<h2 id="prepare">How to prepare</h2>
<ol>
  <li>Watch the forecast from a few days out; typhoon paths are tracked well in advance.</li>
  <li>Get back to your hotel early, before the winds pick up. Don't plan to drive or be on a ferry.</li>
  <li>Buy water, food and any medicines at a convenience store before they close.</li>
  <li>Charge your phone and a power bank.</li>
  <li>Ask the front desk about the hotel's typhoon plan, and follow staff instructions.</li>
  <li>Once the storm arrives, stay indoors, away from windows, even if it seems to calm down.</li>
</ol>

<h2 id="info">Where to get information</h2>
<ul>
  <li>The Japan Meteorological Agency's English warnings and typhoon tracker</li>
  <li>Visit Okinawa Japan's typhoon page and the Japan Safe Travel app</li>
  <li>Your airline's app for cancellations and rebooking</li>
  <li>The Okinawa Multilingual Contact Center, for help in English and other languages, including with ferries that only offer support in Japanese</li>
</ul>

<h2 id="insurance">Flights, rebooking and insurance</h2>
<p>Airlines normally let you change or refund tickets free of charge when a typhoon cancels flights, but extra hotel nights are usually your own cost. <a href="/plan/travel-insurance/">Travel insurance</a> with trip-delay cover can pay for these. If you travel in summer, leave a spare day before an international connection.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("When is typhoon season in Okinawa?", "From June to October, with the peak in August and September."),
    ("What should I do if a typhoon hits Okinawa during my trip?", "Return to your hotel early, stock up at a convenience store, stay indoors and follow official updates."),
    ("Do flights get cancelled for typhoons in Okinawa?", "Yes. Naha Airport can close completely during strong typhoons, cancelling all flights."),
],
"sources": [
    ("Visit Okinawa Japan: typhoon precautions (official)", "https://visitokinawajapan.com/?p=1871"),
    ("Japan Uncharted: Okinawa typhoon guide", "https://japanuncharted.com/okinawa/weather/okinawa-typhoon-guide"),
    ("Japan Uncharted: storm preparedness", "https://japanuncharted.com/okinawa/weather/okinawa-storm-preparedness"),
    ("Irish News: Naha Airport closes for Typhoon Dolphin (2026)", "https://www.irishnews.com/news/world/airport-closes-in-okinawa-as-typhoon-dolphin-hits-parts-of-southern-japan-IPOB2R6U7VJAJBXUUMXHBB7Z3I/"),
],
"related": ["/plan/travel-insurance/", "/plan/best-time-to-visit/", "/plan/okinawa-weather-by-month/"],
},

# ------------------------------------------------------------ MONEY
{
"path": "/plan/money-and-payments/",
"title": "Money in Okinawa: Cash, Cards, IC Cards and ATMs | Okinawa Island Guide",
"h1": "Money and payments in Okinawa",
"kicker": "Plan your trip",
"description": "How to pay in Okinawa: where cards are accepted, why you still need cash, the OKICA transport card, ATMs that take foreign cards, tipping, and why the Japan Rail Pass doesn't work here.",
"lead": "Bring a mix of cash and cards. Credit cards and contactless payment are widely accepted in Naha, at hotels and at big attractions, but many small restaurants, markets, rural shops and the smaller islands are cash only. Local buses take only cash or OKICA, Okinawa's prepaid transport card. For cash, use the ATMs at 7-Eleven stores and post offices, which accept most foreign cards. There's no tipping in Japan, and the Japan Rail Pass can't be used in Okinawa.",
"checked": "2026-11-28",
"facts": [
    ("Currency", "Japanese yen (&yen;)"),
    ("Cash needed for", "Buses, markets, small shops, islands"),
    ("ATMs", "7-Eleven, Japan Post"),
    ("JR Pass", "Not valid (no JR lines)"),
],
"body": """
<h2 id="cards">Cards and contactless</h2>
<p>Visa and Mastercard are accepted at most hotels, larger restaurants, shopping centres, convenience stores and major attractions, and contactless payment is increasingly common. Many small shops, family-run diners, markets and businesses on small islands still take cash only, so carry yen.</p>

<h2 id="transport">Paying for transport</h2>
<ul>
  <li><strong>Yui Rail monorail:</strong> tickets from machines, 1- and 2-day passes, or the OKICA card.</li>
  <li><strong>Local buses:</strong> cash or OKICA only. Have small change; drivers can't break &yen;5,000 or &yen;10,000 notes.</li>
  <li><strong>OKICA</strong> is sold at bus terminals and monorail stations and topped up with cash. It works on the monorail and main-island buses but not outside Okinawa.</li>
  <li><strong>Suica and other mainland IC cards:</strong> accepted at Yui Rail monorail gates since 2020, but not on local buses.</li>
</ul>

<h2 id="atm">ATMs and exchange</h2>
<p>ATMs at 7-Eleven stores and Japan Post (post offices) accept most international Visa and Mastercard cards. A limited number of Bank of the Ryukyus ATMs, including at Naha Airport, also take foreign cards. Naha Airport's international terminal has a currency exchange counter. If you're heading to the Kerama Islands or other small islands, take enough cash before you go.</p>

<h2 id="tipping">Tipping</h2>
<p>Japan has no tipping culture. Service is included, and leaving money on the table may cause confusion.</p>

<h2 id="jr-pass">The Japan Rail Pass doesn't cover Okinawa</h2>
<p>There are no JR train lines in Okinawa, so the Japan Rail Pass isn't valid for getting there or getting around. Fly to Naha (see <a href="/plan/getting-there/">getting there</a>) and use the monorail, buses or a car (see <a href="/plan/getting-around/">getting around</a>).</p>
<p class="see-also">Arriving from abroad? See <a href="/plan/entry-requirements/">entry requirements</a> and <a href="/plan/okinawan-words/">useful Okinawan words</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do I need cash in Okinawa?", "Yes. Cards work in many places, but buses, markets, small restaurants and the smaller islands often take cash only."),
    ("Can I use the Japan Rail Pass in Okinawa?", "No. There are no JR lines in Okinawa, so the pass isn't valid there."),
    ("Where can I withdraw yen in Okinawa?", "At 7-Eleven and Japan Post ATMs, which accept most foreign cards."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
    ("Visit Okinawa Japan: local buses and OKICA (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/okinawa-by-bus/local-buses/"),
    ("Hoshino Resorts: using local buses in Okinawa", "https://hoshinoresorts.com/en/guide/area/okinawa-area/okinawa/okinawa-island/howtoride_bus/"),
    ("Japan Travel: Bank of the Ryukyus ATMs", "https://fr.japantravel.com/news/atm-upgrade-in-okinawa/28722"),
    ("JRPass.com: JR Pass and Okinawa", "https://www.jrpass.com/forum/using-the-japan-rail-pass/posts/how-to-get-to-okinawa?l=en"),
],
"related": ["/plan/getting-around/", "/plan/okinawa-on-a-budget/", "/plan/esim/"],
},

# ------------------------------------------------------------ BUDGET
{
"path": "/plan/okinawa-on-a-budget/",
"title": "Okinawa on a Budget: Daily Costs and Money-Saving Tips | Okinawa Island Guide",
"h1": "Okinawa on a budget: what things cost",
"kicker": "Plan your trip",
"description": "How much a trip to Okinawa costs: typical daily budgets, hotel, food, transport and attraction prices, the accommodation tax from February 2027, and practical ways to save.",
"lead": "Okinawa can be done fairly cheaply if you base yourself in Naha and use the monorail and buses: budget travellers spend roughly &yen;6,000 to &yen;10,000 a day. The biggest extra cost is getting around beyond Naha. A rental car typically costs about &yen;5,000 to &yen;8,000 a day before fuel and tolls, and a day out to the north can cost &yen;15,000 to &yen;30,000 or more per person once transport and tickets are added. Local meals are good value, with Okinawa soba usually under &yen;1,100.",
"checked": "2026-11-28",
"facts": [
    ("Budget day (Naha)", "About &yen;6,000&ndash;10,000"),
    ("Rental car", "About &yen;5,000&ndash;8,000/day"),
    ("Okinawa soba", "About &yen;750&ndash;1,100"),
    ("Hotel tax", "2% (capped), from 1 Feb 2027"),
],
"body": """
<h2 id="costs">Typical prices</h2>
<div class="table-wrap"><table>
  <caption>What things cost in Okinawa</caption>
  <thead><tr><th scope="col">Item</th><th scope="col">Typical price</th></tr></thead>
  <tbody>
    <tr><th scope="row">Business hotel room in Naha</th><td>About &yen;5,000&ndash;8,000 a night</td></tr>
    <tr><th scope="row">Okinawa soba</th><td>About &yen;750&ndash;1,100</td></tr>
    <tr><th scope="row">Taco rice</th><td>About &yen;650&ndash;950</td></tr>
    <tr><th scope="row">Goya champuru set meal</th><td>About &yen;850&ndash;1,300</td></tr>
    <tr><th scope="row">Yui Rail, airport to Kencho-mae</th><td>About &yen;290</td></tr>
    <tr><th scope="row">Yui Rail 1-day pass</th><td>&yen;1,000</td></tr>
    <tr><th scope="row">Rental car</th><td>About &yen;5,000&ndash;8,000 a day, plus fuel and tolls</td></tr>
    <tr><th scope="row"><a href="/north/churaumi-aquarium/">Churaumi Aquarium</a></th><td>&yen;2,180</td></tr>
    <tr><th scope="row"><a href="/naha/shuri-castle/">Shuri Castle</a> (paid area)</th><td>&yen;1,000</td></tr>
    <tr><th scope="row">Express boat to Zamami (one way)</th><td>From about &yen;3,140</td></tr>
  </tbody>
</table></div>
<p>Prices are typical ranges; hotel prices in particular rise sharply in peak seasons.</p>

<h2 id="tax">Accommodation tax</h2>
<p>From 1 February 2027, Okinawa Prefecture charges a 2% accommodation tax on hotel, inn and holiday rental stays, capped at &yen;2,000 per person per night. Some hotels collect it separately at check-in, as it may not be included in online booking prices. School trips are exempt.</p>

<h2 id="save">Ways to save</h2>
<ul>
  <li><strong>Travel off-peak:</strong> avoid Golden Week, July&ndash;August and New Year. Winter and the rainy season are cheapest.</li>
  <li><strong>Stay in Naha</strong> and skip the car on city days; rent one only for the days you go north.</li>
  <li><strong>Use day passes</strong> on the monorail if you'll make several trips.</li>
  <li><strong>Eat at shokudo</strong> (local diners) and convenience stores for cheap, good meals.</li>
  <li><strong>Free sights:</strong> Kokusai-dori, Tsuboya pottery street, the Cornerstone of Peace, Shuri Castle's free areas, the Kouri Bridge and most public beaches.</li>
  <li><strong>Compare car rental</strong> prices; see our <a href="/plan/car-rental/">car rental guide</a>.</li>
</ul>
<p class="see-also">Saving money: <a href="/plan/okinawa-without-a-car/">Okinawa without a car</a>, <a href="/plan/buses/">buses</a> and an <a href="/plan/okinawa-itinerary-3-days/">efficient 3-day plan</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How much does a day in Okinawa cost?", "Budget travellers based in Naha spend roughly &yen;6,000 to &yen;10,000 a day; days with a car or tours cost more."),
    ("Is Okinawa expensive?", "Less than Tokyo or Kyoto for food and hotels, but transport beyond Naha adds up because you usually need a car or tours."),
    ("Is there a hotel tax in Okinawa?", "Yes, from 1 February 2027: 2% of the room charge, capped at &yen;2,000 per person per night."),
],
"sources": [
    ("One Day Away Travel: Okinawa trip cost 2026", "https://onedayawaytravel.com/?p=1630"),
    ("Radical Storage: is Okinawa expensive?", "https://radicalstorage.com/travel/is-okinawa-expensive/"),
    ("Okinawa Prefecture: accommodation tax notice (official, PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/038/948/syukuhakuzei_en_poster.pdf"),
    ("Evertrail: Okinawa budget breakdown (food prices)", "https://evertrail-tours-website.vercel.app/blog/how-much-does-a-trip-to-okinawa-actually-cost-a-realistic-budget-breakdown"),
    ("Yui Rail: tickets and passes (official)", "https://yui-rail.co.jp/en/guide/"),
],
"related": ["/plan/money-and-payments/", "/plan/car-rental/", "/where-to-stay/"],
},

# ------------------------------------------------------------ ONNA
{
"path": "/central/onna/",
"title": "Onna Village and Cape Manzamo: Okinawa's Resort Coast | Okinawa Island Guide",
"h1": "Onna Village and Cape Manzamo",
"kicker": "Main island",
"description": "A guide to Onna on Okinawa's west coast: Cape Manzamo's elephant-trunk cliffs (&yen;100), the Blue Cave at Cape Maeda, resort beaches, and nearby Yomitan's Zakimi Castle and pottery village.",
"lead": "Onna is the stretch of Okinawa's west coast where most of the big beach resorts are, about an hour's drive north of Naha Airport. Its landmark is Cape Manzamo, a grassy clifftop with a rock shaped like an elephant's trunk (entry &yen;100). Cape Maeda, at the southern end, is the starting point for snorkelling and diving trips to the Blue Cave. Nearby Yomitan adds the UNESCO-listed Zakimi Castle ruins and a pottery village.",
"checked": "2026-11-28",
"facts": [
    ("From Naha Airport", "About 1 hour by car"),
    ("Cape Manzamo", "&yen;100 adults; children free"),
    ("Blue Cave", "Cape Maeda"),
    ("Best for", "Beach resorts, sunsets"),
],
"body": """
<h2 id="manzamo">Cape Manzamo</h2>
<p>Cape Manzamo's limestone cliffs drop straight into clear water, and the elephant's-trunk rock at the end is one of Okinawa's most photographed views. A short loop path runs along the clifftop. Adults pay &yen;100; children of elementary-school age and younger are free. It's at its best in the late afternoon and at sunset, when the car park can get busy.</p>

<h2 id="maeda">Cape Maeda and the Blue Cave</h2>
<p>Cape Maeda is Okinawa's best-known snorkelling and diving spot. Tours lead you down to the water and along to the Blue Cave, or approach it by boat. See our <a href="/things-to-do/snorkelling-and-diving/">snorkelling and diving guide</a> for how tours work.</p>

<h2 id="beaches">Beaches</h2>
<p>Many of Onna's beaches belong to resort hotels, such as Manza Beach and Moon Beach, and some charge non-guests for entry or facilities. See the <a href="/things-to-do/beaches/">beaches guide</a> for prices and seasons.</p>

<h2 id="yomitan">Nearby: Yomitan</h2>
<ul>
  <li><strong>Zakimi Castle ruins:</strong> a UNESCO-listed castle with curving stone walls and sea views.</li>
  <li><strong>Yachimun no Sato:</strong> a pottery village with kilns and studios.</li>
  <li><strong>Cape Zanpa:</strong> a lighthouse and cliffs, good at sunset.</li>
</ul>

<h2 id="stay">Staying in Onna</h2>
<p>Onna is the place for a resort beach holiday, but restaurants are spread out, so plan on a car. See <a href="/where-to-stay/#onna">where to stay</a>.</p>
<div class="book">
  <h3>Onna tours</h3>
  <p><a href="https://klook.tpx.lu/xg6zwA8D" {AFF}>Blue Cave snorkelling on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Onna%20Okinawa&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Onna tours on GetYourGuide</a></p>
</div>
<p class="see-also">More in Onna: <a href="/central/cape-manzamo/">Cape Manzamo</a> and <a href="/central/blue-cave/">the Blue Cave at Cape Maeda</a>. Golfers, see <a href="/things-to-do/golf/">golf in Okinawa</a>.</p>
<p class="book">Staying over? Compare resorts in Onna on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Onna, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How much is Cape Manzamo?", "&yen;100 for adults; children of elementary-school age and younger are free."),
    ("How far is Onna from Naha?", "About an hour by car from Naha Airport, along the west coast."),
    ("When is the best time to visit Cape Manzamo?", "Late afternoon and sunset, when the light on the cliffs is best."),
],
"sources": [
    ("Todolist Japan: Cape Manzamo guide 2026", "https://todolist-japan.com/en/cape-manzamo-guide-en/"),
    ("Jeepe: central Okinawa, Onna to Chatan", "https://www.jeepe.jp/en/articles/okinawa-central-onna-yomitan-chatan-2159"),
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
],
"related": ["/things-to-do/snorkelling-and-diving/", "/where-to-stay/", "/central/chatan/"],
},

# ------------------------------------------------------------ IRIOMOTE
{
"path": "/islands/iriomote/",
"title": "Iriomote Island Guide: Jungle, Mangroves and Waterfalls | Okinawa Island Guide",
"h1": "Iriomote Island",
"kicker": "Islands",
"description": "How to visit Iriomote, Okinawa's jungle island: fast ferries from Ishigaki, mangrove cruises on the Nakama River, Pinaisara Falls, the water buffalo cart to Yubu Island and the Iriomote wildcat.",
"lead": "Iriomote is Okinawa's wild island: most of it is subtropical jungle and Japan's largest mangrove forests, and it's part of the UNESCO World Natural Heritage site inscribed in 2021. Fast ferries from Ishigaki take 40 to 50 minutes. Most visitors take a Nakama River mangrove cruise, ride a water buffalo cart across the shallows to Yubu Island, or paddle and hike to Pinaisara Falls. A day trip is possible, but a night or two is better.",
"checked": "2026-11-28",
"facts": [
    ("From Ishigaki", "40 to 50 min by fast ferry"),
    ("Ports", "Ohara (south), Uehara (north)"),
    ("Status", "UNESCO World Natural Heritage"),
    ("Best with", "A guide or tour"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>Fast ferries leave Ishigaki Port for Ohara Port (about 40 minutes) and Uehara Port (about 50 minutes). The Uehara route is more often cancelled in rough seas, when boats may divert to Ohara. See our <a href="/islands/ishigaki/">Ishigaki guide</a>.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong>Nakama River mangrove cruise:</strong> a boat trip through Japan's largest mangrove area, from near Ohara Port.</li>
  <li><strong>Water buffalo cart to Yubu Island:</strong> a slow, sanshin-accompanied ride across the shallow water to a small botanical-garden island.</li>
  <li><strong>Pinaisara Falls:</strong> Okinawa's tallest waterfall, reached by canoe and a jungle walk on a guided tour.</li>
  <li><strong>Snorkelling and diving</strong> on the island's reefs.</li>
</ul>
<p>Iriomote is home to the endangered Iriomote wildcat. You're very unlikely to see one, but drive slowly and watch for wildlife signs.</p>
<div class="book">
  <h3>Iriomote tours</h3>
  <p>Island-hopping tours from Ishigaki combine Iriomote, Yubu and Taketomi in one day.</p>
  <p><!-- TP oig-iriomote-klook --><a href="https://klook.tpx.lu/dc4ns1eX" {AFF}>Iriomote tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Iriomote&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p class="book">Staying over? Compare places to stay on Iriomote on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Iriomote, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How do you get to Iriomote?", "By fast ferry from Ishigaki Port: about 40 minutes to Ohara or 50 minutes to Uehara."),
    ("Can you visit Iriomote as a day trip?", "Yes, many island-hopping tours from Ishigaki include Iriomote, Yubu and Taketomi in a day."),
    ("Can you see the Iriomote wildcat?", "Sightings are very rare; it's an endangered, nocturnal animal."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Veltra: Iriomote and Yubu day tour (mangrove cruise)", "https://www.veltra.com/en/a_9rmhcrcjf2jf-best-price-iriomote-and-yubu-islands-day-tour-with-lunch"),
    ("JNTO: Okinawa's World Natural Heritage sites", "https://www.japan.travel/en/japan-magazine/2110_get-back-to-nature-in-okinawa-exploring-the-regions-natural-sple/"),
],
"related": ["/islands/ishigaki/", "/islands/taketomi/", "/north/yanbaru/"],
},

# ------------------------------------------------------------ TAKETOMI
{
"path": "/islands/taketomi/",
"title": "Taketomi Island Guide: Day Trip from Ishigaki | Okinawa Island Guide",
"h1": "Taketomi Island",
"kicker": "Islands",
"description": "How to visit Taketomi from Ishigaki: the 15-minute ferry, the traditional village of red-tiled houses, water buffalo cart rides, bicycle rental, Kaiji star-sand beach and Kondoi Beach.",
"lead": "Taketomi is a tiny island just 15 minutes by fast ferry from Ishigaki, with one of Okinawa's best-preserved traditional villages: red-tiled houses, coral-stone walls and white sand lanes. Ride a water buffalo cart through the village, or rent a bicycle to reach Kaiji Beach, famous for star-shaped sand, and the shallow, turquoise Kondoi Beach. It's an easy half-day or full-day trip.",
"checked": "2026-11-28",
"facts": [
    ("From Ishigaki", "15 min by fast ferry"),
    ("Time needed", "Half a day to a full day"),
    ("Getting around", "Bicycle, buffalo cart, on foot"),
    ("Beaches", "Kondoi, Kaiji (star sand)"),
],
"body": """
<h2 id="village">The village</h2>
<p>Taketomi's village is small enough to walk, but most visitors either rent a bicycle near the port or take a water buffalo cart, a slow ride through the lanes with the driver singing to the sanshin. Please respect residents' homes and stay on the lanes.</p>

<h2 id="beaches">Beaches</h2>
<ul>
  <li><strong>Kondoi Beach:</strong> shallow, calm turquoise water, the island's best for paddling and swimming.</li>
  <li><strong>Kaiji Beach (Star Sand Beach):</strong> search the sand for tiny star-shaped grains (the shells of tiny sea creatures). Not a swimming beach.</li>
  <li><strong>Nishi Pier:</strong> a long pier popular at sunset.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Combined tours from Ishigaki often include Taketomi with Iriomote and Yubu, but leave little time on the island; for a relaxed visit, go on your own or choose a longer &ldquo;free time&rdquo; plan.</li>
  <li>Bring water and sun protection; there's little shade.</li>
</ul>
<div class="book">
  <h3>Taketomi and island-hopping tours</h3>
  <p><a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki and Taketomi tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Taketomi&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p class="book">Staying over? Compare places to stay on Taketomi on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Taketomi, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How long is the ferry to Taketomi?", "About 15 minutes by fast ferry from Ishigaki Port."),
    ("How long do you need on Taketomi?", "Half a day is enough to see the village and a beach; a full day lets you relax."),
    ("Where is the star sand on Taketomi?", "At Kaiji Beach, on the island's south-west coast."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Veltra: Taketomi tour reviews (star sand, Kondoi)", "https://www.veltra.com/en/asia/japan/okinawa/ishigaki_yaeyama/ctg/203704:TW_bus_tour/reviews/page:9"),
    ("Veltra: Ishigaki islands tour reviews", "https://www.veltra.com/en/asia/japan/okinawa/ishigaki_yaeyama/ctg/197348:sightseeing_tours/reviews/page:2"),
],
"related": ["/islands/ishigaki/", "/islands/iriomote/", "/islands/which-okinawa-island/"],
},

# ------------------------------------------------------------ KUME
{
"path": "/islands/kume/",
"title": "Kume Island (Kumejima) Guide: Hatenohama Sandbar and Beaches | Okinawa Island Guide",
"h1": "Kume Island (Kumejima)",
"kicker": "Islands",
"description": "How to visit Kume Island: 35-minute flights or the ferry from Naha, the 7 km Hatenohama sandbar, Eef Beach, diving and where to stay.",
"lead": "Kume Island, about 100 km west of the main island, is a quiet island once called the most beautiful in the Ryukyu Kingdom. It's a 30 to 35-minute flight from Naha (six to eight flights a day) or about 3 to 3.5 hours by ferry. The highlight is Hatenohama, a 7 km white sandbar off the east coast that you reach by boat tour. Most hotels are around Eef Beach.",
"checked": "2026-11-28",
"facts": [
    ("By air from Naha", "30&ndash;35 min, 6&ndash;8 flights a day"),
    ("By ferry", "About 3 to 3.5 hours"),
    ("Highlight", "Hatenohama sandbar (by boat)"),
    ("Getting around", "Rental car or scooter"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>JAL group flights from Naha take about 35 minutes, with six to eight flights a day; in summer there's also a direct flight from Tokyo Haneda. Kume Shosen ferries from Tomari Port in Naha take about 3 to 3.5 hours, with some sailings calling at Tonaki Island. Public transport on the island is limited, so rent a car, scooter or bicycle.</p>

<h2 id="hatenohama">Hatenohama sandbar</h2>
<p>Hatenohama is a 7 km strip of pure white sand off Kume's east coast, with nothing on it but sea views. It's only reachable by boat; tours take about 15 to 20 minutes each way and include time for snorkelling and swimming.</p>

<h2 id="more">More to do</h2>
<ul>
  <li><strong>Eef Beach:</strong> about 2 km of white sand on the east coast, where most hotels are.</li>
  <li><strong>Diving and snorkelling,</strong> including sea turtles and manta rays.</li>
  <li><strong>Uegusuku Castle ruins,</strong> on the island's highest point, with views over the island and Hatenohama.</li>
</ul>
<div class="book">
  <h3>Getting to Kume</h3>
  <p><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Compare flights to Okinawa on Aviasales</a></p>
</div>
<p class="book">Staying over? Compare hotels on Kume Island on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Kumejima, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How do you get to Kume Island?", "By a 30 to 35-minute flight from Naha or a ferry of about 3 to 3.5 hours from Tomari Port."),
    ("How do you get to Hatenohama?", "By boat tour from Kume Island, about 15 to 20 minutes each way."),
],
"sources": [
    ("japan-guide.com: Kumejima (flights and ferries)", "https://www.japan-guide.com/e/e7175.html"),
    ("JNTO: Kume Island", "https://www.japan.travel/en/spot/558/"),
    ("Visit Okinawa Japan: Kume Island (official)", "https://visitokinawajapan.com/?p=1685"),
    ("GLT Japan: Kume Island", "https://www.gltjp.com/en/directory/item/17432/"),
    ("Wikivoyage: Kume", "https://en.wikivoyage.org/wiki/Kume"),
],
"related": ["/islands/kerama/", "/islands/which-okinawa-island/", "/islands/"],
},

# ------------------------------------------------------------ IE
{
"path": "/islands/ie/",
"title": "Ie Island (Iejima) Day Trip from Motobu | Okinawa Island Guide",
"h1": "Ie Island (Iejima)",
"kicker": "Islands",
"description": "How to visit Ie Island from Motobu: the 30-minute ferry and fares, climbing Gusukuyama (Tacchu), the Lily Festival from late April, and getting around by bicycle.",
"lead": "Ie Island is a small, flat island 30 minutes by ferry from Motobu Port, ideal for a day trip from the north of the main island. Its landmark is Gusukuyama, also called Tacchu, a 172 m peak you can climb for views over the island and the sea. From late April into Golden Week, the island's Lily Festival fills a park with about a million lilies. The ferry costs &yen;1,390 return for adults.",
"checked": "2026-11-28",
"facts": [
    ("Ferry", "30 min from Motobu Port"),
    ("Return fare", "&yen;1,390 adults, &yen;710 children"),
    ("Landmark", "Gusukuyama (Tacchu), 172 m"),
    ("Lily Festival", "Late April to early May"),
],
"body": """
<h2 id="ferry">The ferry</h2>
<p>Ferries run four times a day from Motobu Port, near Churaumi Aquarium, and take about 30 minutes. When we checked, departures from Motobu were at 9:00, 11:00, 15:00 and 17:00, and from Ie at 8:00, 10:00, 13:00 and 16:00. A return ticket costs &yen;1,390 for adults and &yen;710 for children. Sailings can be cancelled in bad weather.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong>Climb Gusukuyama (Tacchu):</strong> steps lead to the top of the 172 m peak, one of the &ldquo;Eight Views of Okinawa&rdquo; and a landmark for sailors.</li>
  <li><strong>Wajee:</strong> sea cliffs where spring water rises along the shoreline.</li>
  <li><strong>Ie Beach</strong> for swimming in season.</li>
  <li><strong>Lily Festival:</strong> from mid-to-late April through Golden Week, with a free shuttle bus from the port.</li>
</ul>
<p>The island is about 22 km around, so a rental bicycle or scooter from the port is the easiest way to get around.</p>
<p>Combine Ie with <a href="/north/motobu/">the Motobu Peninsula</a> and <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How do you get to Ie Island?", "By ferry from Motobu Port, about 30 minutes, four times a day."),
    ("How much is the ferry to Ie Island?", "&yen;1,390 return for adults and &yen;710 for children."),
    ("When is the Iejima Lily Festival?", "From mid-to-late April through Golden Week in early May."),
],
"sources": [
    ("ANA: Ie Island (ferry fares and times)", "https://www.ana.co.jp/en/es/japan-travel-planner/okinawa/0000011.html"),
    ("GLT Japan: Iejima Island", "https://www.gltjp.com/en/directory/item/17486/"),
    ("Activity Japan: Ie Island guide", "https://en.activityjapan.com/feature/iejima"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/north/motobu/", "/north/churaumi-aquarium/", "/islands/"],
},

# ------------------------------------------------------------ FESTIVALS
{
"path": "/things-to-do/festivals-and-events/",
"title": "Okinawa Festivals and Events: Calendar by Month | Okinawa Island Guide",
"h1": "Okinawa festivals and events",
"kicker": "Things to do",
"description": "A month-by-month guide to Okinawa's festivals: cherry blossom festivals, the Iejima Lily Festival, Eisa drum dances, the Naha Great Tug-of-War and the Shuri Castle festival.",
"lead": "Okinawa's festival season peaks from late summer to autumn. The biggest events are the Okinawa Zento Eisa Festival in Okinawa City in September, the Naha Great Tug-of-War in October, with a rope recognised by Guinness World Records, and the Shuri Castle festival in early November. In winter and spring there are cherry blossom festivals in the north and the Iejima Lily Festival. Many dates follow the lunar calendar, so check each year.",
"checked": "2026-11-28",
"facts": [
    ("Peak season", "Late July to early November"),
    ("Biggest", "Naha Great Tug-of-War (October)"),
    ("Eisa", "Zento Eisa Festival (September)"),
    ("Winter", "Cherry blossom festivals"),
],
"body": """
<h2 id="calendar">Festival calendar</h2>
<div class="table-wrap"><table>
  <caption>Major Okinawa festivals</caption>
  <thead><tr><th scope="col">When</th><th scope="col">Festival</th><th scope="col">Where</th></tr></thead>
  <tbody>
    <tr><th scope="row">Late Jan&ndash;early Feb</th><td><a href="/things-to-do/cherry-blossoms/">Cherry blossom festivals</a> (Yaedake, Nago, Nakijin)</td><td>Northern main island</td></tr>
    <tr><th scope="row">Mid-April&ndash;early May</th><td>Iejima Lily Festival</td><td><a href="/islands/ie/">Ie Island</a></td></tr>
    <tr><th scope="row">May</th><td>Naha Hari dragon-boat races</td><td>Naha</td></tr>
    <tr><th scope="row">Late August</th><td>10,000 Eisa Dance Parade</td><td>Kokusai-dori, Naha</td></tr>
    <tr><th scope="row">Mid-September</th><td>Okinawa Zento Eisa Festival</td><td>Okinawa City (Koza)</td></tr>
    <tr><th scope="row">October</th><td>Naha Great Tug-of-War</td><td>Route 58, Naha</td></tr>
    <tr><th scope="row">Late Oct&ndash;early Nov</th><td>Shuri Castle festival, with an ancient-style procession</td><td><a href="/naha/shuri-castle/">Shuri Castle</a></td></tr>
  </tbody>
</table></div>

<h2 id="tug">Naha Great Tug-of-War</h2>
<p>Held over three days in mid-October, this is Okinawa's biggest festival. Two huge straw ropes, each about 100 m long, are joined on Route 58 in central Naha, and thousands of people pull. The rope is recognised by Guinness World Records as the world's largest of its kind. Entry is free, and you can take home a strand of rope for luck.</p>

<h2 id="eisa">Eisa</h2>
<p>Eisa is a drum dance performed around Obon to welcome and send off ancestral spirits. The Okinawa Zento Eisa Festival, held since 1956 on the weekend after Obon, gathers groups from across the island. You can also see Eisa at shows such as <a href="/south/okinawa-world/">Okinawa World's Super Eisa</a> all year round.</p>

<h2 id="shuri">Shuri Castle festival</h2>
<p>Over three days around the start of November, the Shuri Castle festival celebrates Ryukyu Kingdom culture, ending on 3 November with an ancient-style procession through the Shuri area.</p>
<p>Exact dates change every year; check before you book. See <a href="/plan/okinawa-weather-by-month/">weather by month</a> to plan around the season.</p>
<p class="see-also">Eisa's home town is <a href="/central/okinawa-city-koza/">Koza</a>. For a quieter evening, see <a href="/central/ginowan/">Ginowan</a>'s seaside park.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the biggest festival in Okinawa?", "The Naha Great Tug-of-War in October, which draws tens of thousands of people."),
    ("When is Eisa season in Okinawa?", "Around Obon in late summer; the Okinawa Zento Eisa Festival is usually in mid-September."),
],
"sources": [
    ("Visit Okinawa Japan: Naha Tug-of-War (official)", "https://visitokinawajapan.com/discover/events/naha-tug-of-war-festival/"),
    ("Breaking Travel News: Okinawa autumn events", "https://www.breakingtravelnews.com/news/article/autumn-and-winter-events-in-okinawa-2025/"),
    ("Japan Travel: Okinawa events calendar", "https://en.jt2.japantravel.com/events/okinawa"),
    ("Japan Travel: Shuri Castle festival", "https://vi.japantravel.com/okinawa/shuri-castle-reconstruction-festival/71940"),
    ("Japan Activity: Naha festivals and events 2026", "https://japanactivity.com/naha-festivals-and-events"),
    ("GLT Japan: Iejima Lily Festival", "https://www.gltjp.com/en/directory/item/17486/"),
],
"related": ["/plan/okinawa-weather-by-month/", "/things-to-do/cherry-blossoms/", "/naha/"],
},

# ------------------------------------------------------------ CULTURE
{
"path": "/things-to-do/ryukyu-culture-experiences/",
"title": "Ryukyu Culture Experiences in Okinawa: Karate, Bingata and Crafts | Okinawa Island Guide",
"h1": "Ryukyu culture experiences",
"kicker": "Things to do",
"description": "Hands-on ways to experience Okinawan culture: karate at the Okinawa Karate Kaikan, bingata dyeing in Shuri, pottery in Tsuboya and Yomitan, Ryukyu glass, shisa painting and Eisa.",
"lead": "Okinawa is the birthplace of karate and has its own crafts, music and dance from the days of the Ryukyu Kingdom. The easiest hands-on experiences are a karate session or tile-breaking at the Okinawa Karate Kaikan near Naha, a bingata dyeing workshop in Shuri, and pottery, Ryukyu glass or shisa-painting classes. Okinawa World in the south brings several crafts together in one place.",
"checked": "2026-11-28",
"facts": [
    ("Karate", "Okinawa Karate Kaikan (Tomigusuku)"),
    ("Dyeing", "Bingata workshops in Shuri"),
    ("Pottery", "Tsuboya (Naha), Yomitan"),
    ("All in one", "Okinawa World"),
],
"body": """
<h2 id="karate">Karate</h2>
<p>The Okinawa Karate Kaikan in Tomigusuku, about 14 minutes by car from Naha Airport, is the prefecture's karate centre, with an exhibition and resource room and an information centre for visitors who want to train. Short beginner experiences, including tile-breaking with a karate uniform, can be booked there. Experienced karateka who want to train at a traditional dojo should contact it well in advance; some ask for an introduction from your own instructor.</p>

<h2 id="crafts">Crafts</h2>
<div class="table-wrap"><table>
  <caption>Okinawan crafts to try</caption>
  <thead><tr><th scope="col">Craft</th><th scope="col">What it is</th><th scope="col">Where to try it</th></tr></thead>
  <tbody>
    <tr><th scope="row">Bingata</th><td>Brightly coloured stencil-dyed cloth, once made for the royal court</td><td>Workshops in Shuri, Naha; Okinawa World</td></tr>
    <tr><th scope="row">Yachimun (pottery)</th><td>Okinawan earthenware and glazed pottery</td><td><a href="/naha/#tsuboya">Tsuboya</a>; Yachimun no Sato in Yomitan</td></tr>
    <tr><th scope="row">Ryukyu glass</th><td>Thick, colourful glass, first made from recycled bottles after the war</td><td>Glass studios across the main island; Okinawa World</td></tr>
    <tr><th scope="row">Shisa</th><td>Lion-dog guardians placed on roofs and gateposts</td><td>Painting and clay classes in Naha and Yomitan</td></tr>
  </tbody>
</table></div>

<h2 id="music">Music and dance</h2>
<p>Look out for the sanshin, Okinawa's three-stringed instrument, at live-music bars in Naha, and Eisa drum dancing at festivals and at <a href="/south/okinawa-world/">Okinawa World</a>. Some tours combine a bingata workshop visit with a Ryukyuan dance performance.</p>
<div class="book">
  <h3>Book a culture experience</h3>
  <p><!-- TP oig-culture-klook --><a href="https://klook.tpx.lu/44J7QPFl" {AFF}>Karate experiences on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20karate&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20culture&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>Culture experiences on Viator</a></p>
</div>
<p class="see-also">More culture: <a href="/things-to-do/karate/">karate</a>, <a href="/south/ryukyu-glass-village/">Ryukyu Glass Village</a> and <a href="/things-to-do/awamori/">awamori distilleries</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa the birthplace of karate?", "Yes. Karate developed in Okinawa during the Ryukyu Kingdom era."),
    ("Where can I try karate in Okinawa?", "The Okinawa Karate Kaikan in Tomigusuku offers beginner experiences and helps visitors find dojos."),
    ("What is bingata?", "A traditional Okinawan stencil-dyeing technique producing brightly coloured cloth, once worn by royalty."),
],
"sources": [
    ("Veltra: tile-breaking at Okinawa Karate Kaikan", "https://www.veltra.com/en/a_4sstj33n7e5d-break-a-tile-experience-in-okinawa-with-expert-guidance"),
    ("Trip to Japan: karate in Okinawa (dojo etiquette)", "https://www.triptojapan.com/blog/karate-in-okinawa"),
    ("Veltra: bingata workshop and Ryukyuan dance", "https://www.veltra.com/en/a_fdjhtnnn330a-okinawa-cultural-experience-with-bingata-workshop-and"),
    ("Royal Park Hotels: Ryukyu bingata", "https://www.royalparkhotels.co.jp/en/ic/naha/news/k17p6d4cd48l/index.html"),
    ("Jeepe: central Okinawa (Yachimun no Sato)", "https://www.jeepe.jp/en/articles/okinawa-central-onna-yomitan-chatan-2159"),
],
"related": ["/naha/", "/south/okinawa-world/", "/things-to-do/festivals-and-events/"],
},


# ------------------------------------------------------------ SEFA-UTAKI
{
"path": "/south/sefa-utaki/",
"title": "Sefa-utaki and Kudaka Island: Okinawa's Most Sacred Sites | Okinawa Island Guide",
"h1": "Sefa-utaki and Kudaka Island",
"kicker": "Main island",
"description": "How to visit Sefa-utaki, the Ryukyu Kingdom's most sacred site (&yen;300, UNESCO-listed), and nearby Kudaka Island, the 'island of the gods': hours, closed days, etiquette and the ferry from Azama Port.",
"lead": "Sefa-utaki, in Nanjo on the south-east coast, was the most sacred place in the Ryukyu Kingdom and is part of Okinawa's UNESCO World Heritage listing. It's a forest of rock formations and worship spots rather than a building, reached on stone paths about 45 minutes by car from central Naha. Adults pay &yen;300. From the nearby Azama Port, a 15 to 25-minute ferry crosses to Kudaka Island, which in Ryukyu belief is where the gods first came down.",
"checked": "2026-11-28",
"facts": [
    ("Entry", "&yen;300 adults, &yen;150 children"),
    ("Hours", "9:00&ndash;18:00 Mar&ndash;Oct; 9:00&ndash;17:30 Nov&ndash;Feb"),
    ("Closed", "Six days a year for rituals"),
    ("Kudaka ferry", "15&ndash;25 min from Azama Port"),
],
"body": """
<h2 id="sefa">Sefa-utaki</h2>
<p>Utaki are Okinawa's sacred natural places of prayer, and Sefa-utaki was the most important of them all. In the kingdom's time, men outside the royal family could not enter, and even male royals had to dress as women to do so. A stone-paved path leads through the forest past six worship areas to Sangui, a dramatic triangular gap between two huge rocks, with a view out to Kudaka Island.</p>
<ul>
  <li><strong>Tickets</strong> are sold at the Nanjo City Regional Product Centre (Midori no Yakata Sefa), a short walk from the site, where you also watch a short introductory video.</li>
  <li><strong>Hours:</strong> 9:00 to 18:00 from March to October and 9:00 to 17:30 from November to February; last entry 30 minutes before closing.</li>
  <li><strong>Closed days:</strong> the site closes for six days a year for rituals, set by the lunar calendar. In 2026 it closed on 15&ndash;17 June and 9&ndash;11 November. Check the official site before you go.</li>
</ul>

<h2 id="etiquette">How to visit respectfully</h2>
<ul>
  <li>Stay on the paths and don't enter roped-off areas.</li>
  <li>Don't climb, touch or remove rocks and stones; they're sacred objects.</li>
  <li>Don't eat, drink or leave anything behind, and keep your voice down.</li>
  <li>Wear comfortable shoes; the stone paths can be slippery after rain.</li>
</ul>
<p>See also our <a href="/plan/etiquette/">Okinawa etiquette guide</a>.</p>

<h2 id="kudaka">Kudaka Island</h2>
<p>Kudaka is a small, flat island off the coast near Sefa-utaki, reached by ferry from Azama Port: about 15 minutes by express boat and 25 minutes by the regular ferry. It's best explored by rented bicycle. Much of the island is sacred: don't enter utaki or places of worship, keep to the roads, don't take home stones, sand or coral, and dress modestly in the village.</p>

<h2 id="getting-there">Getting there</h2>
<p>Sefa-utaki is about 45 minutes by car from central Naha; buses run but usually need a change in Nanjo. Several half-day tours from Naha include it, and it combines well with <a href="/south/okinawa-world/">Okinawa World</a> and the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a>.</p>
<div class="book">
  <h3>Sefa-utaki and southern Okinawa tours</h3>
  <p><a href="https://klook.tpx.lu/zzGgPcU9" {AFF}>Sefa-utaki tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Sefa%20Utaki&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is Sefa-utaki?", "&yen;300 for adults and &yen;150 for children, bought at the Nanjo City Regional Product Centre nearby."),
    ("Is Sefa-utaki ever closed?", "Yes, for six days a year for rituals; in 2026 that was 15&ndash;17 June and 9&ndash;11 November."),
    ("How do you get to Kudaka Island?", "By ferry from Azama Port in Nanjo: about 15 minutes by express boat or 25 minutes by the regular ferry."),
],
"sources": [
    ("Sefa-utaki (official, Nanjo City)", "https://sefa.okinawa/en/"),
    ("Nanjo City: Sefa-utaki guide (PDF)", "https://okinawa-nanjo.jp/sefa/pdf/2025_002.pdf"),
    ("Visit Okinawa Japan: Sefa Utaki (official)", "https://visitokinawajapan.com/?p=1782"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Jeepe: Kudaka Island etiquette", "https://www.jeepe.jp/en/articles/kudaka-island-guide-2301"),
    ("japan-guide.com: Sefa Utaki (access)", "https://www.japan-guide.com/e/e7124.html"),
],
"related": ["/south/okinawa-world/", "/things-to-do/ryukyu-castles/", "/plan/etiquette/"],
},

# ------------------------------------------------------------ EAST COAST ISLANDS
{
"path": "/central/east-coast-islands/",
"title": "Kaichu-doro and Okinawa's East Coast Islands: Henza, Hamahiga, Miyagi, Ikei | Okinawa Island Guide",
"h1": "Kaichu-doro and the east coast islands",
"kicker": "Main island",
"description": "A drive along the Kaichu-doro sea road in Uruma to Henza, Hamahiga, Miyagi and Ikei islands: beaches, the sacred Amamichu site, viewpoints and Katsuren Castle.",
"lead": "On Okinawa's east coast, the Kaichu-doro, a road about 5 km long built across the sea, links the Katsuren Peninsula in Uruma to Henza Island. Bridges carry on to Hamahiga, Miyagi and Ikei islands, so you can drive across four islands in an afternoon. Highlights are the turquoise shallows along the sea road, the sacred Amamichu site on Hamahiga, and Ikei Beach. It's about an hour's drive from Naha, and you'll want a car.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 1 hour by car"),
    ("Sea road", "About 4.7&ndash;5 km"),
    ("Islands", "Henza, Hamahiga, Miyagi, Ikei"),
    ("Nearby", "Katsuren Castle (UNESCO)"),
],
"body": """
<h2 id="kaichudoro">The Kaichu-doro</h2>
<p>The Kaichu-doro (&ldquo;road through the sea&rdquo;) crosses shallow, turquoise water from the Katsuren Peninsula to Henza Island. Halfway along there's a rest area with a beach, a souvenir shop, a restaurant with sea views and a small sea culture museum. The water either side is popular with windsurfers.</p>

<h2 id="islands">The islands</h2>
<ul>
  <li><strong>Henza:</strong> the gateway island, linked by bridges to the others.</li>
  <li><strong>Hamahiga:</strong> about 7 km around, with two traditional villages (Hama and Higa) and two sacred sites linked to Ryukyu creation myths: Amamichu, a rocky islet that may be cut off at high tide, and Shirumichu, a cave shrine at the top of 108 stone steps.</li>
  <li><strong>Miyagi:</strong> viewpoints over the sea and hidden beaches.</li>
  <li><strong>Ikei:</strong> the end of the road, with Ikei Beach and Odomari Beach.</li>
</ul>
<p>Treat Amamichu and Shirumichu as places of worship: keep quiet, don't climb on anything, and check the tide before crossing to Amamichu.</p>

<h2 id="katsuren">Katsuren Castle</h2>
<p>On the way, stop at Katsuren Castle, a UNESCO-listed castle on a cliff with sweeping sea views. Tickets (&yen;600 adults) are sold at Amawari Park at the foot of the castle, which has a museum and a free electric cart up to the ruins. See <a href="/things-to-do/ryukyu-castles/">Ryukyu castles</a>.</p>

<h2 id="getting-there">Getting there</h2>
<p>From Naha, take the Okinawa Expressway to Okinawa-Kita interchange and follow signs to Uruma and the Kaichu-doro; Hamahiga is about 40 minutes from the interchange. Buses are limited, so a <a href="/plan/car-rental/">rental car</a> is the practical way to do it. Tsuken Island, a farming island known for carrots, is a 30-minute express boat from Heshikiya Port nearby.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is the Kaichu-doro?", "About 4.7 to 5 km, from the Katsuren Peninsula to Henza Island."),
    ("Can you drive to Hamahiga Island?", "Yes, across the Kaichu-doro and the Hamahiga Bridge from Henza."),
],
"sources": [
    ("Japan Experience: Yokatsu Islands", "https://www.japan-experience.com/all-about-japan/okinawa/attractions-excursions/yokatsu-islands"),
    ("Jeepe: Hamahiga Island guide", "https://www.jeepe.jp/en/articles/hamahiga-island-guide-1600"),
    ("Visit Okinawa Japan: Henza Island (official)", "https://visitokinawajapan.com/destinations/okinawa-main-island/central-okinawa-main-island/henza-island"),
    ("GLT Japan: Katsuren Castle ruins", "https://www.gltjp.com/en/directory/item/15497/"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/things-to-do/ryukyu-castles/", "/central/okinawa-city-koza/", "/plan/car-rental/"],
},

# ------------------------------------------------------------ CASTLES
{
"path": "/things-to-do/ryukyu-castles/",
"title": "Ryukyu Castles (Gusuku) of Okinawa: UNESCO Sites Guide | Okinawa Island Guide",
"h1": "Okinawa's Ryukyu castles (gusuku)",
"kicker": "Things to do",
"description": "A guide to Okinawa's UNESCO-listed Ryukyu sites: Shuri, Nakijin, Zakimi, Katsuren and Nakagusuku castles, plus Tamaudun, Sefa-utaki and Shikinaen, with prices, hours and a suggested route.",
"lead": "Okinawa's gusuku are the stone castles of the Ryukyu era, with gracefully curving limestone walls quite unlike mainland Japanese castles. Nine sites, including five castles, make up the UNESCO World Heritage listing 'Gusuku Sites and Related Properties of the Kingdom of Ryukyu', inscribed in 2000. The castles are Shuri in Naha, Nakijin in the north, Zakimi in Yomitan, Katsuren in Uruma and Nakagusuku in the centre of the island.",
"checked": "2026-11-28",
"facts": [
    ("UNESCO since", "2000"),
    ("Castles", "Shuri, Nakijin, Zakimi, Katsuren, Nakagusuku"),
    ("Other sites", "Tamaudun, Sefa-utaki, Shikinaen, Sonohyan-utaki"),
    ("Free", "Zakimi Castle ruins"),
],
"body": """
<h2 id="castles">The five castles</h2>
<div class="table-wrap"><table>
  <caption>Okinawa's UNESCO-listed castles</caption>
  <thead><tr><th scope="col">Castle</th><th scope="col">Area</th><th scope="col">Entry (adults)</th><th scope="col">Known for</th></tr></thead>
  <tbody>
    <tr><th scope="row"><a href="/naha/shuri-castle/">Shuri</a></th><td>Naha</td><td>&yen;1,000 (paid area)</td><td>The royal palace; main hall reopened Nov 2026</td></tr>
    <tr><th scope="row"><a href="/north/motobu/#nakijin">Nakijin</a></th><td>Motobu Peninsula</td><td>Paid (check current price)</td><td>Walls about 1.5 km long; early cherry blossoms</td></tr>
    <tr><th scope="row">Zakimi</th><td>Yomitan</td><td>Free</td><td>Elegant curved walls and sea views</td></tr>
    <tr><th scope="row">Katsuren</th><td>Uruma (east coast)</td><td>&yen;600 (with Amawari Park)</td><td>Clifftop ruins with views over the sea</td></tr>
    <tr><th scope="row">Nakagusuku</th><td>Central (Kitanakagusuku)</td><td>Paid</td><td>Some of the best-preserved original stonework</td></tr>
  </tbody>
</table></div>

<h2 id="other">The other UNESCO sites</h2>
<ul>
  <li><a href="/naha/shuri-castle/"><strong>Tamaudun</strong></a>, the royal mausoleum near Shuri Castle (&yen;300).</li>
  <li><strong>Sonohyan-utaki Stone Gate</strong>, a royal prayer gate in the Shuri Castle grounds (free).</li>
  <li><a href="/naha/shuri-castle/"><strong>Shikinaen</strong></a>, the royal garden villa in Naha (&yen;400; closed Wednesdays).</li>
  <li><a href="/south/sefa-utaki/"><strong>Sefa-utaki</strong></a>, the kingdom's most sacred site (&yen;300).</li>
</ul>

<h2 id="route">Seeing them</h2>
<p>Shuri, Tamaudun, Shikinaen and Sonohyan-utaki are all in Naha. Nakagusuku is about 20 minutes from central Naha by expressway, and Katsuren is on the way to the <a href="/central/east-coast-islands/">east coast islands</a>. Zakimi fits into a day on the west coast with <a href="/central/yomitan/">Yomitan</a>, and Nakijin into a trip to the <a href="/north/motobu/">Motobu Peninsula</a>. Several castles still contain active places of worship, so please be respectful.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How many castles in Okinawa are UNESCO World Heritage Sites?", "Five: Shuri, Nakijin, Zakimi, Katsuren and Nakagusuku, part of a nine-site listing inscribed in 2000."),
    ("Which Okinawa castle is free?", "Zakimi Castle ruins in Yomitan has no entry fee."),
],
"sources": [
    ("GLT Japan: Katsuren Castle ruins", "https://www.gltjp.com/en/directory/item/15497/"),
    ("japan-guide.com: Nakagusuku Castle ruins", "https://www.japan-guide.com/e/e7107.html"),
    ("japan-guide.com: Zakimi Castle ruins", "https://www.japan-guide.com/e/e7122.html"),
    ("Okinawa Island Guide (oki-islandguide.com): historic spots", "https://www.oki-islandguide.com/attractions_categories/at_historic-spots"),
    ("Jeepe: Okinawa power spots and utaki (UNESCO 2000)", "https://www.jeepe.jp/en/articles/okinawa-utaki-power-spots-2162"),
],
"related": ["/naha/shuri-castle/", "/south/sefa-utaki/", "/central/east-coast-islands/"],
},

# ------------------------------------------------------------ KOURI
{
"path": "/north/kouri-island/",
"title": "Kouri Island Guide: Kouri Bridge, Heart Rock and Beaches | Okinawa Island Guide",
"h1": "Kouri Island",
"kicker": "Main island",
"description": "How to visit Kouri Island in northern Okinawa: the free 1,960 m Kouri Bridge, Tinu Beach's Heart Rock, Kouri Ocean Tower's 82 m views, beaches and sea urchin dishes.",
"lead": "Kouri Island is a small, round island off the Motobu Peninsula, reached by the 1,960 m Kouri Bridge, which is free and runs over shallow, turquoise water. It's one of the most photographed drives in Okinawa. On the island, look for the Heart Rock at Tinu Beach, take in the view from the 82 m Kouri Ocean Tower, and try the island's sea urchin. It's about 20 minutes from Nakijin Castle and easy to combine with Churaumi Aquarium.",
"checked": "2026-11-28",
"facts": [
    ("Kouri Bridge", "1,960 m, free"),
    ("Ocean Tower", "82 m above sea level"),
    ("Famous for", "Heart Rock, sea urchin"),
    ("Near", "Nakijin, Churaumi Aquarium"),
],
"body": """
<h2 id="bridge">Kouri Bridge</h2>
<p>The Kouri Bridge opened in 2005 and links Yagaji Island to Kouri Island across 1,960 m of shallow sea. It's free to cross. For photos, stop at the car parks and beaches at either end.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong>Tinu Beach and the Heart Rock:</strong> two rocks that look like a heart from the right angle, on the north shore.</li>
  <li><strong>Kouri Ocean Tower:</strong> views over the bridge and sea from 82 m, plus a small island museum and shell collection; an automated cart takes you up from the car park.</li>
  <li><strong>Kouri Beach,</strong> right by the bridge, for a swim in season.</li>
  <li><strong>Sea urchin (uni):</strong> a local speciality, served at restaurants around the island.</li>
</ul>
<div class="book">
  <h3>Kouri Island tickets and tours</h3>
  <p><a href="https://klook.tpx.lu/9KasyA3W" {AFF}>Kouri Ocean Tower on Klook</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>Northern day tours on KKday</a></p>
</div>

<h2 id="getting-there">Getting there</h2>
<p>Kouri is in Nakijin village, on the north side of the Motobu Peninsula, roughly 2 hours by car from Naha Airport and about 20 minutes from Nakijin Castle. Many northern day tours from Naha stop here. See the <a href="/north/motobu/">Motobu Peninsula guide</a> and <a href="/plan/day-trips-from-naha/">day trips from Naha</a>.</p>
<p class="book">Staying over? Compare places to stay near Kouri Island on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Kouri Island, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("Is the Kouri Bridge free?", "Yes, the 1,960 m bridge has no toll."),
    ("Where is the Heart Rock on Kouri Island?", "At Tinu Beach on the island's north shore."),
],
"sources": [
    ("Nakijin Village: tourist guidebook (PDF)", "https://www.nakijinson.jp/images/pamphlet/guide_book_en.pdf"),
    ("Kouri Ocean Tower: tickets (official booking)", "https://book.kouri-oceantower.com/products/82838078-2f0c-5aad-a9ac-c7e89f40df89?lng=en-US"),
    ("Wanderlog: Kouri Bridge (opened 2005)", "https://wanderlog.com/list/geoMap/1405/nakijin-son-map"),
    ("Jeepe: Nakijin Castle to Kouri (drive time)", "https://www.jeepe.jp/en/articles/nakijin-castle-ruins-guide-1688"),
],
"related": ["/north/motobu/", "/north/churaumi-aquarium/", "/north/nago/"],
},

# ------------------------------------------------------------ NAGO
{
"path": "/north/nago/",
"title": "Nago Travel Guide: Gateway to Northern Okinawa | Okinawa Island Guide",
"h1": "Nago: gateway to northern Okinawa",
"kicker": "Main island",
"description": "A guide to Nago, the main town of northern Okinawa: Nago Pineapple Park, Nago Castle Park's cherry blossoms, the Orion beer brewery, Junglia and access to Yanbaru and Motobu.",
"lead": "Nago is the main town of northern Okinawa and a practical base for Churaumi Aquarium, Kouri Island, Junglia and the Yanbaru forest. Its own sights include Nago Pineapple Park (adults &yen;1,500), Nago Castle Park, one of Japan's top 100 cherry blossom spots, and the Orion beer brewery. Express buses from Naha Airport stop at Nago Bus Terminal.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 1 h 30 min by car"),
    ("Pineapple Park", "&yen;1,500 adults; 10:00&ndash;18:00"),
    ("Cherry blossoms", "Nago Castle Park, late January"),
    ("Base for", "Yanbaru, Kouri, Junglia"),
],
"body": """
<h2 id="do">Things to do in Nago</h2>
<ul>
  <li><strong>Nago Pineapple Park:</strong> ride a pineapple-shaped cart through the plantation, see a dinosaur area and try pineapple sweets and wine. Open 10:00 to 18:00 (last entry 17:30); adult tickets &yen;1,500.</li>
  <li><strong>Nago Castle Park:</strong> about 2,000 kanhizakura trees bloom in late January, with a festival on the last weekend of the month. See <a href="/things-to-do/cherry-blossoms/">cherry blossoms</a>.</li>
  <li><strong>Orion Happy Park:</strong> the Orion beer brewery, with tours and tastings (book ahead).</li>
  <li><strong><a href="/north/junglia/">Junglia</a>,</strong> the jungle theme park, on the edge of Yanbaru.</li>
</ul>

<h2 id="base">Nago as a base</h2>
<p>From Nago, Kouri Island is about 25 minutes by car, Churaumi Aquarium a little further, and the Yanbaru forest and Cape Hedo to the north. Staying here saves you the long drive from Naha. See <a href="/where-to-stay/#north">where to stay</a>.</p>
<div class="book">
  <h3>Nago tickets</h3>
  <p><a href="https://klook.tpx.lu/aUCJEGln" {AFF}>Nago Pineapple Park on Klook</a> &middot; <a href="https://klook.tpx.lu/xDiNkqQW" {AFF}>Junglia on Klook</a></p>
</div>

<h2 id="getting-there">Getting there</h2>
<p>Drive up the Okinawa Expressway to its northern end at Kyoda, then on to Nago. By bus, express routes such as 111 and the Yanbaru Express run from Naha Airport to Nago Bus Terminal. See <a href="/plan/getting-around/">getting around</a>.</p>
<p class="book">Staying over? Compare hotels in Nago on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Nago, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How much is Nago Pineapple Park?", "Adult tickets are &yen;1,500, with discounts for booking online."),
    ("Is Nago a good base in Okinawa?", "Yes, for the north: Kouri Island, Churaumi Aquarium, Junglia and Yanbaru are all within reach."),
],
"sources": [
    ("Nago Pineapple Park: tickets (official booking)", "https://book-en.nagopine.com"),
    ("Veltra: Nago Pineapple Park hours", "https://www.veltra.com/en/a_32yyjzrye8t3-nago-pineapple-park-a-fun-pineapple-attraction-for-all-ages"),
    ("JAL Japan Travel: Nago Cherry Blossom Festival", "https://jal.japantravel.com/okinawa/nago-cherry-blossom-festival/60938"),
    ("japan-guide.com: Nakijin Castle (bus routes)", "https://www.japan-guide.com/e/e7110.html"),
],
"related": ["/north/yanbaru/", "/north/kouri-island/", "/north/junglia/"],
},

# ------------------------------------------------------------ ITOMAN
{
"path": "/south/itoman/",
"title": "Itoman and the South Coast: Fish Market, Beaches and Snorkelling | Okinawa Island Guide",
"h1": "Itoman and the south coast",
"kicker": "Main island",
"description": "A guide to Itoman at the southern tip of Okinawa: the Umanchu fish market, Odo Coast snorkelling, Bibi Beach, the peace memorials and Cape Kyan, 30 minutes from Naha Airport.",
"lead": "Itoman is a fishing town at the southern tip of Okinawa's main island, about 30 minutes from Naha Airport. Come for fresh seafood at the Umanchu fish market, quiet snorkelling at Odo Coast and the beaches along the south coast. Itoman is also home to Peace Memorial Park and the Himeyuri Peace Museum, so many visitors combine the coast with the Battle of Okinawa memorials.",
"checked": "2026-11-28",
"facts": [
    ("From Naha Airport", "About 30 minutes"),
    ("Eat", "Umanchu fish market"),
    ("Snorkel", "Odo Coast"),
    ("Also here", "Peace Memorial Park, Himeyuri"),
],
"body": """
<h2 id="do">Things to do</h2>
<ul>
  <li><strong>Umanchu Market (Itoman fish market):</strong> the local fishing co-operative's market, with fresh fish, sashimi and seafood bowls.</li>
  <li><strong>Odo Coast:</strong> rocky coves with good snorkelling and few crowds, but limited facilities and often rough water. Go with a guide if you're not experienced.</li>
  <li><strong>Bibi Beach and Toyosaki:</strong> man-made beaches with swimming areas in season, close to the airport.</li>
  <li><strong><a href="/south/battle-of-okinawa-peace-memorials/">Peace Memorial Park and the Himeyuri Peace Museum</a>:</strong> Okinawa's most important war memorials.</li>
</ul>

<h2 id="combine">Combining the south</h2>
<p>A day in the south can take in Itoman, the peace memorials, <a href="/south/okinawa-world/">Okinawa World</a> and <a href="/south/sefa-utaki/">Sefa-utaki</a>. Distances are short, but a car makes it much easier. See <a href="/plan/day-trips-from-naha/">day trips from Naha</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is Itoman known for?", "Its fishing heritage and fish market, the south-coast beaches and snorkelling, and the Battle of Okinawa memorials."),
    ("How far is Itoman from Naha Airport?", "About 30 minutes by car."),
],
"sources": [
    ("japan-guide.com: Okinawa Honto beaches and Odo Kaigan", "https://www.japan-guide.com/e/e7119.html"),
    ("Expedia: Itoman Fishing Cooperative Fish Center", "https://www.expedia.co.th/en/Itoman-Fishing-Cooperative-Fish-Center.d553248635946846332.Attraction"),
    ("Himeyuri Peace Museum: access (official)", "https://www.himeyuri.or.jp/info-2/"),
],
"related": ["/south/battle-of-okinawa-peace-memorials/", "/south/okinawa-world/", "/south/sefa-utaki/"],
},

# ------------------------------------------------------------ YOMITAN
{
"path": "/central/yomitan/",
"title": "Yomitan Guide: Zakimi Castle, Pottery Village and Cape Zanpa | Okinawa Island Guide",
"h1": "Yomitan",
"kicker": "Main island",
"description": "A guide to Yomitan on Okinawa's west coast: the free UNESCO Zakimi Castle ruins, Yachimun no Sato pottery village, Cape Zanpa, Zampa Beach and the original beni imo tart shop.",
"lead": "Yomitan is a village on Okinawa's west coast, about an hour from Naha, between Chatan and Onna. It's home to Zakimi Castle, a free UNESCO-listed castle with beautifully curved walls, Yachimun no Sato, a pottery village with kilns and studios, and Cape Zanpa, a lighthouse on dramatic cliffs. Zampa Beach and the Okashigoten main store, where beni imo tarts are made, are nearby.",
"checked": "2026-11-28",
"facts": [
    ("From Naha", "About 1 hour by car"),
    ("Zakimi Castle", "Free, UNESCO-listed"),
    ("Crafts", "Yachimun no Sato pottery"),
    ("Sunset", "Cape Zanpa"),
],
"body": """
<h2 id="do">Things to do</h2>
<ul>
  <li><strong>Zakimi Castle ruins:</strong> one of the five UNESCO-listed castles, built in the 15th century, with elegant arched gates and views to the sea. Free to enter. The Yuntanza Museum is next door.</li>
  <li><strong>Yachimun no Sato:</strong> a village of potters, with traditional climbing kilns and studios selling Okinawan pottery.</li>
  <li><strong>Cape Zanpa:</strong> a white lighthouse on high cliffs, a good sunset stop.</li>
  <li><strong>Zampa Beach:</strong> a free beach with a set swimming area from April to October. See <a href="/things-to-do/beaches/">beaches</a>.</li>
  <li><strong>Okashigoten Yomitan main store:</strong> watch beni imo tarts being made. See <a href="/things-to-do/shopping-and-souvenirs/">souvenirs</a>.</li>
</ul>
<p>Yomitan sits between <a href="/central/chatan/">Chatan</a> and <a href="/central/onna/">Onna</a>, so it fits easily into a west-coast day. See also <a href="/things-to-do/ryukyu-castles/">Ryukyu castles</a> and <a href="/things-to-do/ryukyu-culture-experiences/">culture experiences</a>.</p>
<p class="book">Staying over? Compare hotels in Yomitan on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Yomitan, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("Is Zakimi Castle free?", "Yes, the castle ruins have no entry fee."),
    ("How far is Yomitan from Naha?", "About an hour by car, around 25 km north."),
],
"sources": [
    ("japan-guide.com: Zakimi Castle ruins", "https://www.japan-guide.com/e/e7122.html"),
    ("Jeepe: central Okinawa, Onna, Yomitan and Chatan", "https://www.jeepe.jp/en/articles/okinawa-central-onna-yomitan-chatan-2159"),
    ("Hoshino Resorts: Okashigoten Yomitan main store", "https://hoshinoresorts.com/en/guide/area/kyushuokinawa/okinawa/okinawa-island/okinawa-omiyage"),
    ("japan-guide.com: Okinawa Honto beaches", "https://www.japan-guide.com/e/e7119.html"),
],
"related": ["/central/onna/", "/central/chatan/", "/things-to-do/ryukyu-castles/"],
},

# ------------------------------------------------------------ GINOWAN
{
"path": "/central/ginowan/",
"title": "Ginowan: Tropical Beach and Seaside Park | Okinawa Island Guide",
"h1": "Ginowan",
"kicker": "Main island",
"description": "A guide to Ginowan between Naha and Chatan: Tropical Beach's netted swimming area, Ginowan Seaside Park, the marina and the Okinawa Convention Center.",
"lead": "Ginowan is a city on the west coast between Naha and Chatan. For visitors, the draw is Ginowan Seaside Park, with Tropical Beach, a calm, man-made city beach with a netted swimming area, a barbecue area and about 600 m of white sand. The swimming season runs from about late April to the end of October. It's a quick, easy beach stop if you're staying in Naha or Chatan.",
"checked": "2026-11-28",
"facts": [
    ("Beach", "Tropical Beach (free)"),
    ("Swimming season", "Late April to 30 October"),
    ("Facilities", "Nets, showers, barbecue area"),
    ("Between", "Naha and Chatan"),
],
"body": """
<h2 id="beach">Tropical Beach</h2>
<p>Tropical Beach sits in Ginowan Seaside Park next to the Okinawa Convention Center and the marina. It's free, with a netted swimming area in season, toilets and showers, and a popular barbecue area (book or rent equipment on site). Weekends in summer get busy.</p>

<h2 id="more">More in Ginowan</h2>
<ul>
  <li><strong>Ginowan Seaside Park:</strong> green space along the water, with walking paths and seasonal events, including fireworks.</li>
  <li><strong>Ginowan Marina:</strong> the prefecture's largest marina, with boat trips and water sports.</li>
</ul>
<p>Ginowan is a short drive from <a href="/central/chatan/">Chatan's American Village</a>, so the two pair well for a beach-and-sunset afternoon. See also <a href="/things-to-do/beaches/">Okinawa's best beaches</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Tropical Beach in Ginowan free?", "Yes, entry is free; some facilities, such as barbecue equipment, cost extra."),
    ("When can you swim at Tropical Beach?", "From about late April to 30 October."),
],
"sources": [
    ("Okinawa MICE: Ginowan Tropical Beach (swim season)", "https://mice.okinawastory.jp/en/en-contents/after-mice/c-279/?lang=cn"),
    ("Activity Japan: the sea in Ginowan", "https://en.activityjapan.com/feature/ginowan-sea"),
    ("Okinawanderer: Tropical Beach", "https://www.okinawanderer.com/?p=5080"),
],
"related": ["/central/chatan/", "/things-to-do/beaches/", "/where-to-stay/"],
},

# ------------------------------------------------------------ KOZA
{
"path": "/central/okinawa-city-koza/",
"title": "Koza (Okinawa City): Live Music, Gate 2 Street and Eisa | Okinawa Island Guide",
"h1": "Koza (Okinawa City)",
"kicker": "Main island",
"description": "A guide to Koza in Okinawa City: live music on Gate 2 Street, Koza Music Town, the Eisa Museum and Zento Eisa Festival, Okinawan-American food and nightlife.",
"lead": "Koza, the heart of Okinawa City in the centre of the main island, is Okinawa's music town. Its bars and live houses, many on Gate 2 Street, mix rock, blues, Latin and Okinawan folk music, a scene that grew up in the 1960s and 70s. Koza Music Town hosts concerts and has a visitor information centre, and every September the city stages the Okinawa Zento Eisa Festival.",
"checked": "2026-11-28",
"facts": [
    ("Known for", "Live music, Eisa, nightlife"),
    ("Main street", "Gate 2 Street"),
    ("Hub", "Koza Music Town"),
    ("Festival", "Zento Eisa (September)"),
],
"body": """
<h2 id="music">Live music and nightlife</h2>
<p>Gate 2 Street is the centre of Koza's nightlife, lined with bars, live houses and restaurants serving Okinawan-American food. The area's music scene took off in the 1960s and 70s and is still varied: rock, blues, country, Latin and Okinawan folk with the sanshin. Most music starts late in the evening.</p>

<h2 id="music-town">Koza Music Town</h2>
<p>Koza Music Town hosts concerts and events, many of them free, and the Koza Information Center on the ground floor. Okinawa City's tourism association also runs walking tours from here, including the area's post-war history.</p>

<h2 id="eisa">Eisa</h2>
<p>Okinawa City is the home of Eisa, the drum dance performed around Obon. The <a href="/things-to-do/festivals-and-events/">Okinawa Zento Eisa Festival</a> fills the city in mid-September, and the Eisa Museum holds regular performances.</p>

<h2 id="history">History</h2>
<p>Koza grew up next to Kadena Air Base, and the small Histreet museum on Gate 2 Street tells the story of the 27 years when Okinawa was under US administration. It's a good introduction before an evening out.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is Koza known for?", "Live music, the Eisa drum dance and the nightlife on Gate 2 Street."),
    ("When is the Zento Eisa Festival?", "Usually in mid-September, the weekend after Obon."),
],
"sources": [
    ("Visit Okinawa Japan: Koza (official)", "https://visitokinawajapan.com/destinations/okinawa-main-island/central-okinawa-main-island/koza/"),
    ("Visit Okinawa Japan: nightlife in Koza (official)", "https://visitokinawajapan.com/?p=5833"),
    ("Koza Web: Gate 2 Street", "https://en.kozaweb.jp/featurePages/show/41"),
    ("Okinawa MICE: Okinawa City tourism tours", "https://mice.okinawastory.jp/en/en-contents/contents-all/c-23181/?lang=ko"),
    ("JAL Japan Travel: Okinawa Zento Eisa Festival", "https://jal.japantravel.com/okinawa/okinawa-zento-eisa-festival-2025/70117"),
],
"related": ["/things-to-do/festivals-and-events/", "/central/east-coast-islands/", "/things-to-do/ryukyu-culture-experiences/"],
},

# ------------------------------------------------------------ SMALL YAEYAMA
{
"path": "/islands/small-yaeyama-islands/",
"title": "Kohama, Kuroshima, Hateruma and Yonaguni: The Smaller Yaeyama Islands | Okinawa Island Guide",
"h1": "The smaller Yaeyama islands",
"kicker": "Islands",
"description": "A guide to Okinawa's smaller Yaeyama islands: Kohama, Kuroshima, Hateruma (Japan's southernmost inhabited island) and Yonaguni (the westernmost), with ferries and flights from Ishigaki.",
"lead": "Beyond Taketomi and Iriomote, the Yaeyama Islands include several quieter islands reached from Ishigaki. Kohama and Kuroshima are 25 to 30 minutes away by fast ferry and are easy day trips by bicycle. Hateruma, Japan's southernmost inhabited island, is about an hour by fast ferry and known for its starry skies. Yonaguni, Japan's westernmost island, is a 30-minute flight from Ishigaki and famous among divers.",
"checked": "2026-11-28",
"facts": [
    ("Kohama", "About 25&ndash;30 min by fast ferry"),
    ("Kuroshima", "About 25&ndash;30 min by fast ferry"),
    ("Hateruma", "About 1 h by fast ferry"),
    ("Yonaguni", "30 min flight from Ishigaki"),
],
"body": """
<h2 id="compare">At a glance</h2>
<div class="table-wrap"><table>
  <caption>The smaller Yaeyama islands</caption>
  <thead><tr><th scope="col">Island</th><th scope="col">Getting there from Ishigaki</th><th scope="col">Known for</th></tr></thead>
  <tbody>
    <tr><th scope="row">Kohama</th><td>Fast ferry, about 25&ndash;30 min</td><td>A hilly island with a big resort, quiet beaches and sea turtles offshore</td></tr>
    <tr><th scope="row">Kuroshima</th><td>Fast ferry, about 25&ndash;30 min; a few sailings a day</td><td>A flat &ldquo;cow island&rdquo; with more cattle than people; best by bicycle</td></tr>
    <tr><th scope="row">Hateruma</th><td>Fast ferry, about 1 h (often cancelled in rough seas); also flights</td><td>Japan's southernmost inhabited island, starry skies, the southernmost-point monument</td></tr>
    <tr><th scope="row">Yonaguni</th><td>Flight about 30 min (also from Naha); ferry about 4 h</td><td>Japan's westernmost island; hammerhead sharks and underwater rock formations for divers; Yonaguni horses</td></tr>
  </tbody>
</table></div>

<h2 id="kohama">Kohama</h2>
<p>Kohama is hilly, so rent an electric bicycle at the port (about &yen;550 an hour when we checked). It's quiet outside the resort, with good snorkelling and viewpoints over the surrounding lagoon.</p>

<h2 id="kuroshima">Kuroshima</h2>
<p>Flat and rural, Kuroshima is easy to cycle in a few hours. Ferries are less frequent than to Taketomi, so check return times.</p>

<h2 id="hateruma">Hateruma</h2>
<p>Hateruma has fewer than 500 residents and is the closest of the Yaeyama islands to the Southern Cross, which makes it a favourite for stargazing. The long fast-ferry crossing is one of the first to be cancelled when the sea is rough, so allow a spare day.</p>

<h2 id="yonaguni">Yonaguni</h2>
<p>Yonaguni is Japan's westernmost point, closer to Taiwan than to Okinawa's main island. Flights from Ishigaki take about 30 minutes; there's also a daily flight from Naha (about 1 h 15 min). Cycling around the island takes three to four hours, and an electric bicycle is recommended for the hills.</p>

<p>See also <a href="/islands/ishigaki/">Ishigaki</a>, <a href="/islands/taketomi/">Taketomi</a> and <a href="/islands/iriomote/">Iriomote</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the southernmost inhabited island in Japan?", "Hateruma, about an hour by fast ferry from Ishigaki."),
    ("How do you get to Yonaguni?", "By a 30-minute flight from Ishigaki or a daily flight from Naha; a ferry from Ishigaki takes about 4 hours."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("japan-guide.com: getting to the Yaeyama Islands", "https://www.japan-guide.com/e/e7202.html"),
    ("japan-guide.com: Yonaguni (flights, cycling)", "https://japan-guide.com/e/e7275.html"),
    ("Travel Japan: Yaeyama islands (Hateruma)", "https://traveljapan.com.au/yaeyama-retto-yaeyama-islands"),
    ("Otago Daily Times: Kohama e-bike hire", "https://www.odt.co.nz/life-and-style/travel/yaeyama-islands-are-perfect-for-independent-types-adventurers-and-explorers-k3st1553"),
    ("Sygic Travel: Yaeyama Islands", "https://guides.travel.sygic.com/production/en/Yaeyama_Islands"),
],
"related": ["/islands/ishigaki/", "/islands/taketomi/", "/islands/iriomote/"],
},

# ------------------------------------------------------------ IRABU & SHIMOJI
{
"path": "/islands/irabu-and-shimoji/",
"title": "Irabu and Shimoji Islands, Miyako: 17END, Toriike and Sawada Beach | Okinawa Island Guide",
"h1": "Irabu and Shimoji islands",
"kicker": "Islands",
"description": "A guide to Irabu and Shimoji, Miyako's bridge-linked islands: the Irabu Bridge, 17END at Shimojishima Airport, the Toriike ponds, Sawada Beach, Nakanoshima snorkelling and cave diving.",
"lead": "Irabu and Shimoji are two islands joined to each other and, since 2015, to Miyako by the 3.5 km Irabu Bridge. Shimoji is largely taken up by Shimojishima Airport, whose runway end, 17END, is famous for its clear water and low-tide sandbars. The islands also have the Toriike twin ponds, Sawada Beach and some of Miyako's best snorkelling and cave diving. It's about 30 minutes by car from Miyako Airport, or 10 minutes from Shimojishima Airport.",
"checked": "2026-11-28",
"facts": [
    ("Linked by", "Irabu Bridge (3,540 m, toll-free)"),
    ("Airport", "Shimojishima (SHI)"),
    ("Highlights", "17END, Toriike, Sawada Beach"),
    ("From Miyako Airport", "About 30 min by car"),
],
"body": """
<h2 id="sights">What to see</h2>
<ul>
  <li><strong>17END:</strong> the northern end of Shimojishima Airport's runway, with very clear water and white sandbars that appear at low tide. Keep to the marked areas.</li>
  <li><strong>Toriike:</strong> two round ponds on Shimoji, connected to the sea underground; also a well-known dive site.</li>
  <li><strong>Sawada Beach</strong> on Irabu's north-west coast, with big rocks scattered in the shallows, and Toguchi Beach in the south.</li>
  <li><strong>Nakanoshima Beach:</strong> one of the best snorkelling spots you can reach from the shore in the Miyako area.</li>
</ul>

<h2 id="diving">Diving</h2>
<p>Shimoji and Irabu are the Miyako area's top dive destination, known for underwater caves and arches. Join a tour from a local shop.</p>

<h2 id="getting-there">Getting there</h2>
<p>Drive across the <a href="/islands/miyako/">Irabu Bridge</a> from Miyako (about 30 minutes from Miyako Airport). Shimojishima Airport, about 10 minutes away, has flights from Tokyo (Haneda and Narita) and Kobe, among others.</p>
<div class="book">
  <h3>Miyako tours</h3>
  <p><a href="https://klook.tpx.lu/nVDWcWjt" {AFF}>Miyako tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Irabu&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("What is 17END?", "The northern end of runway 17 at Shimojishima Airport, famous for its clear water and low-tide sandbars."),
    ("How do you get to Irabu Island?", "Drive across the toll-free Irabu Bridge from Miyako, or fly into Shimojishima Airport."),
],
"sources": [
    ("Visit Okinawa Japan: Shimoji Island (official)", "https://visitokinawajapan.com/?p=1708"),
    ("Okinawa Island Guide (oki-islandguide.com): Irabu and Shimoji", "https://www.oki-islandguide.com/areaguide/miyako-island"),
    ("Activity Japan: Irabu Island access", "https://en.activityjapan.com/feature/irabujima-okinawa"),
    ("Tourist in Japan: Irabu and Shimoji", "https://www.touristinjapan.com/irabu-shimoji-islands-miyakojima/"),
    ("japan-guide.com: Miyako (Irabu Bridge)", "https://www.japan-guide.com/e/e7300.html"),
],
"related": ["/islands/miyako/", "/things-to-do/snorkelling-and-diving/", "/islands/which-okinawa-island/"],
},

# ------------------------------------------------------------ MINNA
{
"path": "/islands/minna/",
"title": "Minna Island: Day Trip from Motobu | Okinawa Island Guide",
"h1": "Minna Island",
"kicker": "Islands",
"description": "How to visit Minna Island, a small crescent-shaped island 15 minutes by fast boat from Toguchi Port in Motobu: beaches, snorkelling and tips for a day trip.",
"lead": "Minna is a tiny, crescent-shaped island off the Motobu Peninsula, just 15 minutes by fast boat from Toguchi Port. It's known for white sand, very clear emerald water and an easygoing beach day, with marine activities such as snorkelling and banana boats in summer. It's an easy add-on to a day at Churaumi Aquarium or Motobu.",
"checked": "2026-11-28",
"facts": [
    ("Boat", "15 min from Toguchi Port, Motobu"),
    ("Shape", "Crescent"),
    ("Best for", "A beach day, snorkelling"),
    ("Tip", "Bring cash"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>The New Wing Minna fast boat leaves from Toguchi Port in Motobu, near Tancha Park and about 15 minutes' drive from Motobu Port, and takes about 15 minutes. Sailings are most frequent in summer and can fill up on holidays; bring cash for tickets.</p>

<h2 id="do">What to do</h2>
<p>Minna is all about the beach: swimming, snorkelling and marine activities in summer, with parasols and simple facilities near the landing. Beach-day packages from Motobu include the boat, lunch and a parasol.</p>
<div class="book">
  <h3>Minna Island beach trips</h3>
  <p><a href="https://www.getyourguide.com/s/?q=Minna%20Island&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Minna Island on GetYourGuide</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Island trips on Klook</a></p>
</div>
<p>Combine Minna with <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a> or <a href="/islands/ie/">Ie Island</a>, which is 30 minutes from Motobu Port. See our <a href="/things-to-do/beaches/#safety">beach safety tips</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is the boat to Minna Island?", "About 15 minutes from Toguchi Port in Motobu."),
    ("Is Minna Island worth visiting?", "Yes, for a relaxed beach day with very clear water, especially in summer."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Okinawa Island Guide (oki-islandguide.com): Toguchi to Minna", "https://www.oki-islandguide.com/getting-here-and-around/from-toguchi-port-motobu-town-to-minna-island-port"),
    ("Klook: Minna Island sea bathing", "https://www.klook.com/activity/58057-one-day-beach-tour-minna-island"),
    ("KKday: Minna Island (crescent-shaped)", "https://www.kkday.com/en/product/147813"),
],
"related": ["/north/motobu/", "/islands/ie/", "/things-to-do/beaches/"],
},

# ------------------------------------------------------------ NAHA AIRPORT
{
"path": "/plan/naha-airport/",
"title": "Naha Airport Guide: Terminals, Transfers, Food and Tips | Okinawa Island Guide",
"h1": "Naha Airport (OKA) guide",
"kicker": "Plan your trip",
"description": "A practical guide to Naha Airport: the connected domestic and international terminals, getting into the city, airport transfers, rental car shuttles, food, shopping, Wi-Fi and opening hours.",
"lead": "Naha Airport (OKA) is one connected building, with domestic flights at one end and international flights at the other, joined by a central area of shops and restaurants. The Yui Rail monorail station is a few minutes' walk from the domestic side, with trains to central Naha in about 12 minutes. The terminals close overnight, so you can't sleep in the airport. Allow at least two hours for domestic and three for international departures.",
"checked": "2026-11-28",
"facts": [
    ("Layout", "One building: domestic + international wings"),
    ("To central Naha", "Monorail, about 12 min"),
    ("Overnight", "Terminals close at night"),
    ("Wi-Fi", "Free throughout"),
],
"body": """
<h2 id="layout">Layout</h2>
<p>The domestic wing is at the south end and the international wing at the north, linked by a connecting building with shops and restaurants. Arrivals are on the ground floor, departures and security on the second, and check-in on the third. The domestic wing has an observation deck. Free Wi-Fi (&ldquo;Free_Wi-Fi_NAHA_Airport&rdquo;) covers the building, and there are duty-free shops in both domestic and international areas.</p>

<h2 id="to-town">Getting into town</h2>
<div class="table-wrap"><table>
  <caption>From Naha Airport</caption>
  <thead><tr><th scope="col">Option</th><th scope="col">Details</th></tr></thead>
  <tbody>
    <tr><th scope="row">Yui Rail</th><td>About 3 minutes' walk from the domestic terminal; around 12 minutes to Kencho-mae; runs about 6:00&ndash;23:30</td></tr>
    <tr><th scope="row">Taxi</th><td>Stand on the ground floor; about 15&ndash;20 minutes and roughly &yen;1,400&ndash;1,700 to Kokusai-dori. Separate stands for short and long distances.</td></tr>
    <tr><th scope="row">Airport limousine bus</th><td>To resort hotels across the island; about 30 minutes to 3 hours, &yen;190&ndash;2,600 depending on the area</td></tr>
    <tr><th scope="row">Rental car</th><td>Company shuttle buses from the arrivals area to off-site offices</td></tr>
    <tr><th scope="row">Private transfer</th><td>Book ahead; the driver meets you with a name sign</td></tr>
  </tbody>
</table></div>
<div class="book">
  <h3>Book an airport transfer</h3>
  <p>Handy with children, lots of luggage, late arrivals or if you're heading north.</p>
  <p><!-- TP oig-airport-* --><a href="https://tpx.lu/lAsj8Poc" {AFF}>Welcome Pickups</a> &middot; <a href="https://kiwitaxi.tpx.lu/kXYNijvJ" {AFF}>Kiwitaxi</a> &middot; <a href="https://klook.tpx.lu/tZBUoYXt" {AFF}>Klook airport transfers</a></p>
</div>

<h2 id="tips">Tips</h2>
<ul>
  <li>The terminals close overnight, so book a hotel for very early or late flights.</li>
  <li>Souvenir shops in the connecting area sell beni imo tarts and other <a href="/things-to-do/shopping-and-souvenirs/">Okinawan souvenirs</a>, handy if you run out of time.</li>
  <li>For typhoon season, see <a href="/plan/typhoons/">what to do if your flight is cancelled</a>.</li>
</ul>
<p>See also <a href="/plan/getting-there/">getting to Okinawa</a> and <a href="/plan/car-rental/">car rental</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Are Naha Airport's domestic and international terminals connected?", "Yes, they're one building, linked by a central shopping and dining area."),
    ("Can you sleep in Naha Airport?", "No, the terminals close overnight."),
    ("How much is a taxi from Naha Airport to Kokusai-dori?", "Roughly &yen;1,400&ndash;1,700, taking about 15&ndash;20 minutes depending on traffic."),
],
"sources": [
    ("ANA: Naha Airport (taxis, buses, monorail)", "https://www.ana.co.jp/en/us/travel-information/airport-and-city-info/naha/"),
    ("GLT Japan: Naha Airport (Wi-Fi, duty-free)", "https://www.gltjp.com/en/directory/item/17994/"),
    ("Layover Index: Naha Airport layout", "https://layoverindex.com/oka/"),
    ("Sleeping in Airports: Naha Airport hours", "https://www.sleepinginairports.net/guides/okinawa-naha-airport-guide.htm"),
    ("Matcha: Naha Airport floor guide", "https://matcha-jp.com/en/18664"),
],
"related": ["/plan/getting-there/", "/plan/getting-around/", "/plan/car-rental/"],
},

# ------------------------------------------------------------ 3 DAYS
{
"path": "/plan/okinawa-itinerary-3-days/",
"title": "3 Days in Okinawa: A Short-Trip Itinerary | Okinawa Island Guide",
"h1": "3 days in Okinawa: an itinerary",
"kicker": "Plan your trip",
"description": "A practical 3-day Okinawa itinerary: Naha and Shuri, a day north to Churaumi Aquarium and Kouri Island, and a final day for the beach or the south, with or without a car.",
"lead": "With three days, base yourself in Naha and keep it simple. Spend day 1 in Naha and Shuri, day 2 on a long day north to Churaumi Aquarium and Kouri Island (by rental car or day tour), and day 3 on either a beach and snorkelling day or the south's peace memorials and Okinawa World. You won't need to change hotels.",
"checked": "2026-11-28",
"facts": [
    ("Base", "Naha (3 nights)"),
    ("Car", "Day 2 only, or a tour"),
    ("Book ahead", "Shuri Castle, Churaumi"),
    ("Optional", "Kerama day trip instead of day 3"),
],
"body": """
<h2 id="day1">Day 1: Naha and Shuri</h2>
<p>Take the monorail to Shuri for <a href="/naha/shuri-castle/">Shuri Castle</a> (book a Seiden slot) and Tamaudun. In the afternoon walk Tsuboya pottery street and Kokusai-dori, and finish with dinner at <a href="/naha/#makishi">Makishi Public Market</a>.</p>

<h2 id="day2">Day 2: the north</h2>
<p>Leave early for <a href="/north/churaumi-aquarium/">Churaumi Aquarium</a> (about 2 hours), then drive over the bridge to <a href="/north/kouri-island/">Kouri Island</a>. Stop at Cape Manzamo on the way back for sunset. No car? Join a <a href="/plan/day-trips-from-naha/">northern day tour</a>, which covers the same route.</p>

<h2 id="day3">Day 3: choose one</h2>
<ul>
  <li><strong>Sea:</strong> a <a href="/islands/kerama/">Kerama Islands</a> boat trip, or Blue Cave <a href="/things-to-do/snorkelling-and-diving/">snorkelling</a>.</li>
  <li><strong>History:</strong> the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a>, <a href="/south/okinawa-world/">Okinawa World</a> and <a href="/south/sefa-utaki/">Sefa-utaki</a>.</li>
  <li><strong>Easy:</strong> <a href="/central/chatan/">Chatan</a> and Sunset Beach, then sunset at American Village.</li>
</ul>
<div class="book">
  <h3>Book the key pieces</h3>
  <p><a href="https://klook.tpx.lu/iv1iawWK" {AFF}>Churaumi tickets on Klook</a> &middot; <a href="https://klook.tpx.lu/F8BKF7M2" {AFF}>Day tours on Klook</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Car rental on Klook</a></p>
</div>
<p>With more time, see the <a href="/plan/okinawa-itinerary-5-days/">5-day</a> and <a href="/plan/okinawa-itinerary-7-days/">7-day</a> itineraries.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is 3 days enough for Okinawa?", "It's enough for Naha, Shuri and one long day north, plus one beach or history day."),
    ("Where should I stay for 3 days in Okinawa?", "Naha, so you don't need to change hotels."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Jeepe: Churaumi and northern Okinawa (drive times)", "https://www.jeepe.jp/en/articles/okinawa-churaumi-yanbaru-guide-2157"),
],
"related": ["/plan/okinawa-itinerary-5-days/", "/plan/day-trips-from-naha/", "/naha/"],
},

# ------------------------------------------------------------ 7 DAYS
{
"path": "/plan/okinawa-itinerary-7-days/",
"title": "7 Days in Okinawa: Main Island plus Miyako or Ishigaki | Okinawa Island Guide",
"h1": "7 days in Okinawa: an itinerary",
"kicker": "Plan your trip",
"description": "A one-week Okinawa itinerary: four days on the main island (Naha, the north and the east coast) and three days on Miyako or Ishigaki, plus an all-main-island alternative.",
"lead": "A week lets you combine Okinawa's main island with one outer island. Spend four nights on the main island (two in Naha, two in the north), then fly to Miyako for beaches or Ishigaki for island-hopping for the last three nights. If you'd rather not fly, stay on the main island and add the Kerama Islands and the east coast.",
"checked": "2026-11-28",
"facts": [
    ("Main island", "4 nights (Naha + north)"),
    ("Outer island", "3 nights (Miyako or Ishigaki)"),
    ("Flights", "Naha to Miyako 45&ndash;50 min; to Ishigaki about 1 h"),
    ("Car", "On both islands"),
],
"body": """
<h2 id="plan">The plan</h2>
<ol>
  <li><strong>Day 1, Naha:</strong> arrive, Kokusai-dori and <a href="/naha/#makishi">Makishi Market</a>.</li>
  <li><strong>Day 2, Shuri and the south:</strong> <a href="/naha/shuri-castle/">Shuri Castle</a>, then <a href="/south/sefa-utaki/">Sefa-utaki</a> or the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a>.</li>
  <li><strong>Day 3, west coast to the north:</strong> pick up a car; <a href="/central/yomitan/">Yomitan</a>, <a href="/central/onna/">Cape Manzamo</a> and on to Motobu or Nago.</li>
  <li><strong>Day 4, the north:</strong> <a href="/north/churaumi-aquarium/">Churaumi</a>, <a href="/north/kouri-island/">Kouri Island</a>, then back to Naha Airport for an evening flight, or stay a fourth night.</li>
  <li><strong>Days 5&ndash;7, Miyako or Ishigaki:</strong> fly out and rent a car.
    <ul>
      <li><a href="/islands/miyako/">Miyako</a>: Yonaha Maehama, the <a href="/islands/irabu-and-shimoji/">Irabu Bridge and 17END</a>, Cape Higashi-Hennazaki.</li>
      <li><a href="/islands/ishigaki/">Ishigaki</a>: Kabira Bay, then day trips to <a href="/islands/taketomi/">Taketomi</a> and <a href="/islands/iriomote/">Iriomote</a>.</li>
    </ul>
  </li>
</ol>

<h2 id="alternative">No flight? Stay on the main island</h2>
<p>Swap days 5&ndash;7 for a <a href="/islands/kerama/">Kerama Islands</a> day, a drive along the <a href="/central/east-coast-islands/">Kaichu-doro to the east coast islands</a>, and a <a href="/north/yanbaru/">Yanbaru</a> day with Cape Hedo.</p>
<div class="book">
  <h3>Plan the trip</h3>
  <p><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Compare flights on Aviasales</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Car rental on Klook</a> &middot; <a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki tours on Klook</a></p>
</div>
<p>Allow slack in typhoon season (June to October); see <a href="/plan/typhoons/">typhoons</a>.</p>
<p class="see-also">Shorter trip? See the <a href="/plan/okinawa-itinerary-3-days/">3-day itinerary</a>. Romantic trip? See <a href="/plan/okinawa-honeymoon/">an Okinawa honeymoon</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is a week enough for Okinawa?", "Yes: four days on the main island and three on Miyako or Ishigaki works well."),
    ("Should I go to Miyako or Ishigaki?", "Miyako for beaches; Ishigaki for island-hopping and diving. See our island comparison."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("japan-guide.com: getting to the Yaeyama Islands", "https://www.japan-guide.com/e/e7202.html"),
    ("Watabi: Miyakojima 4-day plan", "https://watabi.org/en/articles/miyakojima-guide"),
],
"related": ["/plan/okinawa-itinerary-5-days/", "/islands/which-okinawa-island/", "/plan/okinawa-itinerary-3-days/"],
},

# ------------------------------------------------------------ JAPAN + OKINAWA
{
"path": "/plan/japan-and-okinawa-itinerary/",
"title": "Adding Okinawa to a Japan Trip: Tokyo, Kyoto and Okinawa | Okinawa Island Guide",
"h1": "Adding Okinawa to a Japan trip",
"kicker": "Plan your trip",
"description": "How to combine Okinawa with Tokyo, Kyoto and Osaka: flight times, where Okinawa fits in your route, how many days to allow, and why the Japan Rail Pass doesn't cover it.",
"lead": "Okinawa is easy to add to a Japan trip: flights from Tokyo take about 2.5 hours and from Osaka about 2 hours 10 minutes, with low-cost carriers as well as full-service airlines. Put it at the end of your trip as a beach break after the cities, and allow at least three or four nights. The Japan Rail Pass doesn't cover Okinawa, so book a domestic flight separately.",
"checked": "2026-11-28",
"facts": [
    ("Tokyo to Naha", "About 2 h 30 min"),
    ("Osaka to Naha", "About 2 h 10 min"),
    ("Allow", "At least 3&ndash;4 nights"),
    ("JR Pass", "Not valid in Okinawa"),
],
"body": """
<h2 id="route">Where Okinawa fits</h2>
<ul>
  <li><strong>At the end:</strong> Tokyo &rarr; Kyoto/Osaka &rarr; fly from Kansai or Itami to Naha &rarr; fly home from Naha via a hub. A relaxing finish after busy cities.</li>
  <li><strong>In the middle:</strong> fly Tokyo to Naha and back to Osaka (or the reverse) to avoid backtracking.</li>
  <li><strong>At the start:</strong> if you arrive via Taipei, Seoul or Hong Kong, some flights go straight to Naha.</li>
</ul>

<h2 id="sample">A two-week example</h2>
<ol>
  <li>Days 1&ndash;5: Tokyo, plus a day trip</li>
  <li>Days 6&ndash;9: Kyoto and Osaka (a Japan Rail Pass may pay off for the mainland part; <a href="https://klook.tpx.lu/vn2GgSCf" {AFF}>compare JR Passes on Klook</a>)</li>
  <li>Days 10&ndash;14: Okinawa. Follow our <a href="/plan/okinawa-itinerary-5-days/">5-day itinerary</a></li>
</ol>

<h2 id="tips">Tips</h2>
<ul>
  <li>Book domestic flights early for Golden Week, summer and New Year.</li>
  <li>Low-cost airlines charge for checked bags; check the allowance before you buy.</li>
  <li>The <a href="/plan/money-and-payments/">Japan Rail Pass doesn't work in Okinawa</a>, which has no JR lines.</li>
  <li>For snow and sun in one trip, add Hokkaido: Peach flies direct between Naha and Sapporo (New Chitose). See <a href="https://hokkaidovisitorguide.com/plan/getting-there/" rel="noopener" target="_blank">getting to Hokkaido</a> on our sister site, Hokkaido Visitor Guide.</li>
  <li>Okinawa is warmer than the mainland; pack for both climates in winter and spring.</li>
</ul>
<div class="book">
  <h3>Flights to Okinawa</h3>
  <p><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Search flights to Naha on Aviasales</a></p>
</div>
<p class="see-also">Wondering how Okinawa compares? See <a href="/plan/okinawa-vs-mainland-japan/">Okinawa vs mainland Japan</a>, <a href="/plan/okinawa-vs-hawaii/">vs Hawaii</a> and <a href="/plan/okinawa-vs-bali/">vs Bali</a>, plus <a href="/plan/okinawa-itinerary-3-days/">3-day</a> and <a href="/plan/okinawa-itinerary-7-days/">7-day itineraries</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How do you get from Tokyo to Okinawa?", "By plane: about 2.5 hours from Haneda or Narita to Naha."),
    ("Does the Japan Rail Pass cover Okinawa?", "No. There are no JR lines in Okinawa, so you need a separate flight."),
],
"sources": [("FlightConnections: Sapporo to Okinawa flights", "https://www.flightconnections.com/flights-from-cts-to-oka"), 
    ("Kupi: flights from Okinawa (flight times)", "https://www.kupi.com/en/flights/from-okinawa"),
    ("JRPass.com: JR Pass and Okinawa", "https://www.jrpass.com/forum/using-the-japan-rail-pass/posts/how-to-get-to-okinawa?l=en"),
    ("Aerocorner: Naha Airport routes", "https://aerocorner.com/airports/oka/"),
],
"related": ["/plan/getting-there/", "/plan/okinawa-itinerary-5-days/", "/plan/money-and-payments/"],
},

# ------------------------------------------------------------ DIET
{
"path": "/things-to-do/okinawan-diet-and-longevity/",
"title": "The Okinawan Diet and Longevity: Blue Zone Facts and Where to Try It | Okinawa Island Guide",
"h1": "The Okinawan diet and longevity",
"kicker": "Things to do",
"description": "What the traditional Okinawan diet is, the hara hachi bu habit, what's changed in Okinawa's 'Blue Zone' longevity story, and where visitors can eat traditional longevity food.",
"lead": "Okinawa became famous as one of the world's 'Blue Zones' for its many centenarians, often linked to a traditional diet rich in vegetables, sweet potato and soy, and the habit of hara hachi bu, eating until you're 80% full. The picture today is more complicated: life expectancy for Okinawan men fell from first among Japan's prefectures in 1985 to 43rd in 2020, a decline often blamed on a more Westernised diet and lifestyle. Visitors can still eat the traditional food at local diners and markets.",
"checked": "2026-11-28",
"facts": [
    ("Key habit", "Hara hachi bu (eat until 80% full)"),
    ("Traditional staples", "Vegetables, sweet potato, tofu, seaweed"),
    ("Men's life expectancy", "1st (1985) &rarr; 43rd (2020)"),
    ("Try it", "Shokudo diners, markets"),
],
"body": """
<h2 id="diet">The traditional diet</h2>
<p>Older Okinawans traditionally ate a low-calorie, mostly plant-based diet: lots of vegetables and sweet potato, soy foods such as tofu, seaweed, and smaller amounts of fish and pork. Researchers have also pointed to an active lifestyle, strong social ties and a sense of purpose (<em>ikigai</em>).</p>

<h2 id="hara">Hara hachi bu</h2>
<p>Hara hachi bu is the practice of stopping eating when you feel about 80% full. It's one of the most widely cited habits behind Okinawa's longevity reputation.</p>

<h2 id="today">What's changed</h2>
<p>Okinawa's longevity lead has faded. In Japan's 2020 prefectural life expectancy figures, Okinawan men ranked 43rd of 47 prefectures, down from first in 1985; women slipped to 16th. Government and media reports have linked the decline to fast food and a more car-based, Westernised lifestyle. Some researchers also question the original Blue Zone data. The traditional diet's health benefits are still widely recognised, but today's average Okinawan diet looks quite different.</p>

<h2 id="try">Where to try traditional food</h2>
<ul>
  <li><strong>Shokudo (local diners)</strong> for goya champuru, Okinawa soba and set meals with vegetables and tofu.</li>
  <li><strong><a href="/naha/#makishi">Makishi Public Market</a></strong> for seaweed (mozuku, sea grapes), sweet potato and local produce.</li>
  <li><strong>Restaurants offering <em>chouju-zen</em></strong> (&ldquo;longevity meals&rdquo;), light, vegetable-rich set menus.</li>
</ul>
<p>See our <a href="/things-to-do/okinawan-food/">Okinawan food guide</a> for dishes to try.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa still a Blue Zone?", "It's still often called one, but Okinawan life expectancy has fallen sharply, especially for men, and some researchers question the original data."),
    ("What is hara hachi bu?", "An Okinawan habit of eating until you're about 80% full."),
],
"sources": [
    ("South China Morning Post: Okinawa loses longevity crown", "https://scmp.com/week-asia/health-environment/article/3340577/japans-okinawa-loses-longevity-crown-slow-living-makes-way-faster-shorter-future"),
    ("Harvard Health: living in the Blue Zone", "https://www.health.harvard.edu/staying-healthy/living-in-the-blue-zone"),
    ("Stars and Stripes: long-living Okinawans", "https://www.stripes.com/living/long-living-okinawans-1.60047"),
    ("The World: Okinawa's Blue Zone status questioned", "https://theworld.org/stories/2024/12/10/fake-news-unpacking-the-blue-zone-myth-in-okinawa"),
    ("National Geographic: the traditional Okinawan diet", "https://www.nationalgeographic.com/science/article/okinawa-diet-benefits-blue-zones"),
],
"related": ["/things-to-do/okinawan-food/", "/naha/", "/things-to-do/shopping-and-souvenirs/"],
},

# ------------------------------------------------------------ SHOPPING
{
"path": "/things-to-do/shopping-and-souvenirs/",
"title": "Okinawa Souvenirs: What to Buy and Where | Okinawa Island Guide",
"h1": "Okinawa souvenirs: what to buy",
"kicker": "Things to do",
"description": "The best Okinawan souvenirs: beni imo tarts, chinsuko, Blue Seal ice cream, awamori, Ryukyu glass, yachimun pottery, shisa and bingata, and where to buy them.",
"lead": "The classic Okinawan souvenir is the beni imo tart, a purple sweet potato tart first made by Okashigoten in 1986. Other favourites are chinsuko shortbread, kokuto brown sugar, shikuwasa citrus products, awamori, and crafts such as Ryukyu glass, yachimun pottery, shisa lion-dogs and bingata cloth. Kokusai-dori in Naha has the widest choice, and Naha Airport is a good last stop.",
"checked": "2026-11-28",
"facts": [
    ("Top sweet", "Beni imo tart"),
    ("Also edible", "Chinsuko, kokuto, shikuwasa"),
    ("Crafts", "Ryukyu glass, pottery, shisa, bingata"),
    ("Where", "Kokusai-dori, Naha Airport"),
],
"body": """
<h2 id="food">Food and drink</h2>
<div class="table-wrap"><table>
  <caption>Edible Okinawan souvenirs</caption>
  <thead><tr><th scope="col">Item</th><th scope="col">What it is</th></tr></thead>
  <tbody>
    <tr><th scope="row">Beni imo tart</th><td>Purple sweet potato tart; Okashigoten created the original in 1986</td></tr>
    <tr><th scope="row">Chinsuko</th><td>Traditional Okinawan shortbread, now in many flavours</td></tr>
    <tr><th scope="row">Kokuto</th><td>Okinawan brown sugar, eaten in chunks or used in sweets</td></tr>
    <tr><th scope="row">Shikuwasa</th><td>Local citrus juice and flavoured snacks</td></tr>
    <tr><th scope="row">Awamori</th><td>Okinawa's distilled rice spirit (check your home customs allowance)</td></tr>
    <tr><th scope="row">Okinawan sea salt</th><td>Including Miyako's fine <em>yukishio</em></td></tr>
  </tbody>
</table></div>
<p>Don't leave without trying <strong>Blue Seal</strong> ice cream, an Okinawan brand with American roots, in flavours such as beni imo, shikuwasa sherbet and salt cookie. It's sold at its own shops and in many convenience stores.</p>

<h2 id="crafts">Crafts</h2>
<ul>
  <li><strong>Ryukyu glass:</strong> thick, colourful glassware.</li>
  <li><strong>Yachimun:</strong> Okinawan pottery from <a href="/naha/#tsuboya">Tsuboya</a> or Yomitan's pottery village.</li>
  <li><strong>Shisa:</strong> lion-dog guardian figures, often sold in pairs.</li>
  <li><strong>Bingata:</strong> brightly stencil-dyed cloth. See <a href="/things-to-do/ryukyu-culture-experiences/">culture experiences</a> to make your own.</li>
</ul>

<h2 id="where">Where to shop</h2>
<ul>
  <li><strong>Kokusai-dori, Naha:</strong> the biggest choice, including Okashigoten's original beni imo tart shop.</li>
  <li><strong>Okashigoten Yomitan and Onna stores:</strong> watch tarts being made; Onna has a tart-making experience.</li>
  <li><strong>Naha Airport:</strong> souvenir shops in the connecting area and duty-free in both terminals.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("What is the most popular souvenir from Okinawa?", "The beni imo (purple sweet potato) tart."),
    ("Where can I buy Okinawan souvenirs?", "Kokusai-dori in Naha has the widest choice; Naha Airport is good for last-minute shopping."),
],
"sources": [
    ("Hoshino Resorts: Okinawan sweets (beni imo tart since 1986)", "https://hoshinoresorts.com/en/guide/area/kyushuokinawa/okinawa/okinawa-island/okinawa-okashi"),
    ("Royal Caribbean: what to buy in Okinawa", "https://www.royalcaribbean.com/inspire/what-to-buy-in-okinawa"),
    ("DFS: Okinawa foodie gifts (Blue Seal)", "https://www.dfs.com/en/okinawa/service/okinawa-ultimate-street-food-and-foodie-gifts"),
    ("GLT Japan: Okashigoten Onna store", "https://www.gltjp.com/en/directory/item/16373/"),
    ("GLT Japan: Okashigoten Kokusai-dori store", "https://gltjp.com/en/directory/item/17254"),
],
"related": ["/things-to-do/okinawan-food/", "/naha/", "/plan/naha-airport/"],
},

# ------------------------------------------------------------ ETIQUETTE
{
"path": "/plan/etiquette/",
"title": "Okinawa Etiquette: Sacred Sites, Beaches and Everyday Manners | Okinawa Island Guide",
"h1": "Okinawa etiquette for visitors",
"kicker": "Plan your trip",
"description": "How to be a respectful visitor in Okinawa: behaving at utaki (sacred sites) and family tombs, beach and coral rules, small-island manners, and everyday Japanese etiquette.",
"lead": "Okinawa is relaxed, but a few customs matter. Its utaki are living sacred sites, so stay on paths, don't enter closed-off areas and never move stones. Keep away from the large family tombs you'll see across the island. Don't touch or take coral, and on small islands dress modestly away from the beach. Everyday Japanese manners apply too: no tipping, queue patiently and keep your voice down on public transport.",
"checked": "2026-11-28",
"facts": [
    ("Sacred sites", "Stay on paths; don't touch stones"),
    ("Tombs", "Keep your distance"),
    ("Nature", "Don't touch or take coral, sand or shells"),
    ("Tipping", "Not expected"),
],
"body": """
<h2 id="utaki">Sacred sites (utaki)</h2>
<p>Utaki are natural sacred places, often a grove, rock or spring, where people pray. You may see incense, offerings, three upright stones or white paper garlands. At sites such as <a href="/south/sefa-utaki/">Sefa-utaki</a>, follow the posted rules, keep to the marked paths and stay out of areas that are off-limits. The stones themselves are sacred: don't climb, damage or remove them.</p>

<h2 id="tombs">Family tombs</h2>
<p>You'll see large stone family tombs, some shaped like turtle shells, beside roads and on hillsides. They're private and sacred; don't walk on or too near them.</p>

<h2 id="islands">On small islands</h2>
<p>On islands such as <a href="/south/sefa-utaki/#kudaka">Kudaka</a> and <a href="/islands/taketomi/">Taketomi</a>, people's homes and places of worship are part of the attraction. Keep to roads, don't enter private land or sacred groves, dress modestly in villages and keep noise down.</p>

<h2 id="nature">Beaches and coral</h2>
<ul>
  <li>Don't stand on or touch coral, and don't take coral, shells, sand or star sand home from protected areas.</li>
  <li>Use reef-friendly sunscreen where possible, and take your rubbish with you.</li>
  <li>Swim only in designated areas; see <a href="/things-to-do/beaches/#safety">beach safety</a>.</li>
</ul>

<h2 id="everyday">Everyday manners</h2>
<ul>
  <li>No tipping; service is included.</li>
  <li>Take your shoes off where you see a step up or shoe racks, including some restaurants.</li>
  <li>Talk quietly and avoid phone calls on buses and the monorail.</li>
  <li>Many small places are cash only; see <a href="/plan/money-and-payments/">money and payments</a>.</li>
</ul>
<p>A few local words go a long way; see <a href="/plan/okinawan-words/">useful Okinawan words</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How should I behave at Sefa-utaki?", "Stay on the paths, don't enter closed areas, and don't touch, climb or remove stones; they're sacred."),
    ("Do you tip in Okinawa?", "No. Japan has no tipping culture."),
],
"sources": [
    ("Visit Okinawa Japan: manners and customs (official)", "https://visitokinawajapan.com/?p=1862"),
    ("Visit Okinawa Japan: Sefa Utaki (official)", "https://visitokinawajapan.com/?p=1782"),
    ("Jeepe: Kudaka Island etiquette", "https://www.jeepe.jp/en/articles/kudaka-island-guide-2301"),
    ("MCCS Okinawa Guide: cultural tips (utaki, tombs)", "https://issuu.com/mccsokinawa/docs/og_1-212_2023-s/s/16248643"),
    ("Okinawa tourism tips: tipping", "https://okinawa-tourism.pages.dev/en/tips/"),
],
"related": ["/south/sefa-utaki/", "/plan/okinawan-words/", "/plan/money-and-payments/"],
},

# ------------------------------------------------------------ WORDS
{
"path": "/plan/okinawan-words/",
"title": "Useful Okinawan Words and Phrases for Visitors | Okinawa Island Guide",
"h1": "Useful Okinawan words and phrases",
"kicker": "Plan your trip",
"description": "Okinawan (Uchinaaguchi) words you'll see and hear on your trip, such as haisai, mensore, nifee debiru and nankurunaisa, plus the Japanese basics that everyone uses.",
"lead": "Everyone in Okinawa speaks Japanese, but you'll see and hear words from the islands' own language, Uchinaaguchi, on signs, menus and in songs. Mensore (welcome) greets you at the airport, haisai is a friendly hello, and nifee debiru means thank you. Locals will be delighted if you try one, but plain Japanese and a smile work everywhere.",
"checked": "2026-11-28",
"facts": [
    ("Hello", "Haisai (men) / Haitai (women)"),
    ("Welcome", "Mensore"),
    ("Thank you", "Nifee debiru"),
    ("Everyday language", "Japanese"),
],
"body": """
<h2 id="okinawan">Okinawan words</h2>
<div class="table-wrap"><table>
  <caption>Common Okinawan (Uchinaaguchi) words</caption>
  <thead><tr><th scope="col">Word</th><th scope="col">Meaning</th><th scope="col">Where you'll see or hear it</th></tr></thead>
  <tbody>
    <tr><th scope="row">Haisai / Haitai</th><td>Hello (said by men / women)</td><td>Greetings, shop signs</td></tr>
    <tr><th scope="row">Mensore</th><td>Welcome</td><td>The airport, hotels, banners</td></tr>
    <tr><th scope="row">Nifee debiru</th><td>Thank you</td><td>Shops, restaurants</td></tr>
    <tr><th scope="row">Nankurunaisa</th><td>It'll work out fine</td><td>T-shirts, songs; a local outlook on life</td></tr>
    <tr><th scope="row">Chibariyo</th><td>Go for it / do your best</td><td>Encouragement, sports</td></tr>
    <tr><th scope="row">Uchinaa</th><td>Okinawa</td><td>Uchinaanchu = Okinawan people</td></tr>
    <tr><th scope="row">Chura / churasan</th><td>Beautiful</td><td>Churaumi = &ldquo;beautiful sea&rdquo;</td></tr>
    <tr><th scope="row">Yachimun</th><td>Pottery</td><td>Tsuboya, Yomitan</td></tr>
    <tr><th scope="row">Champuru</th><td>Mixed together</td><td>Goya champuru and other stir-fries</td></tr>
    <tr><th scope="row">Utaki</th><td>Sacred site</td><td>Sefa-utaki and village groves</td></tr>
  </tbody>
</table></div>

<h2 id="japanese">Japanese basics</h2>
<ul>
  <li><strong>Konnichiwa:</strong> hello</li>
  <li><strong>Arigatou gozaimasu:</strong> thank you</li>
  <li><strong>Sumimasen:</strong> excuse me / sorry</li>
  <li><strong>Kore kudasai:</strong> this one, please</li>
  <li><strong>Okaikei onegaishimasu:</strong> the bill, please</li>
</ul>
<p>Translation apps work well, and an <a href="/plan/esim/">eSIM</a> keeps them working on the go.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What language is spoken in Okinawa?", "Japanese. Okinawan (Uchinaaguchi) words are still used, especially in greetings, songs and place names."),
    ("How do you say thank you in Okinawan?", "Nifee debiru."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
    ("Visit Okinawa Japan: manners and customs (official)", "https://visitokinawajapan.com/?p=1862"),
],
"related": ["/plan/etiquette/", "/things-to-do/okinawan-food/", "/things-to-do/ryukyu-culture-experiences/"],
},

# ------------------------------------------------------------ SUNSET SPOTS
{
"path": "/things-to-do/sunset-and-photo-spots/",
"title": "Best Sunset and Photo Spots in Okinawa | Okinawa Island Guide",
"h1": "Okinawa's best sunset and photo spots",
"kicker": "Things to do",
"description": "Where to watch the sunset and take the best photos in Okinawa: Cape Manzamo, Cape Zanpa, American Village, Kouri Bridge, Kabira Bay, 17END and more.",
"lead": "Okinawa's west coast faces the setting sun, so the best sunset spots are on that side of the main island: Cape Manzamo in Onna, Cape Zanpa in Yomitan, and the sea wall and Sunset Beach at American Village in Chatan. For classic daytime photos, head for the Kouri Bridge, Kabira Bay on Ishigaki and 17END on Shimoji. Arrive early at popular spots, as car parks fill around sunset.",
"checked": "2026-11-28",
"facts": [
    ("Best sunset", "Cape Manzamo, Cape Zanpa, Chatan"),
    ("Iconic daytime", "Kouri Bridge, Kabira Bay, 17END"),
    ("Tip", "Arrive 30&ndash;60 min early"),
    ("Coast", "West coast for sunsets"),
],
"body": """
<h2 id="sunset">Sunset spots</h2>
<div class="table-wrap"><table>
  <caption>Where to watch the sunset</caption>
  <thead><tr><th scope="col">Spot</th><th scope="col">Area</th><th scope="col">Why</th></tr></thead>
  <tbody>
    <tr><th scope="row"><a href="/central/onna/">Cape Manzamo</a></th><td>Onna</td><td>Elephant-trunk cliff lit gold at sunset (&yen;100)</td></tr>
    <tr><th scope="row"><a href="/central/yomitan/">Cape Zanpa</a></th><td>Yomitan</td><td>Lighthouse on high cliffs</td></tr>
    <tr><th scope="row"><a href="/central/chatan/">American Village</a></th><td>Chatan</td><td>Sunset Beach and the seaside boardwalk, with dinner after</td></tr>
    <tr><th scope="row"><a href="/islands/miyako/">Yonaha Maehama</a></th><td>Miyako</td><td>Long beach facing the sunset</td></tr>
    <tr><th scope="row"><a href="/islands/irabu-and-shimoji/">17END</a></th><td>Shimoji</td><td>Clear water and sunset over the runway end</td></tr>
    <tr><th scope="row"><a href="/islands/taketomi/">Nishi Pier</a></th><td>Taketomi</td><td>A long pier out into the sea</td></tr>
  </tbody>
</table></div>

<h2 id="photo">Classic photo spots</h2>
<ul>
  <li><a href="/north/kouri-island/"><strong>Kouri Bridge</strong></a> over turquoise shallows, and the Heart Rock at Tinu Beach.</li>
  <li><a href="/central/east-coast-islands/"><strong>Kaichu-doro</strong></a>, the road across the sea on the east coast.</li>
  <li><a href="/islands/ishigaki/"><strong>Kabira Bay</strong></a> from the Kabira Park lookout.</li>
  <li><a href="/naha/shuri-castle/"><strong>Shuri Castle</strong></a>'s red main hall, rebuilt in 2026.</li>
  <li><a href="/things-to-do/ryukyu-castles/"><strong>Castle walls</strong></a> at Zakimi, Katsuren and Nakijin, especially with cherry blossoms in late January.</li>
  <li><a href="/islands/miyako/"><strong>Irabu Bridge</strong></a>, 3.5 km over the sea.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Sun sets earliest (around 6 pm) in winter and latest (after 7:30 pm) in midsummer; check the time for your dates.</li>
  <li>Drones are restricted near airports, at many tourist sites and over crowds; check the rules before flying.</li>
  <li>Respect sacred sites: no photos where signs ask you not to.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Where is the best sunset in Okinawa?", "On the west coast: Cape Manzamo, Cape Zanpa and American Village in Chatan are the most popular."),
    ("What is the most photographed place in Okinawa?", "The Kouri Bridge is one of the most photographed drives, along with Kabira Bay on Ishigaki."),
],
"sources": [
    ("Todolist Japan: Cape Manzamo at sunset", "https://todolist-japan.com/en/cape-manzamo-guide-en/"),
    ("Japan Travel: American Village and Sunset Beach", "https://jal.japantravel.com/okinawa/mihama-american-village/5724"),
    ("Visit Okinawa Japan: Shimoji Island and 17END (official)", "https://visitokinawajapan.com/?p=1708"),
    ("Watabi: Yonaha Maehama sunset", "https://watabi.org/en/articles/miyakojima-guide"),
],
"related": ["/central/onna/", "/north/kouri-island/", "/central/chatan/"],
},

# ------------------------------------------------------------ PRIVATE TOURS
{
"path": "/things-to-do/private-tours/",
"title": "Private Tours and Charters in Okinawa | Okinawa Island Guide",
"h1": "Private tours and charters in Okinawa",
"kicker": "Things to do",
"description": "When a private tour, driver charter or private boat makes sense in Okinawa, what's usually included, and how to book private tours of Naha, the north and the islands.",
"lead": "A private tour or chartered car with a driver is the easiest way to see Okinawa without driving yourself, especially for families, small groups and anyone short on time. You set the route, the driver handles parking and the long northern roads, and many offer English-speaking guides. Private boat charters are also available for snorkelling and island trips.",
"checked": "2026-11-28",
"facts": [
    ("Best for", "Families, groups, non-drivers"),
    ("Options", "Car with driver, guided tour, boat"),
    ("Book", "Several days ahead"),
    ("Language", "Check English is offered"),
],
"body": """
<h2 id="types">Types of private tour</h2>
<ul>
  <li><strong>Car or van charter with driver:</strong> you choose the stops, such as Churaumi, Kouri and Cape Manzamo, or the south; usually priced by hours and vehicle size.</li>
  <li><strong>Private guided tours:</strong> a guide for Shuri, the peace memorials, Sefa-utaki and Kudaka, or Yanbaru, adding history and context.</li>
  <li><strong>Private boat charters:</strong> snorkelling, the Kerama Islands or whale watching on your own boat.</li>
  <li><strong>Private airport transfers:</strong> see the <a href="/plan/naha-airport/">Naha Airport guide</a>.</li>
</ul>

<h2 id="choose">What to check before booking</h2>
<ul>
  <li>Whether the driver or guide speaks English (many drivers don't)</li>
  <li>Hours included, and the cost of overtime</li>
  <li>Whether tolls, parking, fuel and admission tickets are included</li>
  <li>Child seats, which are required for children under 6</li>
  <li>Cancellation terms for bad weather</li>
</ul>
<div class="book">
  <h3>Book a private tour</h3>
  <p><!-- TP oig-privatetour-* --><a href="https://klook.tpx.lu/F9mwUKcV" {AFF}>Private tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/epORlUi6" {AFF}>Private charters on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20private%20tour&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20private%20tour&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p>Prefer to drive? See <a href="/plan/car-rental/">car rental</a>. On a budget? See <a href="/plan/day-trips-from-naha/">day trips from Naha</a> for shared tours.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is a private tour worth it in Okinawa?", "For families and small groups who don't want to drive, often yes: you set the route and avoid the long northern drive."),
    ("Do private drivers in Okinawa speak English?", "Some do, but many don't; check before booking or choose a guided tour."),
],
"sources": [
    ("Veltra: private Okinawa charter tours", "https://www.veltra.com/a/188596"),
    ("Klook: Naha airport transfers and private cars", "https://www.klook.com/en-SG/airport-transfers/service/oka-naha-airport/"),
],
"related": ["/plan/day-trips-from-naha/", "/plan/car-rental/", "/plan/naha-airport/"],
},


# ------------------------------------------------------------ CRUISE PORT
{
"path": "/plan/naha-cruise-port/",
"title": "Naha Cruise Port Guide: Getting into Town and Shore Excursions | Okinawa Island Guide",
"h1": "Naha cruise port: a guide for cruise passengers",
"kicker": "Plan your trip",
"description": "A guide for cruise passengers calling at Naha: which terminal you'll dock at, getting to Kokusai-dori and Shuri Castle, what to do in 4, 6 or 8 hours, and shore excursions.",
"lead": "Most cruise ships calling at Okinawa dock at Naha Cruise Terminal in Wakasa, close to the city centre. Kokusai-dori is about a 20-minute walk or a 5 to 10-minute taxi ride, and Kencho-mae monorail station is about 15 minutes on foot. Larger ships may berth at Naha's Shinko Wharf, further out, where you'll need a shuttle or taxi. With 6 to 8 hours you can comfortably see Shuri Castle, Kokusai-dori and Makishi Market.",
"checked": "2026-11-28",
"facts": [
    ("Main terminal", "Naha Cruise Terminal (Wakasa)"),
    ("To Kokusai-dori", "About 20 min walk; 5&ndash;10 min taxi"),
    ("Nearest monorail", "Kencho-mae, about 15 min walk"),
    ("Airport", "About 10 min by car"),
],
"body": """
<h2 id="terminals">Where you'll dock</h2>
<ul>
  <li><strong>Naha Cruise Terminal (Tomari Wharf Berth 8, Wakasa):</strong> the main cruise terminal, opened in 2014, a short walk from Wakasa Seaside Park and central Naha.</li>
  <li><strong>Shinko Wharf (Berth 9):</strong> used by some larger ships. It's further from town, so plan on a shuttle bus, taxi or tour.</li>
</ul>
<p>Shuttle buses to Kokusai-dori have run on busy arrival days in recent years, but they're often trials, so check with your cruise line. Taxis wait at the terminal but queues build quickly when a big ship arrives.</p>

<h2 id="plans">What to do with your time</h2>
<div class="table-wrap"><table>
  <caption>Shore-day plans from Naha</caption>
  <thead><tr><th scope="col">Time ashore</th><th scope="col">Suggested plan</th></tr></thead>
  <tbody>
    <tr><th scope="row">4 hours</th><td>Walk to Kokusai-dori, lunch at <a href="/naha/#makishi">Makishi Public Market</a>, Tsuboya pottery street</td></tr>
    <tr><th scope="row">6 hours</th><td>Taxi or monorail to <a href="/naha/shuri-castle/">Shuri Castle</a>, then Kokusai-dori and the market</td></tr>
    <tr><th scope="row">8+ hours</th><td>A half-day tour south (<a href="/south/okinawa-world/">Okinawa World</a>, <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a>) or <a href="/south/senagajima/">Senagajima</a>, then Naha</td></tr>
  </tbody>
</table></div>
<p>Churaumi Aquarium is about two hours each way, so it's only realistic on a long call with a tour that guarantees your return.</p>
<div class="book">
  <h3>Book a shore excursion</h3>
  <p>A tour that guarantees getting you back to the ship removes the worry.</p>
  <p><!-- TP oig-cruise-klook --><a href="https://klook.tpx.lu/5f7C7Ujl" {AFF}>Naha shore excursions on Klook</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Naha%20shore%20excursion&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a> &middot; <a href="https://www.getyourguide.com/s/?q=Naha%20shore%20excursion&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>

<h2 id="tips">Tips</h2>
<ul>
  <li>Have yen in cash for taxis, markets and small shops. See <a href="/plan/money-and-payments/">money and payments</a>.</li>
  <li>Shuri Castle's main hall is busy; arrive early in your day if you can.</li>
  <li>Allow a buffer: be back at the terminal at least an hour before all-aboard.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("How far is Naha cruise port from Kokusai-dori?", "About a 20-minute walk or a 5 to 10-minute taxi ride from Naha Cruise Terminal."),
    ("Can I visit Churaumi Aquarium from the cruise port?", "Only on a long port call: it's about two hours each way by road, so join a tour that guarantees your return."),
],
"sources": [
    ("Naha Port: cruise terminal (official)", "https://nahaport.jp/english/introduction/cruise_promotion/"),
    ("Japan Tourism Agency: Naha Cruise Terminal", "https://www.mlit.go.jp/kankocho/cruise/detail/074/index.html"),
    ("OCVB: cruise information", "https://www.ocvb.or.jp/foreign/cruise/en"),
    ("LIVE JAPAN: Naha Cruise Terminal guide (shuttle trial)", "https://livejapan.com/en/in-tokyo/in-pref-other/in-pref-okinawa/article-a0005837/"),
    ("MSC Cruises: Naha berths", "https://www.msccruisesusa.com/ports/naha"),
],
"related": ["/naha/", "/naha/shuri-castle/", "/plan/day-trips-from-naha/"],
},

# ------------------------------------------------------------ ISLAND HOPPING
{
"path": "/islands/island-hopping/",
"title": "Okinawa Island Hopping: Flights, Ferries and Routes | Okinawa Island Guide",
"h1": "Island hopping in Okinawa: flights, ferries and routes",
"kicker": "Islands",
"description": "How to island-hop in Okinawa: why you fly between the main island, Miyako and Ishigaki, which ferries run from Naha, Motobu and Ishigaki, and sample routes for one or two weeks.",
"lead": "Okinawa's islands come in three main groups: the main island with nearby islands like the Keramas, the Miyako Islands, and the Yaeyama Islands around Ishigaki. Within each group you hop by ferry or bridge, but between groups you fly, as there are no regular passenger ferries from Naha to Miyako or Ishigaki. Flights from Naha take about 50 minutes to Miyako and an hour to Ishigaki.",
"checked": "2026-11-28",
"facts": [
    ("Naha &rarr; Miyako", "Fly, about 50 min"),
    ("Naha &rarr; Ishigaki", "Fly, about 1 h"),
    ("Miyako &harr; Ishigaki", "Fly (no passenger ferry)"),
    ("Ferry hubs", "Tomari (Naha), Motobu, Ishigaki"),
],
"body": """
<h2 id="groups">How the islands connect</h2>
<div class="table-wrap"><table>
  <caption>Getting between Okinawa's islands</caption>
  <thead><tr><th scope="col">From</th><th scope="col">To</th><th scope="col">How</th></tr></thead>
  <tbody>
    <tr><th scope="row">Naha (Tomari Port)</th><td><a href="/islands/kerama/">Kerama Islands</a></td><td>Ferry, about 50 min to 2 h</td></tr>
    <tr><th scope="row">Naha (Tomari Port)</th><td><a href="/islands/kume/">Kume Island</a></td><td>Ferry about 3 h 20 min, or a 35-min flight</td></tr>
    <tr><th scope="row">Motobu Port</th><td><a href="/islands/ie/">Ie Island</a></td><td>Ferry, 30 min</td></tr>
    <tr><th scope="row">Toguchi Port (Motobu)</th><td><a href="/islands/minna/">Minna Island</a></td><td>Fast boat, 15 min</td></tr>
    <tr><th scope="row">Azama Port (Nanjo)</th><td><a href="/south/sefa-utaki/#kudaka">Kudaka Island</a></td><td>Ferry, 15&ndash;25 min</td></tr>
    <tr><th scope="row">Naha</th><td><a href="/islands/miyako/">Miyako</a> / <a href="/islands/ishigaki/">Ishigaki</a></td><td>Fly only</td></tr>
    <tr><th scope="row">Miyako</th><td><a href="/islands/irabu-and-shimoji/">Irabu, Shimoji</a>, Kurima, Ikema</td><td>Bridges</td></tr>
    <tr><th scope="row">Ishigaki</th><td><a href="/islands/taketomi/">Taketomi</a>, <a href="/islands/iriomote/">Iriomote</a>, <a href="/islands/small-yaeyama-islands/">Kohama, Kuroshima, Hateruma</a></td><td>Fast ferries, 10 min to 1 h</td></tr>
  </tbody>
</table></div>

<h2 id="routes">Sample routes</h2>
<ul>
  <li><strong>One week:</strong> 3 nights on the main island, 4 nights on Ishigaki with day trips to Taketomi and Iriomote. See the <a href="/islands/ishigaki-itinerary-3-days/">Ishigaki itinerary</a>.</li>
  <li><strong>Ten days:</strong> 4 nights main island, 3 nights Miyako, 3 nights Ishigaki, flying Naha &rarr; Miyako &rarr; Ishigaki and home via Naha or direct to the mainland.</li>
  <li><strong>Two weeks:</strong> add a Kerama overnight and a night on Iriomote.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Book inter-island flights early for summer, Golden Week and New Year.</li>
  <li>Ferries are cancelled in rough seas, especially to Hateruma and in typhoon season; keep a spare day before any onward flight. See <a href="/plan/typhoons/">typhoons</a>.</li>
  <li>Some flights from Tokyo and Osaka go straight to Miyako and Ishigaki, so you don't always need to start in Naha.</li>
</ul>
<div class="book">
  <h3>Plan your hops</h3>
  <p><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Compare flights on Aviasales</a> &middot; <a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki island tours on Klook</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama trips on Klook</a></p>
</div>
<p class="see-also">Smaller islands near the main island: <a href="/islands/kume/">Kume</a>, <a href="/islands/ie/">Ie</a> and <a href="/islands/minna/">Minna</a>. Miyako's bridges reach <a href="/islands/kurima-and-ikema/">Kurima and Ikema</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is there a ferry from Naha to Ishigaki or Miyako?", "No regular passenger ferry runs; you fly, about an hour to Ishigaki and 50 minutes to Miyako."),
    ("Can you take a ferry between Miyako and Ishigaki?", "No. There's no regular passenger ferry; take the short direct flight."),
],
"sources": [
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
    ("Visit Okinawa Japan: flights between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/flights-between-islands/"),
    ("Ishigaki Tours: no Naha&ndash;Ishigaki passenger ferry", "https://ishigaki-tours.com/en/?p=67091"),
    ("Miyako Tour: Ishigaki&ndash;Miyako travel", "https://miyako-tour.com/en/?p=40034"),
],
"related": ["/islands/which-okinawa-island/", "/plan/okinawa-itinerary-7-days/", "/islands/ishigaki/"],
},

# ------------------------------------------------------------ ENTRY
{
"path": "/plan/entry-requirements/",
"title": "Japan Entry Requirements for Okinawa: Visas, Visit Japan Web, Taxes | Okinawa Island Guide",
"h1": "Entry requirements for Okinawa",
"kicker": "Plan your trip",
"description": "What you need to enter Japan for an Okinawa trip: visa-free stays, Visit Japan Web, the &yen;3,000 departure tax from July 2026, the coming JESTA authorisation and Okinawa's hotel tax.",
"lead": "Okinawa follows Japan's national entry rules. Citizens of the 74 countries and regions on Japan's visa-exemption list, including Canada, the US, the UK, Australia and most of Europe, can visit as tourists without a visa, usually for up to 90 days. Visit Japan Web is a free online service to speed up immigration and customs; it's recommended but optional. Since 1 July 2026 the departure tax is &yen;3,000, normally included in your air fare. Always check your own government's advice and Japan's Ministry of Foreign Affairs before you travel.",
"checked": "2026-11-28",
"facts": [
    ("Visa-free", "74 countries and regions"),
    ("Visit Japan Web", "Free, optional, recommended"),
    ("Departure tax", "&yen;3,000 (from 1 Jul 2026)"),
    ("JESTA", "Planned, not yet required"),
],
"body": """
<h2 id="visa">Do you need a visa?</h2>
<p>If your country is on Japan's visa-exemption list, you can enter for tourism without a visa; most nationalities get up to 90 days. Your passport should be valid for your whole stay. Other nationalities apply for a visa (some through Japan's eVISA system); Japan raised visa fees from 1 July 2026. Check the Ministry of Foreign Affairs list for your passport.</p>

<h2 id="vjw">Visit Japan Web</h2>
<p>Visit Japan Web lets you fill in immigration and customs details before you fly and show QR codes on arrival. It's free and optional, but it usually makes arrival quicker. Fingerprints and a photo are taken at immigration either way.</p>

<h2 id="taxes">Taxes you'll pay</h2>
<ul>
  <li><strong>International Tourist Tax (departure tax):</strong> &yen;3,000 per departure from 1 July 2026 (previously &yen;1,000), normally added to your air or cruise ticket. Children under two are exempt.</li>
  <li><strong>Okinawa accommodation tax:</strong> 2% of the room rate, capped at &yen;2,000 per person per night, from 1 February 2027. See <a href="/plan/okinawa-on-a-budget/">Okinawa on a budget</a>.</li>
</ul>

<h2 id="jesta">JESTA (coming later)</h2>
<p>Japan has passed a law creating JESTA, an online travel authorisation for visa-exempt visitors, similar to the US ESTA. It's expected around fiscal 2028 and must start by 31 March 2029 at the latest. It isn't required yet; don't pay any website claiming to sell it.</p>

<h2 id="customs">Customs and medicines</h2>
<p>Japan restricts some common medicines, including some cold and allergy remedies containing stimulants. If you take prescription medicine, check the limits on the Ministry of Health website and bring your prescription. Duty-free allowances apply to alcohol and tobacco.</p>
<p>Don't forget <a href="/plan/travel-insurance/">travel insurance</a> and an <a href="/plan/esim/">eSIM</a> for arrival.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Do Canadians or Americans need a visa for Okinawa?", "No, not for tourism: both are on Japan's visa-exemption list, usually for up to 90 days."),
    ("Is Visit Japan Web required?", "No. It's free and optional, but recommended to speed up arrival."),
    ("How much is Japan's departure tax?", "&yen;3,000 per departure from 1 July 2026, usually included in your ticket."),
],
"sources": [
    ("Japan Tourism Agency: International Tourist Tax &yen;3,000 (official PDF)", "https://www.mlit.go.jp/kankocho/content/001996466.pdf"),
    ("JNTO Canada: tourist tax increase", "https://www.japan.travel/en/ca/news/japans-international-tourist-tax-is-increasing/"),
    ("VisasNews: JESTA law (Act No. 32 of 2026)", "https://visasnews.com/en/jesta-what-we-know-about-japans-future-electronic-travel-authorization/"),
    ("Visarun: visa-free entry for US citizens (74 countries)", "https://visarun.ai/blog/japan-visa-for-us-citizens-2026"),
    ("VisasNews: visa fee rises from 1 July 2026", "https://visasnews.com/en/asia-news/japan-news/"),
    ("Okinawa Prefecture: accommodation tax notice (official, PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/038/948/syukuhakuzei_en_poster.pdf"),
],
"related": ["/plan/getting-there/", "/plan/travel-insurance/", "/plan/money-and-payments/"],
},

# ------------------------------------------------------------ DRIVING
{
"path": "/plan/driving-in-okinawa/",
"title": "Driving in Okinawa: Licences, Road Rules, Tolls and Parking | Okinawa Island Guide",
"h1": "Driving in Okinawa",
"kicker": "Plan your trip",
"description": "What visitors need to know about driving in Okinawa: the 1949 Geneva IDP, driving on the left, speed limits, the expressway and ETC, parking, rush hour in Naha, 'Y' plates and zero-tolerance drink-driving.",
"lead": "Driving is the easiest way to explore Okinawa's main island. You'll drive on the left, speed limits are low (usually 40&ndash;60 km/h on ordinary roads and 80 km/h on the expressway) and Japan has zero tolerance for drink-driving. You need your home licence plus a 1949 Geneva International Driving Permit, or an official Japanese translation for licences from Switzerland, Germany, France, Belgium, Monaco and Taiwan.",
"checked": "2026-11-28",
"facts": [
    ("Side of road", "Left"),
    ("You need", "Licence + 1949 Geneva IDP (or JAF translation)"),
    ("Expressway", "Naha to Nago, about &yen;1,000"),
    ("Alcohol limit", "Effectively zero"),
],
"body": """
<h2 id="licence">Your licence</h2>
<p>Japan only accepts International Driving Permits issued under the 1949 Geneva Convention, carried with your home licence and passport. Licences from Switzerland, Germany, France, Belgium, Monaco and Taiwan need an official Japanese translation (for example from JAF) instead. An IDP lets you drive for up to a year from arrival. See our <a href="/plan/car-rental/">car rental guide</a> for details.</p>

<h2 id="rules">Road rules</h2>
<ul>
  <li>Drive on the left; overtake on the right.</li>
  <li>Stop completely at red, inverted-triangle &ldquo;&#27490;&#12414;&#12428;&rdquo; (tomare) signs and at railway crossings.</li>
  <li>Speed limits are lower than many visitors expect, and cameras and police checks are common.</li>
  <li>Drink-driving is treated very seriously, including for passengers who knowingly ride with a drunk driver. Don't drink at all if you're driving.</li>
  <li>Children under 6 must use a child seat.</li>
</ul>

<h2 id="expressway">The expressway</h2>
<p>The Okinawa Expressway runs from Naha to Nago; tolls to Kyoda (near Nago) are around &yen;1,000 for a car. Ask for an ETC card with your rental to pay automatically. In Naha, avoid rush hours (about 7:30&ndash;9:00 and 17:30&ndash;19:00), when some lanes become bus-only.</p>

<h2 id="parking">Parking</h2>
<p>Parking is free at most beaches, sights and shops outside Naha. In Naha, use coin car parks; hotels often charge. Never park on the street.</p>

<h2 id="y-plates">&ldquo;Y&rdquo; plates</h2>
<p>You'll see cars with Y on the plate. These belong to US personnel; drive as normal.</p>

<h2 id="accidents">If you have an accident</h2>
<p>Call the police on 110 (ambulance and fire 119) even for minor accidents, then your rental company. Insurance may not pay out without a police report.</p>
<div class="book">
  <h3>Rent a car</h3>
  <p><a href="https://www.discovercars.com/japan/naha/oka?a_aid=panamaexpatlife&amp;data1=okinawaislandguide" {AFF}>Compare cars on Discover Cars</a> &middot; <a href="https://qeeq.tpx.lu/ubjxveuH" {AFF}>on QEEQ</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>on Klook</a></p>
  <p>Prefer two wheels? <a href="https://klook.tpx.lu/kc9gJn5C" {AFF}>Scooter rentals in Naha and Ishigaki on Klook</a> (you need a licence that covers motorcycles, plus the right international permit).</p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Can I drive in Okinawa with my licence?", "Only with a 1949 Geneva International Driving Permit, or an official Japanese translation for a few countries' licences."),
    ("Is driving in Okinawa difficult?", "Not usually: roads are good and signs include English, but you drive on the left and Naha traffic is heavy at rush hour."),
],
"sources": [
    ("JAF: driving in Japan (official)", "https://english.jaf.or.jp/use-jaf-more/drive-in-japan"),
    ("JNTO: renting a car in Japan", "https://www.japan.travel/en/plan/getting-around/cars/"),
    ("Toyota Rent a Car: valid licences", "https://rent.toyota.co.jp/global_eng/drive/"),
    ("japan-guide.com: Hiji Falls (expressway toll)", "https://japan-guide.com/e/e7120.html"),
    ("OIST: driving in Okinawa", "https://www.oist.jp/resource-center/driving"),
],
"related": ["/plan/car-rental/", "/plan/getting-around/", "/plan/buses/"],
},

# ------------------------------------------------------------ BUSES
{
"path": "/plan/buses/",
"title": "Okinawa Buses: Routes, Fares, OKICA and Tips | Okinawa Island Guide",
"h1": "Getting around Okinawa by bus",
"kicker": "Plan your trip",
"description": "How to use Okinawa's buses without a car: the four main bus companies, airport limousine and express buses to the north, paying with cash or OKICA, and how to ride.",
"lead": "Okinawa's main island has a good bus network run mainly by four companies: Ryukyu Bus, Naha Bus, Okinawa Bus and Toyo Bus. Express buses link Naha Airport with Nago and Motobu, and airport limousine buses serve the big resort hotels. Buses are slower than driving, and you pay with cash or the OKICA card; mainland IC cards such as Suica don't work on local buses, though they do on the Yui Rail monorail.",
"checked": "2026-11-28",
"facts": [
    ("Main operators", "Ryukyu, Naha, Okinawa, Toyo"),
    ("Pay with", "Cash or OKICA"),
    ("Suica", "Monorail yes; buses no"),
    ("North", "Express 111 / Yanbaru Express"),
],
"body": """
<h2 id="how">How to ride</h2>
<ol>
  <li>Board at the middle door and take a numbered ticket (or tap OKICA).</li>
  <li>Watch the screen at the front: your fare appears next to your ticket number.</li>
  <li>Press the bell before your stop, then pay at the front as you get off. The change machine takes coins and &yen;1,000 notes only.</li>
</ol>

<h2 id="routes">Useful routes</h2>
<ul>
  <li><strong>Express 111:</strong> Naha Airport and Naha Bus Terminal to Nago via the expressway.</li>
  <li><strong>Yanbaru Express:</strong> Naha Airport to Nago, Motobu and Churaumi Aquarium hotels.</li>
  <li><strong>Airport limousine buses:</strong> to the resort areas of Onna, Chatan and the north; reserve ahead for some routes.</li>
  <li><strong>Route 120:</strong> along the west coast from Naha through Chatan and Onna to Nago.</li>
</ul>
<p>Timetables are on the bus companies' sites and the Bus Map Okinawa site. Google Maps covers most routes.</p>

<h2 id="okica">OKICA</h2>
<p>OKICA is Okinawa's own IC card for buses and the monorail, sold at bus terminals and monorail stations and topped up with cash. Mainland cards like Suica work at Yui Rail gates (since 2020) but not on the buses. See <a href="/plan/money-and-payments/">money and payments</a>.</p>
<div class="book">
  <h3>Passes you can buy before you go</h3>
  <p>Tourist bus passes and Yui Rail passes are sold online; check which routes and days a pass covers before you buy.</p>
  <p><!-- TP oig-buspass-klook, oig-yuirail-klook --><a href="https://klook.tpx.lu/Hzo5D61V" {AFF}>Okinawa bus passes on Klook</a> &middot; <a href="https://klook.tpx.lu/1YO7Vgyp" {AFF}>Yui Rail passes on Klook</a></p>
</div>

<h2 id="tips">Tips</h2>
<ul>
  <li>Buses get stuck in Naha's rush hour; allow extra time for flights.</li>
  <li>Services to the far north and east are infrequent. For Yanbaru, a <a href="/plan/car-rental/">car</a> or <a href="/plan/day-trips-from-naha/">day tour</a> is easier.</li>
  <li>Some shuttle buses run between Naha and sights such as Churaumi; see <a href="/plan/getting-around/">getting around</a>.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you use Suica on Okinawa buses?", "No. Local buses take cash or OKICA. Suica and other mainland IC cards work on the Yui Rail monorail."),
    ("Can you get around Okinawa without a car?", "In Naha and along main routes, yes, by monorail and bus; the far north and small islands are much easier with a car or tour."),
],
"sources": [
    ("Visit Okinawa Japan: local buses and OKICA (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/okinawa-by-bus/local-buses/"),
    ("Visit Okinawa Japan: shuttle buses (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/okinawa-by-bus/shuttle-buses/"),
    ("Hoshino Resorts: Okinawa by local bus", "https://hoshinoresorts.com/en/guide/area/okinawa-area/okinawa/okinawa-island/howtoride_bus/"),
    ("Ryukyu Shimpo: Suica on Yui Rail from 2020", "https://ryukyushimpo.jp/news/entry-1087706.html"),
    ("Wikipedia: OKICA", "https://en.wikipedia.org/wiki/OKICA"),
],
"related": ["/plan/getting-around/", "/plan/driving-in-okinawa/", "/plan/naha-airport/"],
},

# ------------------------------------------------------------ SEA LIFE / SAFETY
{
"path": "/plan/dangerous-sea-life/",
"title": "Box Jellyfish, Habu Snakes and Other Okinawa Hazards: Staying Safe | Okinawa Island Guide",
"h1": "Box jellyfish, habu snakes and staying safe",
"kicker": "Plan your trip",
"description": "How to stay safe from Okinawa's box jellyfish (habu kurage), habu snakes, sea snakes, cone shells and stonefish: when the risk is highest, prevention, and what to do if stung or bitten.",
"lead": "Okinawa is very safe, but its nature has a few hazards to know about. The biggest at the beach is the box jellyfish (habu kurage), most common from June to September, when the prefecture issues an advisory. Swim inside jellyfish nets, cover up, and if stung, leave the water and pour vinegar on the sting. On land, habu snakes live in forests and long grass; stick to paths and use a torch at night.",
"checked": "2026-11-28",
"facts": [
    ("Box jellyfish season", "Mainly June to September"),
    ("If stung", "Leave water, vinegar, no rubbing"),
    ("Habu snakes", "Forests, grass, stone walls"),
    ("Emergency", "119 (ambulance)"),
],
"body": """
<h2 id="jellyfish">Box jellyfish (habu kurage)</h2>
<p>Box jellyfish are nearly transparent, about 12 cm across with tentacles up to 1.5 m, and their sting can be dangerous. They're often found in calm, shallow water near the shore. The prefecture's advisory runs from 1 June to 30 September.</p>
<ul>
  <li>Swim inside the nets at managed beaches. See <a href="/things-to-do/beaches/#safety">beach safety</a>.</li>
  <li>Wear a rash guard or wetsuit; it cuts the risk a lot.</li>
  <li>Carry a bottle of household vinegar to the beach.</li>
</ul>
<p><strong>If stung:</strong> leave the water, don't rub the area, pour plenty of vinegar over the tentacles, remove them carefully with tweezers or a cloth, cool the area and get medical help. Don't use fresh water, alcohol or sand. Vinegar is for box jellyfish; for other jellyfish such as the Portuguese man o' war, rinse with seawater instead.</p>

<h2 id="sea">Other sea creatures</h2>
<ul>
  <li><strong>Cone shells:</strong> don't pick up live shells; some have a venomous sting.</li>
  <li><strong>Stonefish and lionfish:</strong> wear reef shoes and don't touch fish.</li>
  <li><strong>Sea snakes:</strong> generally shy; give them space.</li>
  <li><strong>Crown-of-thorns starfish and sea urchins:</strong> don't touch.</li>
</ul>
<p>The general rule: look, don't touch. It protects the coral too. See <a href="/plan/etiquette/#nature">etiquette</a>.</p>

<h2 id="habu">Habu snakes</h2>
<p>Habu are venomous pit vipers up to about 2 m long, found in forests, sugar cane fields, long grass and old stone walls, and more active at night. Bites are rare for visitors who keep to paths. If bitten, keep calm, call 119, and lightly bind the limb above the bite without cutting off circulation.</p>

<h2 id="other">Sun and heat</h2>
<p>Summer sun is intense, and heatstroke is a bigger everyday risk than any animal. Drink water, rest in the shade and use reef-friendly sunscreen.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("When is box jellyfish season in Okinawa?", "Mainly June to September, when Okinawa Prefecture issues its annual advisory, though they can appear from May to October."),
    ("What do you do for a box jellyfish sting?", "Leave the water, don't rub, pour plenty of vinegar on the tentacles, remove them carefully and get medical help."),
],
"sources": [
    ("Okinawa Prefecture: habu jellyfish leaflet (official PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/005/074/r8_english_leaflet.pdf"),
    ("Visit Okinawa Japan: habu jellyfish advisory (official)", "https://visitokinawajapan.com/news-media/habu-jellyfish-outbreak-advisory/"),
    ("Okinawa Churaumi Aquarium: dangerous marine life", "https://churaumi.okinawa/en/area/the-coral-reef/coral-reef-world"),
    ("OIST: dangerous creatures", "https://www.oist.jp/resource-center/dangerous-creatures"),
    ("Urasoe City: dangerous animals", "https://cms.city.urasoe.lg.jp/doc/609e7e893d59ae2434bfefe4/"),
],
"related": ["/things-to-do/beaches/", "/things-to-do/snorkelling-and-diving/", "/plan/okinawa-in-summer/"],
},

# ------------------------------------------------------------ LUGGAGE
{
"path": "/plan/luggage-storage/",
"title": "Luggage Storage, Coin Lockers and Luggage Delivery in Okinawa | Okinawa Island Guide",
"h1": "Luggage storage and delivery in Okinawa",
"kicker": "Plan your trip",
"description": "Where to leave bags in Okinawa: coin lockers at Naha Airport and stations, same-day luggage delivery between the airport and hotels, and hotel bag storage.",
"lead": "Naha Airport has coin lockers on every floor of the terminal, and a counter in the arrivals lobby that stores larger bags and sends them to hotels on the main island the same day. Coin lockers at stations and sights cost roughly &yen;300 to &yen;600. Same-day luggage delivery between Naha Airport and hotels in Naha and nearby cities lets you sightsee bag-free on arrival or departure day.",
"checked": "2026-11-28",
"facts": [
    ("Coin lockers", "About &yen;300&ndash;600"),
    ("Airport", "Lockers on floors 1&ndash;3"),
    ("Same-day delivery", "Airport &harr; main-island hotels"),
    ("Hotels", "Most hold bags before check-in"),
],
"body": """
<h2 id="airport">At Naha Airport</h2>
<ul>
  <li><strong>Coin lockers</strong> are on each floor from the first to the third.</li>
  <li><strong>Bag storage and same-day delivery:</strong> the Yamato Transport counter in the first-floor arrivals lobby stores bags that don't fit in lockers and delivers bags to hotels on the main island the same day.</li>
  <li><strong>Pre-booked delivery:</strong> services sold on Klook and similar sites take bags from the airport to hotels in Naha, Ginowan, Urasoe, Chatan, Tomigusuku and Itoman the same day, or the other way on your last day.</li>
</ul>

<h2 id="town">In town</h2>
<p>Yui Rail stations and some sights have coin lockers. Storage apps also list shops and cafés in Naha that hold bags, including near Makishi, Asahibashi and the airport, from about &yen;600 per bag per day.</p>
<div class="book">
  <h3>Book bag storage</h3>
  <p><!-- TP oig-luggage-radical --><a href="https://radicalstorage.tpx.lu/z8ZM1ym9" {AFF}>Luggage storage in Naha on Radical Storage</a></p>
</div>
<p>Hotels will normally hold bags before check-in and after check-out, even if you're not staying another night. App-based storage in shops and cafés is another option in Naha.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Large suitcases often don't fit coin lockers; look for the big lockers or use a counter.</li>
  <li>Many lockers take only coins or IC cards; carry &yen;100 coins.</li>
  <li>Planning a <a href="/plan/naha-layover/">layover in Naha</a>? Leave bags at the airport.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Are there coin lockers at Naha Airport?", "Yes, on each floor from the first to the third, plus a counter for larger bags in the arrivals lobby."),
    ("Can I send my luggage from Naha Airport to my hotel?", "Yes. Same-day delivery runs to hotels on the main island; drop bags off in the morning."),
],
"sources": [
    ("News On Japan: Naha Airport lockers and Yamato counter", "https://newsonjapan.com/article/140657.php"),
    ("JNTO: luggage storage and delivery", "https://www.japan.travel/plan/getting-around/luggage-storage/"),
    ("Veltra: same-day luggage service, Naha Airport", "https://www.veltra.com/en/asia/japan/okinawa/okinawa_main_island/a/186283"),
    ("Rakuten Travel Experiences: luggage delivery areas", "https://experiences.travel.rakuten.com/experiences/39510"),
],
"related": ["/plan/naha-airport/", "/plan/naha-layover/", "/plan/getting-around/"],
},

# ------------------------------------------------------------ LAYOVER
{
"path": "/plan/naha-layover/",
"title": "Naha Layover: What to Do in Okinawa Between Flights | Okinawa Island Guide",
"h1": "A layover in Naha",
"kicker": "Plan your trip",
"description": "How to make the most of a layover at Naha Airport: what you can do in 4, 6 or 10 hours, getting into the city by monorail, leaving bags, and why you can't sleep in the airport.",
"lead": "Naha Airport is one of the easiest places in Japan for a layover, because the city is so close. The Yui Rail monorail reaches Kokusai-dori in about 15 minutes, and Senagajima's seaside terrace is 15 minutes by taxi. With five hours or more between domestic flights, you have time for lunch in town; for an international connection you'll also need time for immigration both ways. The terminals close overnight, so book a hotel for a late arrival.",
"checked": "2026-11-28",
"facts": [
    ("To Kokusai-dori", "About 15 min by monorail"),
    ("To Senagajima", "About 15 min by taxi"),
    ("Bags", "Lockers and a storage counter"),
    ("Overnight", "Terminals close"),
],
"body": """
<h2 id="plans">What you can do</h2>
<div class="table-wrap"><table>
  <caption>Layover plans from Naha Airport</caption>
  <thead><tr><th scope="col">Time between flights</th><th scope="col">Idea</th></tr></thead>
  <tbody>
    <tr><th scope="row">Under 4 hours</th><td>Stay in the airport: Okinawan food, souvenirs and the observation deck</td></tr>
    <tr><th scope="row">4&ndash;6 hours (domestic)</th><td><a href="/south/senagajima/">Senagajima Umikaji Terrace</a> for lunch with sea and plane views, or Kokusai-dori by monorail</td></tr>
    <tr><th scope="row">6&ndash;10 hours</th><td><a href="/naha/shuri-castle/">Shuri Castle</a> and Kokusai-dori, or Okinawa Outlet Mall Ashibinaa</td></tr>
    <tr><th scope="row">Overnight</th><td>Stay in central Naha; dinner at <a href="/naha/nightlife/">Sakaemachi or Kokusai-dori</a></td></tr>
  </tbody>
</table></div>

<h2 id="practical">Practical tips</h2>
<ul>
  <li><strong>International connections:</strong> you'll clear immigration and customs; allow at least two hours before your next international departure. Check your entry rules first. See <a href="/plan/entry-requirements/">entry requirements</a>.</li>
  <li><strong>Bags:</strong> leave them in a locker or at the storage counter. See <a href="/plan/luggage-storage/">luggage storage</a>.</li>
  <li><strong>Transit tax:</strong> if you leave Japan within 24 hours of arriving, you're normally exempt from the departure tax.</li>
  <li><strong>Overnight:</strong> the terminals close at night, so you can't sleep airside.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Can I leave Naha Airport on a layover?", "Yes, if you have time and meet Japan's entry rules; the city centre is about 15 minutes away by monorail."),
    ("Can you sleep at Naha Airport?", "No, the terminals close overnight."),
],
"sources": [
    ("Yui Rail: Naha Airport area (official)", "https://yui-rail.co.jp/navi/en/?p=246"),
    ("ANA: Umikaji Terrace Senagajima", "https://www.ana.co.jp/en/au/japan-travel-planner/okinawa/0000018.html"),
    ("Sleeping in Airports: Naha Airport hours", "https://www.sleepinginairports.net/guides/okinawa-naha-airport-guide.htm"),
    ("Nation Thailand / Jiji: departure tax transit exemption", "https://www.nationthailand.com/news/world/40068044"),
],
"related": ["/plan/naha-airport/", "/south/senagajima/", "/plan/luggage-storage/"],
},

# ------------------------------------------------------------ RAINY SEASON
{
"path": "/plan/rainy-season/",
"title": "Okinawa Rainy Season (Tsuyu): Dates, Weather and What to Do | Okinawa Island Guide",
"h1": "Okinawa's rainy season (tsuyu)",
"kicker": "Plan your trip",
"description": "When Okinawa's rainy season starts and ends (on average about 10 May to 21 June), what the weather is really like, whether to visit, and rainy-day things to do.",
"lead": "Okinawa's rainy season, tsuyu, comes about a month before mainland Japan's. On average it runs from about 10 May to 21 June on the main island, starting a little earlier on Miyako and Ishigaki, but the dates vary by a couple of weeks each year. It brings grey skies and heavy showers rather than non-stop rain, and prices drop after Golden Week. The weeks just after it ends, in late June and early July, are some of the best of the year.",
"checked": "2026-11-28",
"facts": [
    ("Average dates", "About 10 May &ndash; 21 June"),
    ("2026", "Started 4 May"),
    ("Rainfall", "May 251 mm; June 273 mm"),
    ("Best after", "Late June &ndash; early July"),
],
"body": """
<h2 id="when">When is it?</h2>
<p>The Japan Meteorological Agency announces the start and end each year. On the main island the average is roughly 10 May to 21 June, usually starting around the end of Golden Week. In 2026 it began on 4 May. The season can be short or run into early July.</p>

<h2 id="worth">Should you visit?</h2>
<ul>
  <li><strong>For:</strong> lower prices and fewer crowds after Golden Week, warm sea (around 25&ndash;27&deg;C), lush green forests.</li>
  <li><strong>Against:</strong> boat trips and snorkelling can be cancelled, and beach days are hit and miss.</li>
</ul>
<p>Build flexibility into your plans and keep beach days for the clearest forecasts. See <a href="/plan/okinawa-weather-by-month/">weather by month</a>.</p>

<h2 id="rainy-day">Rainy-day ideas</h2>
<ul>
  <li><a href="/north/churaumi-aquarium/">Churaumi Aquarium</a></li>
  <li><a href="/things-to-do/ryukyu-culture-experiences/">Craft experiences</a>: glass-blowing, bingata, pottery</li>
  <li><a href="/south/okinawa-world/">Okinawa World</a>'s Gyokusendo Cave</li>
  <li><a href="/naha/#makishi">Makishi Public Market</a> and Naha's covered shopping arcades</li>
  <li><a href="/things-to-do/okinawa-soba/">An Okinawa soba crawl</a></li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("When is the rainy season in Okinawa?", "On average about 10 May to 21 June on the main island, but it varies each year."),
    ("Does it rain all day in Okinawa's rainy season?", "Usually not: expect cloudy days with heavy showers and some sunny breaks."),
],
"sources": [
    ("Stars and Stripes Okinawa: 2026 rainy season start", "https://okinawa.stripes.com/community-news/rainy-season-okinawa.html"),
    ("Okinawa Labo: average rainy season dates", "https://okinawa-labo.com/en/end-of-the-rainy-season-in-okinawa-2960"),
    ("Ryukyu Shimpo: rainy season average end 21 June", "https://english.ryukyushimpo.jp/2021/07/06/33835/"),
],
"related": ["/plan/best-time-to-visit/", "/plan/okinawa-weather-by-month/", "/plan/okinawa-in-summer/"],
},

# ------------------------------------------------------------ GOLF
{
"path": "/things-to-do/golf/",
"title": "Golf in Okinawa: Best Courses for Visitors | Okinawa Island Guide",
"h1": "Golf in Okinawa",
"kicker": "Things to do",
"description": "Playing golf in Okinawa as a visitor: the best resort courses on the main island, Miyako and Kohama, typical green fees and rental clubs, booking tips and transfers.",
"lead": "Okinawa has year-round golf, with ocean-view resort courses that welcome visitors. On the main island, popular choices include PGM Golf Resort Okinawa, Kanehide Kise Country Club and Kanucha Golf Course in the north, and The Southern Links near Naha. Visitor green fees at resort courses typically start around &yen;12,000&ndash;20,000, more at weekends, and most rent clubs and shoes. Winter, from November to March, is the most comfortable season.",
"checked": "2026-11-28",
"facts": [
    ("Season", "Year-round; best Nov&ndash;Mar"),
    ("Green fees", "From about &yen;12,000&ndash;20,000"),
    ("Rental clubs", "Widely available"),
    ("Outer islands", "Miyako, Kohama"),
],
"body": """
<h2 id="courses">Courses to know</h2>
<div class="table-wrap"><table>
  <caption>Resort golf courses in Okinawa</caption>
  <thead><tr><th scope="col">Course</th><th scope="col">Area</th><th scope="col">Notes</th></tr></thead>
  <tbody>
    <tr><th scope="row">PGM Golf Resort Okinawa</th><td>Onna area</td><td>Sea views; supervised by pro Isao Aoki</td></tr>
    <tr><th scope="row">Kanehide Kise Country Club</th><td>Nago</td><td>Forest and ocean holes</td></tr>
    <tr><th scope="row">Kanucha Golf Course</th><td>Nago (east coast)</td><td>Part of Kanucha Resort; multilingual cart navigation</td></tr>
    <tr><th scope="row">The Atta Terrace Golf Resort</th><td>Onna</td><td>Upscale resort course</td></tr>
    <tr><th scope="row">The Southern Links</th><td>South (Yaese)</td><td>Seaside links near the airport</td></tr>
    <tr><th scope="row">Motobu Green Park</th><td>Motobu</td><td>Short course; very cheap and casual</td></tr>
    <tr><th scope="row">Miyako and Kohama courses</th><td>Outer islands</td><td>Shigira Bay, Emerald Coast, Kohamajima Country Club</td></tr>
  </tbody>
</table></div>

<h2 id="tips">Booking tips</h2>
<ul>
  <li>Check what's included: cart, caddie or self-play, lunch, the local golf tax and locker.</li>
  <li>Some courses need a minimum of three or four players, or charge extra for two.</li>
  <li>Courses near Naha suit an arrival or departure day; northern courses suit a stay in Onna or Nago.</li>
  <li>Prices change by season and day; weekends and holidays cost more.</li>
  <li>Transfers with golf bags are easier with a <a href="/things-to-do/private-tours/">private car</a> or rental.</li>
</ul>
<div class="book">
  <h3>Book a round</h3>
  <p><!-- TP oig-golf-klook --><a href="https://klook.tpx.lu/PCyZtTMJ" {AFF}>Okinawa golf on Klook</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20golf&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Can visitors play golf in Okinawa?", "Yes. Most resort courses welcome visitors and rent clubs and shoes."),
    ("When is the best time for golf in Okinawa?", "November to March, when it's warm but not hot or humid."),
],
"sources": [
    ("Okinawa Sports Island: resort golf guide (official PDF)", "https://okinawasportsisland.jp/wp-content/uploads/2018/05/1012_RESORT-GOLF-OKINAWA_en.pdf"),
    ("JNTO: PGM Golf Resort Okinawa", "https://www.japan.travel/en/sports/golf/courses/pgm-golf-resort-okinawa"),
    ("JNTO: Kanucha Golf Course", "https://www.japan.travel/en/sports/golf/courses/kanucha-golf-course"),
    ("tsunagu Japan: Okinawa resort golf fees", "https://www.tsunagujapan.com/en/wow_01119/"),
    ("Monkey Travel: Okinawa golf booking terms", "https://www.monkeytravel.com/jp/en/okinawa-golf-courses-guide/blog/guide.php"),
],
"related": ["/central/onna/", "/north/nago/", "/plan/okinawa-in-winter/"],
},

# ------------------------------------------------------------ HIKING
{
"path": "/things-to-do/hiking-and-waterfalls/",
"title": "Hiking and Waterfalls in Okinawa: Hiji Falls and Yanbaru Trails | Okinawa Island Guide",
"h1": "Hiking and waterfalls in Okinawa",
"kicker": "Things to do",
"description": "The best hikes and waterfalls in Okinawa: Hiji Falls (26 m, &yen;500), Ta-taki river walk, Yanbaru forest trails, Daisekirinzan, and Iriomote's Pinaisara Falls, with safety tips.",
"lead": "Okinawa's best hiking is in the subtropical Yanbaru forest in the north of the main island and on Iriomote. The classic walk is to Hiji Falls in Kunigami, the main island's largest waterfall at 26 m: about 1.5 km each way on a well-kept trail with plenty of steps, taking 40 minutes or so each way. Entry is &yen;500 for adults. Go in the cooler months if you can, start early and carry plenty of water.",
"checked": "2026-11-28",
"facts": [
    ("Top hike", "Hiji Falls, 26 m"),
    ("Hiji Falls entry", "&yen;500 adults, &yen;300 children"),
    ("Best season", "October to April"),
    ("Also", "Iriomote's Pinaisara Falls"),
],
"body": """
<h2 id="hiji">Hiji Falls</h2>
<p>The trail starts at the Hiji Otaki campsite in Kunigami village and follows the river through the forest, crossing a suspension bridge, to the 26 m falls. Allow about 90 minutes to two hours round trip. Hours are 9:00 to 18:00 from April to October and 9:00 to 17:30 from November to March, with last entry at 16:00 and 15:00 respectively. Swimming in the pool below the falls is not allowed. It's about two hours by car from Naha. See <a href="/north/yanbaru/">Yanbaru</a>.</p>

<h2 id="more">More hikes</h2>
<ul>
  <li><strong>Ta-taki (Nago):</strong> a short river walk where you wade upstream to a small waterfall; wear water shoes and go with a guide after rain.</li>
  <li><strong>Daisekirinzan (Kunigami):</strong> a paid park with easy marked loops among limestone pinnacles near Cape Hedo, with sea views.</li>
  <li><strong>Yanbaru Forest trails:</strong> guided night walks are the best chance of seeing wildlife such as the Okinawa rail.</li>
  <li><strong>Iriomote:</strong> Pinaisara Falls, Okinawa's highest, by kayak and hike; see <a href="/islands/iriomote/">Iriomote</a>.</li>
</ul>

<h2 id="safety">Safety</h2>
<ul>
  <li>Summer heat is the biggest risk; carry at least a litre of water each.</li>
  <li>Stay on trails: habu snakes live in the forest. See <a href="/plan/dangerous-sea-life/#habu">staying safe</a>.</li>
  <li>Rivers rise quickly after heavy rain; don't enter them in bad weather.</li>
</ul>
<div class="book">
  <h3>Guided hikes</h3>
  <p><!-- TP oig-hiking-klook --><a href="https://klook.tpx.lu/urDOxpFj" {AFF}>Okinawa hiking tours on Klook</a> &middot; <a href="https://klook.tpx.lu/G11ArYvV" {AFF}>Yanbaru tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20hiking&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is the Hiji Falls hike?", "About 1.5 km each way; allow 90 minutes to two hours round trip."),
    ("How much is Hiji Falls?", "&yen;500 for adults and &yen;300 for children."),
],
"sources": [
    ("japan-guide.com: Hiji Waterfall", "https://japan-guide.com/e/e7120.html"),
    ("Japan Tourism Agency: Hiji Falls (90-min round trip)", "https://www.mlit.go.jp/tagengo-db/common/001548603.docx"),
    ("Feel Japan: Hiji Falls fees", "https://feeljapan.net/okinawa-en/spot/hijiootaki"),
    ("JapanTravel: Hiji Falls hours", "https://zh-hans.japantravel.com/okinawa/hiji-falls/8269"),
    ("JNTO: Hiji Otaki Falls (access)", "https://www.japan.travel/en/spot/588/"),
],
"related": ["/north/yanbaru/", "/islands/iriomote/", "/things-to-do/kayaking-and-sup/"],
},

# ------------------------------------------------------------ KAYAK
{
"path": "/things-to-do/kayaking-and-sup/",
"title": "Mangrove Kayaking and SUP in Okinawa | Okinawa Island Guide",
"h1": "Mangrove kayaking and SUP in Okinawa",
"kicker": "Things to do",
"description": "Where to kayak through mangroves and try stand-up paddleboarding in Okinawa: Okukubi and Hija rivers, Gesashi Bay, Ishigaki and Iriomote, with tides, seasons and tours.",
"lead": "Paddling through mangroves is one of Okinawa's easiest outdoor activities, suitable for beginners and children. On the main island, the main spots are the Okukubi River in Kin, the Hija River near Kadena, and Gesashi Bay in Higashi, whose mangrove forest is a national natural monument and the largest on the main island. Iriomote and Ishigaki have even bigger mangroves. Tours run all year and are planned around the tide.",
"checked": "2026-11-28",
"facts": [
    ("Main island", "Okukubi, Hija, Gesashi"),
    ("Biggest", "Iriomote (Nakama, Urauchi)"),
    ("Season", "All year"),
    ("Ages", "Most tours from about 5"),
],
"body": """
<h2 id="spots">Where to paddle</h2>
<ul>
  <li><strong>Okukubi River (Kin):</strong> all four of the main island's mangrove species; tours often paddle down to the sea.</li>
  <li><strong>Hija River (Kadena/Yomitan):</strong> the main island's largest river, with sunset tours; handy for Chatan and Onna.</li>
  <li><strong>Gesashi Bay (Higashi):</strong> primeval mangrove forest in Yanbaru, a national natural monument.</li>
  <li><strong><a href="/islands/iriomote/">Iriomote</a>:</strong> the Nakama and Urauchi rivers, often combined with waterfall hikes.</li>
  <li><strong><a href="/islands/ishigaki/">Ishigaki</a>:</strong> the Miyara River and Nagura Bay.</li>
</ul>

<h2 id="sup">Stand-up paddleboarding</h2>
<p>Calm bays such as those around Onna, the Kerama Islands and Ishigaki suit SUP, and many operators offer sunrise or sunset sessions and clear-bottom kayaks over coral.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Tour times depend on the tide, so they change day to day.</li>
  <li>Wear quick-dry clothes, a hat and water shoes; bring a dry bag for your phone.</li>
  <li>In summer, choose an early or sunset slot to avoid the heat.</li>
</ul>
<div class="book">
  <h3>Book a kayak tour</h3>
  <p><!-- TP oig-kayak-* --><a href="https://klook.tpx.lu/b5NxRBHr" {AFF}>Mangrove kayak tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/zTNFrkz0" {AFF}>on KKday</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20kayak&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Where can you kayak in mangroves on Okinawa's main island?", "The Okukubi River in Kin, the Hija River near Kadena and Gesashi Bay in Higashi are the main spots."),
    ("Is mangrove kayaking suitable for beginners?", "Yes. Waters are calm, and guided tours include a short lesson."),
],
"sources": [
    ("Activity Japan: Okinawa mangrove guide", "https://en.activityjapan.com/feature/okinawa-mangrove"),
    ("Activity Japan: Gesashi mangroves (natural monument)", "https://en.activityjapan.com/feature/okinawa_mangrove_canoe_kayak/"),
    ("Activity Japan: mangrove species by area", "https://en.activityjapan.com/feature/okinawa_mangrove_organism"),
    ("KKday: Gesashi River mangrove canoe", "https://www.kkday.com/en/product/574135"),
    ("Veltra: Hija River sunset kayak", "https://www.veltra.com/en/asia/japan/okinawa/okinawa_main_island/a/185221"),
],
"related": ["/islands/iriomote/", "/north/yanbaru/", "/things-to-do/snorkelling-and-diving/"],
},

# ------------------------------------------------------------ NIGHTLIFE
{
"path": "/naha/nightlife/",
"title": "Naha Nightlife: Izakaya, Sakaemachi, Yatai Mura and Live Music | Okinawa Island Guide",
"h1": "Naha nightlife and izakaya",
"kicker": "Main island",
"description": "Where to go out in Naha: Sakaemachi Market's tiny bars, Kokusai-dori Yatai Mura's food stalls, min'yo folk music bars, awamori and Orion beer, and getting home.",
"lead": "Naha's nightlife is about food and drink rather than clubs. Kokusai-dori Yatai Mura, opened in 2015, packs about 20 small food stalls into an alley off the main street. Sakaemachi Market near Asato station, a post-war market dating from 1955, turns into a maze of tiny izakaya after dark and is a local favourite. For music, look for min'yo bars, where sanshin players perform Okinawan folk songs.",
"checked": "2026-11-28",
"facts": [
    ("Easiest", "Kokusai-dori Yatai Mura"),
    ("Most local", "Sakaemachi Market (Asato)"),
    ("Music", "Min'yo folk bars"),
    ("Drink", "Awamori, Orion beer"),
],
"body": """
<h2 id="where">Where to go</h2>
<ul>
  <li><strong>Kokusai-dori Yatai Mura:</strong> about 20 stalls selling skewers, Okinawa soba, sushi, seafood and drinks, with a lively, shared-table atmosphere. A good first night out.</li>
  <li><strong>Sakaemachi Market:</strong> about 15 minutes' walk from Kokusai-dori, next to Asato monorail station. By day a retro market, by night dozens of tiny bars and izakaya.</li>
  <li><strong><a href="/naha/#makishi">Makishi Public Market</a> area:</strong> eat seafood bought downstairs and cooked upstairs, then wander the arcades.</li>
  <li><strong>Matsuyama and Kume:</strong> Naha's bar and club district, more for locals and late nights.</li>
  <li><strong><a href="/central/okinawa-city-koza/">Koza</a>:</strong> a short drive north for live rock and blues.</li>
</ul>

<h2 id="drink">What to drink</h2>
<ul>
  <li><strong>Awamori:</strong> Okinawa's rice spirit, usually served with water or ice. Aged <em>kusu</em> is smoother.</li>
  <li><strong>Orion beer:</strong> the local lager, everywhere.</li>
  <li><strong>Shikuwasa sours:</strong> local citrus with shochu or awamori.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Many small bars are cash only and some charge a small table fee (<em>otoshi</em>).</li>
  <li>The monorail's last trains leave around 23:30; taxis in central Naha are inexpensive.</li>
  <li>Don't drink and drive; take a taxi or a <em>daiko</em> (designated driver) service. See <a href="/plan/driving-in-okinawa/">driving</a>.</li>
</ul>
<div class="book">
  <h3>Food and bar tours</h3>
  <p><a href="https://www.viator.com/searchResults/all?text=Naha%20food%20tour&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>Naha food and bar tours on Viator</a> &middot; <a href="https://www.getyourguide.com/s/?q=Naha%20food%20tour&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Where is the best nightlife in Naha?", "Kokusai-dori Yatai Mura is easiest for visitors; Sakaemachi Market near Asato station is the local favourite."),
    ("What time does the Naha monorail stop?", "The last trains leave around 23:30."),
],
"sources": [
    ("GLT Japan: Kokusaidori Yataimura (opened 2015)", "https://www.gltjp.com/en/directory/item/13966"),
    ("OCVB MICE: Sakaemachi night market bar hopping", "https://mice.okinawastory.jp/en/en-contents/contents-all/c-45436/"),
    ("JapanTravel: Sakaemachi after dark", "https://en.jal.japantravel.com/okinawa/sakaemachi-after-dark/69697"),
    ("Viator: Sakaemachi bar hopping (market built 1955)", "https://www.viator.com/Okinawa-tours/Wine-Beer-and-Spirits/d5614-tag21575"),
],
"related": ["/naha/", "/things-to-do/okinawan-food/", "/central/okinawa-city-koza/"],
},

# ------------------------------------------------------------ SOBA
{
"path": "/things-to-do/okinawa-soba/",
"title": "Okinawa Soba: What It Is and the Best Shops to Try | Okinawa Island Guide",
"h1": "Okinawa soba: where to eat it",
"kicker": "Things to do",
"description": "A guide to Okinawa soba, the island's wheat-noodle soup: soki and sanmai-niku toppings, juushii rice, and famous shops like Kishimoto Shokudo (since 1905) and Shuri Soba.",
"lead": "Okinawa soba is the island's comfort food: thick wheat noodles (no buckwheat, despite the name) in a light pork and bonito broth, topped with stewed pork. Order soki soba for pork ribs or sanmai-niku for pork belly, and add a side of juushii, Okinawan seasoned rice. Motobu town is famous for it, including Kishimoto Shokudo, which has made soba the same way since 1905. A bowl usually costs well under &yen;1,000.",
"checked": "2026-11-28",
"facts": [
    ("Noodles", "Wheat, not buckwheat"),
    ("Toppings", "Soki (ribs), sanmai-niku (belly)"),
    ("Side", "Juushii rice"),
    ("Soba town", "Motobu"),
],
"body": """
<h2 id="what">What to order</h2>
<ul>
  <li><strong>Okinawa soba:</strong> the basic bowl with slices of pork, fish cake and spring onion.</li>
  <li><strong>Soki soba:</strong> with tender stewed pork spare ribs.</li>
  <li><strong>Tebichi soba:</strong> with slow-cooked pig's trotters.</li>
  <li><strong>Yaeyama and Miyako soba:</strong> island styles with thinner or round noodles.</li>
</ul>
<p>Add a few drops of <em>koregusu</em>, chillies steeped in awamori, from the bottle on the table.</p>

<h2 id="shops">Shops to try</h2>
<ul>
  <li><strong>Kishimoto Shokudo (Motobu):</strong> founded in 1905, famous for its bonito broth and hand-made noodles. Expect a queue at lunch; the Yaedake branch nearby has more seats. About 10 minutes from <a href="/north/churaumi-aquarium/">Churaumi</a>.</li>
  <li><strong>Shuri Soba (Naha):</strong> clear, delicate broth, near <a href="/naha/shuri-castle/">Shuri Castle</a>; often sells out early in the afternoon.</li>
  <li><strong>Motobu's &ldquo;soba road&rdquo;:</strong> many family-run shops along the roads around Motobu.</li>
</ul>
<p>Soba shops are often cash only and close mid-afternoon or when they sell out. See more dishes in our <a href="/things-to-do/okinawan-food/">Okinawan food guide</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa soba made from buckwheat?", "No. It's made from wheat flour, closer in texture to udon."),
    ("What is soki soba?", "Okinawa soba topped with stewed pork spare ribs."),
],
"sources": [
    ("NAVITIME: Kishimoto Shokudo (founded 1905)", "https://japantravel.navitime.com/en/area/jp/spot/02301-1300756/"),
    ("JapanTravel: Kishimoto Shokudo", "https://en.jal.japantravel.com/okinawa/kishimoto-shokudo/64705"),
    ("Matcha: Okinawa soba shops (Shuri Soba)", "https://matcha-jp.com/en/11803"),
    ("Hamoni: Motobu noodle shops", "https://hamoni.jp/en/area/okinawa/kunigami/motobu/shops/noodles"),
],
"related": ["/things-to-do/okinawan-food/", "/north/motobu/", "/naha/nightlife/"],
},

# ------------------------------------------------------------ SENAGAJIMA
{
"path": "/south/senagajima/",
"title": "Senagajima Umikaji Terrace: Seaside Shops 15 Minutes from Naha Airport | Okinawa Island Guide",
"h1": "Senagajima and Umikaji Terrace",
"kicker": "Main island",
"description": "Visiting Senagajima Island and Umikaji Terrace near Naha Airport: white terraced shops and cafés, sunset and plane-spotting views, the Ryujin no Yu hot spring, and how to get there.",
"lead": "Senagajima is a small island joined to the main island by a sea road, about 15 minutes by car from Naha Airport. Its Umikaji Terrace is a hillside of white, terraced shops and cafés facing the sea, often compared to the Mediterranean, with more than 40 shops open roughly 10:00 to 21:00. It's popular at sunset and for watching planes land just offshore, which makes it a handy stop on your first or last day.",
"checked": "2026-11-28",
"facts": [
    ("From Naha Airport", "About 15 min by car"),
    ("Shops", "40+, about 10:00&ndash;21:00"),
    ("Best time", "Late afternoon to sunset"),
    ("Hot spring", "Ryujin no Yu (Senagajima Hotel)"),
],
"body": """
<h2 id="do">What to do</h2>
<ul>
  <li>Eat and shop at Umikaji Terrace: cafés, Okinawan sweets, local crafts and sea-view restaurants.</li>
  <li>Watch the sunset over the East China Sea, with planes coming in to land at Naha Airport.</li>
  <li>Soak in Ryujin no Yu, a natural hot spring at the Senagajima Hotel next door.</li>
  <li>Walk down to the small beach below the terrace.</li>
</ul>

<h2 id="getting-there">Getting there</h2>
<p>Drive about 15 minutes from Naha Airport; there's parking at the terrace. By public transport, take the Yui Rail to Akamine Station and then a local bus (about 17 to 20 minutes), or a bus from Naha Airport. It works well on a <a href="/plan/naha-layover/">layover</a> or before a late flight.</p>
<p>Nearby, Toyosaki has Okinawa Outlet Mall Ashibinaa, the iias Okinawa Toyosaki mall and Toyosaki beach. See also <a href="/south/itoman/">Itoman</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How far is Umikaji Terrace from Naha Airport?", "About 15 minutes by car."),
    ("What time is Umikaji Terrace open?", "Roughly 10:00 to 21:00; hours vary by shop."),
],
"sources": [
    ("ANA: Umikaji Terrace Senagajima (access and hours)", "https://ana.co.jp/en/jp/japan-travel-planner/okinawa/0000018.html"),
    ("GLT Japan: Umikaji Terrace", "https://www.gltjp.com/en/directory/item/13968"),
    ("Visit Okinawa Japan: shuttle buses (official)", "https://visitokinawajapan.com/?p=17113"),
    ("Yui Rail: Naha Airport area (official)", "https://yui-rail.co.jp/navi/en/?p=246"),
],
"related": ["/plan/naha-layover/", "/south/itoman/", "/things-to-do/sunset-and-photo-spots/"],
},

# ------------------------------------------------------------ HONEYMOON
{
"path": "/plan/okinawa-honeymoon/",
"title": "Okinawa Honeymoon and Couples Guide | Okinawa Island Guide",
"h1": "An Okinawa honeymoon",
"kicker": "Plan your trip",
"description": "Planning an Okinawa honeymoon or couples' trip: the best areas and islands for romance, the best months, private boat trips, sunset spots, and how to combine Okinawa with Tokyo or Kyoto.",
"lead": "Okinawa makes an easy honeymoon add-on to a Japan trip: a short flight from Tokyo or Osaka to beaches, sunsets and quiet islands. For resort style, base yourself on the Onna coast or Motobu; for a more remote feel, add Miyako for its beaches or Ishigaki and Taketomi for island life. The best months are April to early May and late June to October, with typhoon risk from July to September.",
"checked": "2026-11-28",
"facts": [
    ("Resort coast", "Onna, Motobu"),
    ("Islands", "Miyako, Ishigaki, Taketomi"),
    ("Best months", "Apr&ndash;early May, late Jun&ndash;Oct"),
    ("Combine with", "Tokyo or Kyoto"),
],
"body": """
<h2 id="where">Where to stay</h2>
<ul>
  <li><strong><a href="/central/onna/">Onna</a>:</strong> the main resort coast, with beachfront hotels and sunsets at Cape Manzamo.</li>
  <li><strong><a href="/north/motobu/">Motobu</a>:</strong> quieter, close to Kouri Island and Churaumi.</li>
  <li><strong><a href="/islands/miyako/">Miyako</a>:</strong> some of Japan's best beaches and luxury resorts on Irabu and Shimoji.</li>
  <li><strong><a href="/islands/ishigaki/">Ishigaki</a> and <a href="/islands/taketomi/">Taketomi</a>:</strong> island-hopping, stargazing and traditional villages.</li>
</ul>
<p>See <a href="/where-to-stay/">where to stay</a> for areas.</p>

<h2 id="ideas">Ideas for couples</h2>
<ul>
  <li>Sunset at <a href="/things-to-do/sunset-and-photo-spots/">Cape Manzamo or 17END</a></li>
  <li>A private boat to the <a href="/islands/kerama/">Kerama Islands</a> or a sunset cruise</li>
  <li>Stargazing on Ishigaki or <a href="/islands/small-yaeyama-islands/#hateruma">Hateruma</a></li>
  <li>A glass-blowing or pottery class together; see <a href="/things-to-do/ryukyu-culture-experiences/">culture experiences</a></li>
  <li>A <a href="/things-to-do/private-tours/">private driver</a> for a day in the north</li>
</ul>

<h2 id="combine">Combining with mainland Japan</h2>
<p>Put Okinawa at the end of your trip as the relaxing part. See <a href="/plan/japan-and-okinawa-itinerary/">adding Okinawa to a Japan trip</a>.</p>
<div class="book">
  <h3>Plan it</h3>
  <p><a href="https://klook.tpx.lu/F9mwUKcV" {AFF}>Private tours on Klook</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20sunset%20cruise&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>Sunset cruises on Viator</a> &middot; <a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Flights on Aviasales</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa good for a honeymoon?", "Yes: beaches, resorts and quiet islands, a short flight from Tokyo or Osaka."),
    ("Which Okinawa island is best for a honeymoon?", "Miyako for beaches and luxury resorts; Ishigaki for island-hopping; the main island's Onna coast for convenience."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/where-to-stay/", "/islands/which-okinawa-island/", "/plan/japan-and-okinawa-itinerary/"],
},

# ------------------------------------------------------------ ISHIGAKI 3 DAYS
{
"path": "/islands/ishigaki-itinerary-3-days/",
"title": "3 Days in Ishigaki: Itinerary with Taketomi and Iriomote | Okinawa Island Guide",
"h1": "3 days in Ishigaki: an itinerary",
"kicker": "Islands",
"description": "A 3-day Ishigaki itinerary: Kabira Bay and the north coast, a day trip to Taketomi and Iriomote, and snorkelling or manta diving, with ferry and car tips.",
"lead": "Three days on Ishigaki lets you see the island and its neighbours. Spend day 1 driving the island, with Kabira Bay, Tamatorizaki and the north coast; day 2 on a ferry day trip to Iriomote and Taketomi; and day 3 snorkelling or diving, perhaps with manta rays. Rent a car for day 1, and stay near the port in Ishigaki town to make the ferry day easy.",
"checked": "2026-11-28",
"facts": [
    ("Base", "Ishigaki town, near the port"),
    ("Day trips", "Taketomi, Iriomote"),
    ("Car", "Day 1"),
    ("Book ahead", "Ferries and tours in summer"),
],
"body": """
<h2 id="day1">Day 1: around Ishigaki</h2>
<p>Drive to <a href="/islands/ishigaki/">Kabira Bay</a> and take a glass-bottom boat (no swimming in the bay), then on to Tamatorizaki viewpoint and Hirakubozaki lighthouse in the far north. Stop at a beach on the way back and finish with Ishigaki beef in town.</p>

<h2 id="day2">Day 2: Iriomote and Taketomi</h2>
<p>Take an early fast ferry to <a href="/islands/iriomote/">Iriomote</a> for a river cruise or mangrove kayak, then stop at <a href="/islands/taketomi/">Taketomi</a> on the way back for a buffalo cart ride and sunset at Nishi Pier. Package tickets combine the ferries and tours.</p>

<h2 id="day3">Day 3: in the water</h2>
<p>Snorkel or dive with a local shop; Ishigaki is known for manta rays, often seen at the Manta Scramble site, especially in the warmer months. Not a swimmer? Try <a href="/islands/small-yaeyama-islands/">Kohama or Kuroshima</a> by bicycle instead.</p>
<div class="book">
  <h3>Book Ishigaki tours</h3>
  <p><a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/WZwRDx2S" {AFF}>on KKday</a> &middot; <a href="https://klook.tpx.lu/dc4ns1eX" {AFF}>Iriomote tours on Klook</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Is 3 days enough for Ishigaki?", "Yes, for Ishigaki plus a day trip to Iriomote and Taketomi and a day in the water."),
    ("Can you do Iriomote and Taketomi in one day?", "Yes, with an early ferry; package tickets combine both."),
],
"sources": [
    ("japan-guide.com: getting to the Yaeyama Islands", "https://www.japan-guide.com/e/e7202.html"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/islands/ishigaki/", "/islands/island-hopping/", "/islands/iriomote/"],
},

# ------------------------------------------------------------ MIYAKO 3 DAYS
{
"path": "/islands/miyako-itinerary-3-days/",
"title": "3 Days in Miyako: Beaches, Bridges and Snorkelling | Okinawa Island Guide",
"h1": "3 days in Miyako: an itinerary",
"kicker": "Islands",
"description": "A 3-day Miyako itinerary: Yonaha Maehama and Kurima, Irabu and Shimoji with 17END and Toriike, Ikema and Cape Higashi-Hennazaki, plus snorkelling.",
"lead": "Miyako is all about beaches and bridges, so three days with a rental car works well. Day 1 covers the south, with Yonaha Maehama Beach and Kurima Island; day 2 crosses the Irabu Bridge to Irabu and Shimoji for 17END, Toriike and Sawada Beach; and day 3 goes north to Ikema Island and east to Cape Higashi-Hennazaki, with time to snorkel.",
"checked": "2026-11-28",
"facts": [
    ("Car", "Essential"),
    ("Bridges", "Irabu, Kurima, Ikema"),
    ("Top beach", "Yonaha Maehama"),
    ("Snorkel", "Nakanoshima, Aragusuku"),
],
"body": """
<h2 id="day1">Day 1: the south</h2>
<p>Start at Yonaha Maehama, Miyako's most famous beach, then cross the bridge to Kurima Island for views back across the strait. Watch the sunset from the beach.</p>

<h2 id="day2">Day 2: Irabu and Shimoji</h2>
<p>Drive across the <a href="/islands/irabu-and-shimoji/">Irabu Bridge</a> to 17END at the end of Shimojishima Airport's runway (best at low tide), the Toriike ponds and Sawada Beach, then snorkel at Nakanoshima Beach.</p>

<h2 id="day3">Day 3: the north and east</h2>
<p>Head to Ikema Island over its bridge, then across to Cape Higashi-Hennazaki, a long, narrow cape with a lighthouse. Snorkel at Aragusuku or Shigira on the way back, or join a boat trip to the Yabiji reefs.</p>
<div class="book">
  <h3>Book Miyako tours</h3>
  <p><a href="https://klook.tpx.lu/nVDWcWjt" {AFF}>Miyako tours on Klook</a> &middot; <a href="https://klook.tpx.lu/qSckODoc" {AFF}>Snorkelling on Klook</a> &middot; <a href="https://klook.tpx.lu/0RicyoIW" {AFF}>Car rental on Klook</a></p>
</div>
<p>See <a href="/islands/miyako/">Miyako</a> for more.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is 3 days enough for Miyako?", "Yes, with a car: you can see the main beaches, all three bridges and snorkel."),
    ("Do you need a car on Miyako?", "Practically yes. Buses are limited, and the best sights are spread out."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("Visit Okinawa Japan: Shimoji Island (official)", "https://visitokinawajapan.com/?p=1708"),
    ("Watabi: Miyakojima guide", "https://watabi.org/en/articles/miyakojima-guide"),
],
"related": ["/islands/miyako/", "/islands/irabu-and-shimoji/", "/islands/island-hopping/"],
},

# ------------------------------------------------------------ SUMMER
{
"path": "/plan/okinawa-in-summer/",
"title": "Okinawa in Summer (July&ndash;September): Weather, Typhoons and Tips | Okinawa Island Guide",
"h1": "Okinawa in summer",
"kicker": "Plan your trip",
"description": "Visiting Okinawa in July, August and September: hot sunny weather, 29&deg;C seas, typhoon risk, box jellyfish, Eisa and fireworks festivals, prices and crowds.",
"lead": "Summer is peak beach season in Okinawa. July and August average highs of about 31&deg;C, with sea temperatures around 29&deg;C and the most sunshine of the year. It's also typhoon season, peaking in August and September, and box jellyfish season, so swim inside nets. Prices are highest in late July and August, when Japanese school holidays begin. Early July, just after the rainy season, is often the sweet spot.",
"checked": "2026-11-28",
"facts": [
    ("Highs", "About 30&ndash;31&deg;C"),
    ("Sea", "About 28&ndash;29&deg;C"),
    ("Typhoons", "Peak Aug&ndash;Sep"),
    ("Busiest", "Late July&ndash;August"),
],
"body": """
<h2 id="weather">Weather</h2>
<p>Expect hot, humid days, strong sun and short tropical showers. July has the most sunshine; August is wetter, mainly because of typhoons. See <a href="/plan/okinawa-weather-by-month/">weather by month</a>.</p>

<h2 id="typhoons">Typhoons</h2>
<p>A typhoon can stop flights, ferries and tours for one to three days. Buy <a href="/plan/travel-insurance/">travel insurance</a>, keep your plans flexible and read our <a href="/plan/typhoons/">typhoon guide</a>.</p>

<h2 id="do">What to do</h2>
<ul>
  <li>Beaches and <a href="/things-to-do/snorkelling-and-diving/">snorkelling</a>, with the warmest water of the year</li>
  <li>Island trips to the <a href="/islands/kerama/">Keramas</a>, <a href="/islands/miyako/">Miyako</a> and <a href="/islands/ishigaki/">Ishigaki</a></li>
  <li><a href="/things-to-do/festivals-and-events/">Festivals</a>: Eisa around Obon, fireworks and beach parties</li>
  <li>Sunset <a href="/things-to-do/kayaking-and-sup/">kayak tours</a> to avoid the midday heat</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Swim inside jellyfish nets and wear a rash guard; see <a href="/plan/dangerous-sea-life/">staying safe</a>.</li>
  <li>Use strong, reef-friendly sunscreen, and plan sightseeing for mornings and evenings.</li>
  <li>Book hotels, rental cars and tours early for August.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Is summer a good time to visit Okinawa?", "For beaches, yes: it's hot and sunny with the warmest sea, but typhoons and crowds peak in August and September."),
    ("How hot is Okinawa in August?", "Average highs are about 31&deg;C with high humidity."),
],
"sources": [
    ("Japan Meteorological Agency: Naha climate normals", "https://www.data.jma.go.jp/obd/stats/etrn/view/nml_sfc_ym.php?prec_no=91&block_no=47936"),
    ("Visit Okinawa Japan: habu jellyfish advisory (official)", "https://visitokinawajapan.com/news-media/habu-jellyfish-outbreak-advisory/"),
],
"related": ["/plan/best-time-to-visit/", "/plan/typhoons/", "/plan/dangerous-sea-life/"],
},

# ------------------------------------------------------------ SPRING
{
"path": "/plan/okinawa-in-spring/",
"title": "Okinawa in Spring (March&ndash;May): Weather, Beaches and Golden Week | Okinawa Island Guide",
"h1": "Okinawa in spring",
"kicker": "Plan your trip",
"description": "Visiting Okinawa in March, April and May: warm, pleasant weather, the start of beach season, Golden Week crowds and prices, and the rainy season from mid-May.",
"lead": "Spring is one of the most comfortable times to visit Okinawa. Highs climb from about 21&deg;C in March to 27&deg;C in May, beaches open for the season from around March and April, and the humidity hasn't yet built. Avoid Golden Week (late April to early May) if you can, when Japanese travellers fill flights and hotels, and note that the rainy season usually starts around mid-May.",
"checked": "2026-11-28",
"facts": [
    ("Highs", "21&deg;C (Mar) to 27&deg;C (May)"),
    ("Sea", "About 22&ndash;25&deg;C"),
    ("Avoid", "Golden Week (late Apr&ndash;early May)"),
    ("Rainy season", "From about mid-May"),
],
"body": """
<h2 id="months">Month by month</h2>
<ul>
  <li><strong>March:</strong> mild, with the sea still cool for some; whale-watching season ends and beaches start to open.</li>
  <li><strong>April:</strong> the best spring month: warm, settled weather, fewer crowds before Golden Week.</li>
  <li><strong>May:</strong> Golden Week at the start, then the rainy season, with lower prices after the holiday.</li>
</ul>

<h2 id="do">What to do</h2>
<ul>
  <li>Hikes and <a href="/things-to-do/hiking-and-waterfalls/">waterfalls</a> before the summer heat</li>
  <li>Beach days and the first <a href="/islands/kerama/">Kerama</a> trips of the year</li>
  <li><a href="/things-to-do/whale-watching/">Whale watching</a> until about late March</li>
  <li>Sightseeing at <a href="/naha/shuri-castle/">Shuri Castle</a> and the <a href="/things-to-do/ryukyu-castles/">castles</a></li>
</ul>
<p>See also <a href="/plan/rainy-season/">the rainy season</a> and <a href="/plan/best-time-to-visit/">the best time to visit</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is spring a good time to visit Okinawa?", "Yes, especially April: warm, comfortable weather and beaches open, before Golden Week and the rainy season."),
    ("Can you swim in Okinawa in March?", "Some beaches open in March, but the sea is still about 22&deg;C, which many find cool."),
],
"sources": [
    ("Japan Meteorological Agency: Naha climate normals", "https://www.data.jma.go.jp/obd/stats/etrn/view/nml_sfc_ym.php?prec_no=91&block_no=47936"),
    ("tsunagu Japan: Okinawa weather by month", "https://tsunagujapan.com/a-year-s-guide-on-the-weather-in-okinawa-is-it-really-always-summer-in-okinawa"),
],
"related": ["/plan/best-time-to-visit/", "/plan/rainy-season/", "/plan/okinawa-weather-by-month/"],
},

# ------------------------------------------------------------ AUTUMN
{
"path": "/plan/okinawa-in-autumn/",
"title": "Okinawa in Autumn (October&ndash;November): Weather and Things to Do | Okinawa Island Guide",
"h1": "Okinawa in autumn",
"kicker": "Plan your trip",
"description": "Visiting Okinawa in October and November: warm seas, fewer crowds, falling typhoon risk, the Shuri Castle and Naha festivals, and what to pack.",
"lead": "Autumn is an underrated time for Okinawa. In October highs are still about 27&deg;C with a 27&deg;C sea, the summer crowds have gone, and typhoon risk falls through the month. November is cooler, at about 24&deg;C, and still good for snorkelling in a wetsuit, hiking and sightseeing. Big events include the Naha Great Tug-of-War in October and the Shuri Castle Festival.",
"checked": "2026-11-28",
"facts": [
    ("Highs", "27&deg;C (Oct), 24&deg;C (Nov)"),
    ("Sea", "About 25&ndash;27&deg;C"),
    ("Typhoons", "Falling risk in October"),
    ("Events", "Naha Tug-of-War, Shuri Castle Festival"),
],
"body": """
<h2 id="weather">Weather</h2>
<p>October is still beach weather, though the occasional late typhoon is possible early in the month. In November the north-east monsoon brings cooler, breezier days and rougher seas on the north coasts. See <a href="/plan/okinawa-weather-by-month/">weather by month</a>.</p>

<h2 id="do">What to do</h2>
<ul>
  <li>Beaches and <a href="/things-to-do/snorkelling-and-diving/">diving</a> with warm water and fewer people</li>
  <li><a href="/things-to-do/festivals-and-events/">Festivals</a>, including the Naha Great Tug-of-War</li>
  <li><a href="/things-to-do/golf/">Golf</a> and <a href="/things-to-do/hiking-and-waterfalls/">hiking</a> as the heat eases</li>
  <li><a href="/islands/island-hopping/">Island-hopping</a> at lower prices</li>
</ul>
<p>Most managed beaches stop lifeguard cover and remove nets at the end of October, so check before swimming. See <a href="/things-to-do/beaches/">beaches</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is October a good time to visit Okinawa?", "Yes: it's warm, the sea is still about 27&deg;C, and crowds and typhoon risk are lower than in summer."),
    ("Can you swim in Okinawa in November?", "Yes, the sea is about 25&deg;C, but many beaches have ended their swimming season, so pick spots carefully."),
],
"sources": [
    ("Japan Meteorological Agency: Naha climate normals", "https://www.data.jma.go.jp/obd/stats/etrn/view/nml_sfc_ym.php?prec_no=91&block_no=47936"),
    ("Okinawa MICE: Ginowan Tropical Beach (swim season to 30 Oct)", "https://mice.okinawastory.jp/en/en-contents/after-mice/c-279/?lang=cn"),
],
"related": ["/plan/best-time-to-visit/", "/plan/okinawa-in-winter/", "/things-to-do/festivals-and-events/"],
},

# ------------------------------------------------------------ WORTH IT
{
"path": "/plan/is-okinawa-worth-visiting/",
"title": "Is Okinawa Worth Visiting? Pros, Cons and Who It Suits | Okinawa Island Guide",
"h1": "Is Okinawa worth visiting?",
"kicker": "Plan your trip",
"description": "An honest look at whether Okinawa is worth it: what makes it special, the downsides (typhoons, needing a car, cost), who it suits, and how many days to spend.",
"lead": "Yes, if you want beaches, coral reefs and a different side of Japan. Okinawa has clear water, its own Ryukyu history and food, and a relaxed pace, all a short flight from Tokyo or Osaka. The downsides are that you'll want a car outside Naha, that summer brings typhoons, and that it isn't a budget destination at peak times. Plan at least four or five days, or a week to add an outer island.",
"checked": "2026-11-28",
"facts": [
    ("Best for", "Beaches, diving, culture, families"),
    ("Downsides", "Car needed, typhoons, peak prices"),
    ("Allow", "4&ndash;7 days"),
    ("From Tokyo", "About 2.5 h flight"),
],
"body": """
<h2 id="pros">Why go</h2>
<ul>
  <li><strong>The sea:</strong> coral reefs, clear water and some of Asia's best snorkelling and diving.</li>
  <li><strong>A different Japan:</strong> Ryukyu castles, Eisa, sanshin music and distinctive food.</li>
  <li><strong>Easy and safe:</strong> Japanese standards of service and safety, and English signs at main sights.</li>
  <li><strong>Variety:</strong> forests, islands, an aquarium, history and nightlife in a small area.</li>
</ul>

<h2 id="cons">The downsides</h2>
<ul>
  <li>Public transport is limited outside Naha; most visitors <a href="/plan/car-rental/">rent a car</a>.</li>
  <li><a href="/plan/typhoons/">Typhoons</a> can disrupt summer and early autumn trips.</li>
  <li>Peak-season hotels and flights are expensive; see <a href="/plan/okinawa-on-a-budget/">Okinawa on a budget</a>.</li>
  <li>Winter isn't beach weather, though it's mild.</li>
</ul>

<h2 id="who">Who it suits</h2>
<p>Beach lovers, divers, families, couples and anyone who's seen Tokyo and Kyoto and wants something different. If you only want temples and cities, the mainland may suit you better; see <a href="/plan/okinawa-vs-mainland-japan/">Okinawa vs mainland Japan</a>.</p>
<p>Next: <a href="/plan/best-time-to-visit/">when to go</a> and <a href="/plan/okinawa-itinerary-5-days/">a 5-day itinerary</a>.</p>
<p class="see-also">Compare: <a href="/plan/okinawa-vs-hawaii/">Okinawa vs Hawaii</a>, <a href="/plan/okinawa-vs-bali/">vs Bali</a>, <a href="/plan/okinawa-vs-mainland-japan/">vs mainland Japan</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa worth visiting?", "Yes, for beaches, diving and Ryukyu culture; plan for a car and avoid peak typhoon weeks if you can."),
    ("How many days do you need in Okinawa?", "Four or five days for the main island; a week to add Miyako or Ishigaki."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
    ("Kupi: flights to Okinawa (flight times)", "https://www.kupi.com/en/flights/from-okinawa"),
],
"related": ["/plan/best-time-to-visit/", "/plan/okinawa-itinerary-5-days/", "/islands/which-okinawa-island/"],
},

# ------------------------------------------------------------ VS HAWAII
{
"path": "/plan/okinawa-vs-hawaii/",
"title": "Okinawa vs Hawaii: Which Island Holiday Is Right for You? | Okinawa Island Guide",
"h1": "Okinawa vs Hawaii",
"kicker": "Plan your trip",
"description": "Okinawa or Hawaii? A side-by-side look at beaches, snorkelling, culture, food, weather, getting there from North America, and costs, to help you choose.",
"lead": "Okinawa and Hawaii are both subtropical islands with warm seas, but they feel very different. Hawaii offers bigger surf, volcanoes and dramatic mountain scenery, and is closer for most of North America. Okinawa has calmer, coral-fringed beaches, Japanese and Ryukyu culture, excellent food and a safe, easy feel, and pairs well with a Japan trip. Both have a hurricane or typhoon season in late summer.",
"checked": "2026-11-28",
"facts": [
    ("Beaches", "Okinawa calmer; Hawaii bigger surf"),
    ("Scenery", "Hawaii volcanoes; Okinawa reefs, islands"),
    ("Culture", "Ryukyu/Japanese vs Polynesian/American"),
    ("Storm season", "Both: late summer&ndash;autumn"),
],
"body": """
<h2 id="compare">Side by side</h2>
<div class="table-wrap"><table>
  <caption>Okinawa compared with Hawaii</caption>
  <thead><tr><th scope="col"></th><th scope="col">Okinawa</th><th scope="col">Hawaii</th></tr></thead>
  <tbody>
    <tr><th scope="row">Beaches</th><td>Calm, reef-protected, white sand</td><td>Wide variety, often big waves; surfing</td></tr>
    <tr><th scope="row">Snorkelling</th><td>Coral reefs, very clear water (Keramas, Miyako)</td><td>Good spots, turtles</td></tr>
    <tr><th scope="row">Scenery</th><td>Islands, cliffs, subtropical forest</td><td>Volcanoes, mountains, waterfalls</td></tr>
    <tr><th scope="row">Culture</th><td>Ryukyu castles, Japanese food and service</td><td>Polynesian heritage, American comforts</td></tr>
    <tr><th scope="row">Language</th><td>Japanese; English at main sights</td><td>English</td></tr>
    <tr><th scope="row">From North America</th><td>Connect via Tokyo, Osaka or Seoul</td><td>Direct flights from many cities</td></tr>
    <tr><th scope="row">Storm season</th><td>Typhoons, mainly Aug&ndash;Sep</td><td>Hurricanes, June&ndash;November (rarer)</td></tr>
  </tbody>
</table></div>

<h2 id="choose">Which to choose</h2>
<ul>
  <li><strong>Choose Okinawa</strong> if you want calm water and reefs, Japanese food and culture, or a beach finish to a Japan trip.</li>
  <li><strong>Choose Hawaii</strong> if you want surfing, volcanoes and hiking, or a short direct flight from the West Coast.</li>
</ul>
<p>See <a href="/plan/is-okinawa-worth-visiting/">is Okinawa worth visiting?</a> and <a href="/plan/getting-there/">getting to Okinawa</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa like Hawaii?", "Both are subtropical islands with warm seas, but Okinawa has calmer reef beaches and Japanese culture, while Hawaii has volcanoes and surf."),
    ("Is Okinawa cheaper than Hawaii?", "Often, especially for food and mid-range hotels, though flights from North America can cost more."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
],
"related": ["/plan/is-okinawa-worth-visiting/", "/plan/okinawa-vs-bali/", "/plan/getting-there/"],
},

# ------------------------------------------------------------ VS BALI
{
"path": "/plan/okinawa-vs-bali/",
"title": "Okinawa vs Bali: Beaches, Culture, Cost and Weather Compared | Okinawa Island Guide",
"h1": "Okinawa vs Bali",
"kicker": "Plan your trip",
"description": "Okinawa or Bali for your island trip? We compare beaches, diving, culture, food, cost, weather and seasons, and who each destination suits best.",
"lead": "Bali and Okinawa are two of Asia's favourite island escapes. Bali is cheaper day to day and famous for its temples, rice terraces, villas and surf, but traffic and crowds can be heavy. Okinawa is pricier, but has calmer reef beaches, very clear water, Japanese cleanliness and efficiency, and a quieter pace. Seasons differ too: Bali's dry season is roughly April to October, while Okinawa's best beach weeks are April to early May and late June to October.",
"checked": "2026-11-28",
"facts": [
    ("Cheaper", "Bali"),
    ("Clearer water", "Okinawa"),
    ("Best weather", "Bali Apr&ndash;Oct; Okinawa Apr&ndash;Oct, avoiding rains and typhoons"),
    ("Culture", "Balinese Hindu vs Ryukyu/Japanese"),
],
"body": """
<h2 id="compare">Side by side</h2>
<div class="table-wrap"><table>
  <caption>Okinawa compared with Bali</caption>
  <thead><tr><th scope="col"></th><th scope="col">Okinawa</th><th scope="col">Bali</th></tr></thead>
  <tbody>
    <tr><th scope="row">Beaches</th><td>Calm, white sand, reef-protected</td><td>Surf beaches, some dark sand; best beaches on the Bukit and nearby islands</td></tr>
    <tr><th scope="row">Diving</th><td>Coral, very clear water, mantas, caves</td><td>Wrecks, manta rays, mola mola</td></tr>
    <tr><th scope="row">Culture</th><td>Ryukyu castles, sacred sites, Eisa</td><td>Hindu temples, ceremonies, dance</td></tr>
    <tr><th scope="row">Cost</th><td>Japanese prices</td><td>Much cheaper food and villas</td></tr>
    <tr><th scope="row">Getting around</th><td>Easy self-drive; good roads</td><td>Drivers and scooters; heavy traffic</td></tr>
    <tr><th scope="row">Wet weather</th><td>Rainy season mid-May to June; typhoons Aug&ndash;Sep</td><td>Wet season about November to March</td></tr>
  </tbody>
</table></div>

<h2 id="choose">Which to choose</h2>
<ul>
  <li><strong>Choose Okinawa</strong> for clear water and calm beaches, safety and efficiency, or to pair with Tokyo and Kyoto.</li>
  <li><strong>Choose Bali</strong> for a longer, cheaper trip with villas, yoga, surf and temple culture.</li>
</ul>
<p>Thinking about Okinawa? Start with <a href="/plan/best-time-to-visit/">the best time to visit</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa better than Bali?", "It depends: Okinawa has clearer water and calmer beaches; Bali is cheaper with more nightlife, surf and temples."),
    ("Is Okinawa more expensive than Bali?", "Yes, day to day Okinawa costs considerably more."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
],
"related": ["/plan/okinawa-vs-hawaii/", "/plan/is-okinawa-worth-visiting/", "/plan/best-time-to-visit/"],
},

# ------------------------------------------------------------ VS MAINLAND
{
"path": "/plan/okinawa-vs-mainland-japan/",
"title": "Okinawa vs Mainland Japan: How Different Is It? | Okinawa Island Guide",
"h1": "Okinawa vs mainland Japan",
"kicker": "Plan your trip",
"description": "How Okinawa differs from Tokyo, Kyoto and the rest of mainland Japan: climate, history, food, transport, pace of life and whether to add it to your trip.",
"lead": "Okinawa is part of Japan, but it was the independent Ryukyu Kingdom until 1879 and still feels distinct. It's subtropical rather than temperate, its castles and food are Ryukyuan, and there's no railway beyond Naha's monorail, so most visitors drive. Life moves more slowly. If you've done Tokyo and Kyoto, Okinawa makes a relaxing contrast; on a first trip, it works best as a beach finale.",
"checked": "2026-11-28",
"facts": [
    ("History", "Ryukyu Kingdom until 1879"),
    ("Climate", "Subtropical"),
    ("Trains", "Monorail only; JR Pass not valid"),
    ("Pace", "Slower, beach-focused"),
],
"body": """
<h2 id="differences">Key differences</h2>
<div class="table-wrap"><table>
  <caption>Okinawa compared with mainland Japan</caption>
  <thead><tr><th scope="col"></th><th scope="col">Okinawa</th><th scope="col">Mainland (Tokyo, Kyoto, Osaka)</th></tr></thead>
  <tbody>
    <tr><th scope="row">Climate</th><td>Subtropical; mild winter, hot summer</td><td>Four distinct seasons; snow in places</td></tr>
    <tr><th scope="row">History</th><td>Ryukyu Kingdom, Chinese and Japanese influences</td><td>Samurai, shrines and temples</td></tr>
    <tr><th scope="row">Food</th><td>Okinawa soba, goya, pork dishes, awamori</td><td>Sushi, ramen, kaiseki</td></tr>
    <tr><th scope="row">Transport</th><td>Car or bus; Yui Rail in Naha</td><td>Excellent trains and shinkansen</td></tr>
    <tr><th scope="row">Highlights</th><td>Beaches, reefs, islands</td><td>Cities, temples, mountains</td></tr>
    <tr><th scope="row">Cherry blossoms</th><td>Late January&ndash;February</td><td>Late March&ndash;April</td></tr>
  </tbody>
</table></div>

<h2 id="add">Should you add Okinawa?</h2>
<p>Add it if you have 10 days or more in Japan and want beaches or diving. Fly from Tokyo (about 2.5 hours) or Osaka (about 2 hours). For the opposite climate, Hokkaido in the far north has deep snow in winter and cool summers: see <a href="https://hokkaidovisitorguide.com/" rel="noopener" target="_blank">Hokkaido Visitor Guide</a>. See <a href="/plan/japan-and-okinawa-itinerary/">adding Okinawa to a Japan trip</a> and <a href="/plan/okinawan-words/">Okinawan words</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa different from the rest of Japan?", "Yes: it has a subtropical climate, its own Ryukyu history and culture, distinctive food and few trains."),
    ("Does the Japan Rail Pass work in Okinawa?", "No. There are no JR lines in Okinawa."),
],
"sources": [
    ("Visit Okinawa Japan: Okinawa 101 (official)", "https://visitokinawajapan.com/?p=1859"),
    ("JRPass.com: JR Pass and Okinawa", "https://www.jrpass.com/forum/using-the-japan-rail-pass/posts/how-to-get-to-okinawa?l=en"),
],
"related": ["/plan/japan-and-okinawa-itinerary/", "/plan/is-okinawa-worth-visiting/", "/things-to-do/ryukyu-castles/"],
},


# ------------------------------------------------------------ KOKUSAI-DORI
{
"path": "/naha/kokusai-dori/",
"title": "Kokusai-dori, Naha: Shopping, Food and the Sunday Transit Mall | Okinawa Island Guide",
"h1": "Kokusai-dori (Kokusai Street)",
"kicker": "Main island",
"description": "A guide to Kokusai-dori, Naha's 1.6 km main street: shopping, food, the covered market arcades, the Sunday car-free Transit Mall, nightlife and nearest monorail stations.",
"lead": "Kokusai-dori is Naha's main street, about 1.6 km of souvenir shops, restaurants, bars and hotels. It's nicknamed the 'Miracle Mile' because it was one of the first parts of the city to recover after the war. Every Sunday from 12:00 to 18:00, about 1.3 km of it closes to traffic for the Transit Mall, with street performers and stalls (cancelled in rain). The nearest Yui Rail stations are Kencho-mae, Miebashi and Makishi.",
"checked": "2026-11-28",
"facts": [
    ("Length", "About 1.6 km"),
    ("Car-free", "Sundays 12:00&ndash;18:00"),
    ("Monorail", "Kencho-mae, Miebashi, Makishi"),
    ("Nearby", "Makishi Market, Tsuboya"),
],
"body": """
<h2 id="do">What to do</h2>
<ul>
  <li><strong>Shop for souvenirs:</strong> beni imo tarts, Ryukyu glass, shisa, T-shirts and awamori. See <a href="/things-to-do/shopping-and-souvenirs/">souvenirs</a>.</li>
  <li><strong>Explore the covered arcades</strong> off the main street, such as Ichiba Hondori, Heiwa-dori and Mutsumibashi, which lead to <a href="/naha/makishi-market/">Makishi Public Market</a>.</li>
  <li><strong>Eat:</strong> Okinawa soba, taco rice, Agu pork and steak, plus <a href="/naha/nightlife/">Yatai Mura's food stalls</a> in the evening.</li>
  <li><strong>Walk to <a href="/naha/#tsuboya">Tsuboya pottery street</a></strong>, about 10 minutes south-east.</li>
</ul>

<h2 id="transit-mall">The Sunday Transit Mall</h2>
<p>On Sundays from 12:00 to 18:00, around 1,300 m of Kokusai-dori becomes a pedestrian zone with performances and markets. It's cancelled in bad weather. Buses detour around the street during these hours.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Prices on the main street are higher than in the side arcades and supermarkets.</li>
  <li>Many shops offer tax-free shopping for visitors; carry your passport.</li>
  <li>Restaurants get busy around 12:00&ndash;13:00 and 18:00&ndash;20:00.</li>
</ul>
<p>See also our <a href="/naha/">Naha guide</a> and <a href="/where-to-stay/naha/">where to stay in Naha</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is Kokusai-dori?", "About 1.6 km."),
    ("When is Kokusai-dori closed to cars?", "Sundays from 12:00 to 18:00 for the Transit Mall, unless it rains."),
],
"sources": [
    ("Naha Kokusai-dori: Transit Mall (official)", "https://naha-kokusaidori.okinawa/en/eventinfo/transitmall.html"),
    ("Jeepe: Kokusai-dori guide", "https://www.jeepe.jp/en/articles/kokusai-dori-naha-guide-1900"),
    ("Bus Map Okinawa: Transit Mall bus detours", "https://kotsu-okinawa.org/en/transitmall.html"),
    ("Okinawa MICE: Kokusai Street", "https://mice.okinawastory.jp/en/en-contents/after-mice/c-226"),
],
"related": ["/naha/", "/naha/makishi-market/", "/naha/nightlife/"],
},

# ------------------------------------------------------------ MAKISHI
{
"path": "/naha/makishi-market/",
"title": "Makishi Public Market, Naha: How the Cook-It-Upstairs System Works | Okinawa Island Guide",
"h1": "Makishi Public Market",
"kicker": "Main island",
"description": "A guide to Naha's First Makishi Public Market, rebuilt in 2023: what to buy, how the mochiage system works (buy fish downstairs, have it cooked upstairs), costs and tips.",
"lead": "Naha City First Makishi Public Market, known as 'Okinawa's kitchen', is the island's largest market, just off Kokusai-dori. It began as a black market after the war, became a city market in 1950, and reopened in a new building in March 2023. Its best-known feature is mochiage: buy fish or meat at a stall on the ground floor, then take it to a restaurant upstairs to be cooked, for a fee of about &yen;500 per person for up to three items.",
"checked": "2026-11-28",
"facts": [
    ("Rebuilt", "Reopened March 2023"),
    ("Cooking fee", "About &yen;500 for up to 3 items"),
    ("Where", "Off Kokusai-dori, Matsuo"),
    ("Monorail", "Makishi or Miebashi"),
],
"body": """
<h2 id="mochiage">How mochiage works</h2>
<ol>
  <li>Choose seafood or meat at a ground-floor stall; staff will suggest how to cook it.</li>
  <li>Pay the stall for the ingredients.</li>
  <li>Take it upstairs to one of the restaurants and pay the cooking fee there (often about &yen;500 per person for up to three preparations, with rice or soup).</li>
</ol>
<p>Lobster, prawns and large fish can be expensive; ask the price by weight before you buy.</p>

<h2 id="buy">What you'll find</h2>
<ul>
  <li>Colourful reef fish, lobster, shellfish and sea grapes</li>
  <li>Pork in every cut, including <em>mimiga</em> (ear) and <em>tebichi</em> (trotters)</li>
  <li>Goya, island vegetables and tropical fruit</li>
  <li>Sata andagi doughnuts and snacks in the surrounding arcades</li>
</ul>
<p>Hours vary by shop, roughly 8:00 to 22:00, with last orders upstairs around 20:00.</p>
<p>See <a href="/naha/kokusai-dori/">Kokusai-dori</a> and our <a href="/things-to-do/okinawan-food/">Okinawan food guide</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How does Makishi Market's cook-it-upstairs service work?", "Buy ingredients downstairs, then pay a restaurant upstairs a cooking fee, typically about &yen;500 per person for up to three items."),
    ("When did the new Makishi Public Market open?", "March 2023."),
],
"sources": [
    ("Government of Japan: Highlighting Japan, Makishi Public Market", "https://www.gov-online.go.jp/hlj/en/november_2025/november_2025-07.html"),
    ("Enjoy Okinawa: Makishi Public Market (cooking fee)", "https://enjoyokinawa.cerulean-blue.co.jp/en/?p=81"),
    ("Ryukyu Shimpo: new market opens (Japanese)", "https://ryukyushimpo.jp/news/entry-1680098.html"),
],
"related": ["/naha/kokusai-dori/", "/things-to-do/okinawan-food/", "/naha/nightlife/"],
},

# ------------------------------------------------------------ BLUE CAVE
{
"path": "/central/blue-cave/",
"title": "Blue Cave Okinawa (Cape Maeda): Snorkelling, Diving and Tips | Okinawa Island Guide",
"h1": "The Blue Cave at Cape Maeda",
"kicker": "Main island",
"description": "How to visit the Blue Cave at Cape Maeda in Onna: boat vs beach entry, how often it's closed by waves, the best time of day, parking, and booking a snorkelling or diving tour.",
"lead": "The Blue Cave is a small sea cave at Cape Maeda in Onna, where sunlight turns the water a glowing blue. It's one of Okinawa's most popular snorkelling and diving trips. You reach it either from the shore, down steps from the Cape Maeda car park, or by boat. The cave closes when waves are high, which happens often, so boat tours, which can go out in a wider range of conditions, are more reliable. Mornings are clearest and least crowded.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Cape Maeda, Onna"),
    ("Access", "Beach entry or boat"),
    ("Best time", "Early morning"),
    ("Parking", "About &yen;100/hour at Cape Maeda"),
],
"body": """
<h2 id="boat-or-beach">Boat or beach entry?</h2>
<ul>
  <li><strong>Beach entry:</strong> walk down steps from Cape Maeda and swim out with a guide. Cheaper, but often cancelled when waves are high; one operator says shore trips run on less than 40% of days.</li>
  <li><strong>Boat entry:</strong> a short boat ride from a nearby port to the cave mouth. Better odds of getting in, and easier for weaker swimmers.</li>
</ul>
<p>The Cape Maeda site shows a flag each day: blue means open, yellow means guided groups only, and red or orange means closed.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Book an early slot; the first trips of the day have the best light and fewest people.</li>
  <li>Choose a licensed operator; at busy times some unlicensed groups meet at Cape Maeda.</li>
  <li>Cape Maeda has coin showers, toilets and lockers; its car park fills up in summer.</li>
  <li>Children from about 5 can usually join snorkelling tours.</li>
</ul>
<div class="book">
  <h3>Book a Blue Cave tour</h3>
  <p><a href="https://klook.tpx.lu/xg6zwA8D" {AFF}>Blue Cave tours on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Blue%20Cave%20Okinawa&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Blue%20Cave%20Okinawa&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p>More: <a href="/things-to-do/snorkelling-and-diving/">snorkelling and diving</a> and <a href="/central/onna/">Onna</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is the Blue Cave in Okinawa often closed?", "Yes, it closes when waves are high. Boat tours get in more often than beach-entry trips."),
    ("What's the best time to visit the Blue Cave?", "Early morning, for the clearest water and fewer crowds."),
],
"sources": [
    ("AAA TripCanvas: Okinawa Blue Cave (flag system)", "https://www.aaa.com/tripcanvas/attraction/okinawa-blue-cave-VA100299"),
    ("Klook: Blue Cave boat course (operating rate)", "https://www.klook.com/en-GB/activity/146721-okinawa-japan-blue-cave-diving-snorkeling-boat-course/"),
    ("Veltra: Blue Cave beach entry (parking, showers)", "https://www.veltra.com/en/a_8y6dsa65n9ww-blue-cave-snorkeling-adventure-from-cape-maeda-beach-entry"),
    ("Activity Japan: boat vs beach entry", "https://en.activityjapan.com/feature/okinawa-bluegrotto-disappoint"),
],
"related": ["/things-to-do/snorkelling-and-diving/", "/central/onna/", "/central/cape-manzamo/"],
},

# ------------------------------------------------------------ MANZAMO
{
"path": "/central/cape-manzamo/",
"title": "Cape Manzamo: Okinawa's Elephant-Trunk Cliff | Okinawa Island Guide",
"h1": "Cape Manzamo",
"kicker": "Main island",
"description": "Visiting Cape Manzamo in Onna: the elephant-trunk rock, the &yen;100 viewing fee, opening hours, sunset tips, the visitor facility and getting there from Naha.",
"lead": "Cape Manzamo is a 20 m Ryukyu limestone cliff in Onna whose rock is shaped like an elephant's trunk, with a lawn on top and views over clear blue water. It's one of Okinawa's most photographed spots and lovely at sunset. Buy a &yen;100 ticket in the visitor facility (free for preschool children), then follow the short loop path, about 20 minutes. Hours are 8:00 to 20:00 from March to October and 8:00 to 19:00 from November to February.",
"checked": "2026-11-28",
"facts": [
    ("Entry", "&yen;100 (preschoolers free)"),
    ("Hours", "8:00&ndash;20:00 Mar&ndash;Oct; to 19:00 Nov&ndash;Feb"),
    ("Walk", "About 20 min loop"),
    ("From Naha", "About 1 hour by car"),
],
"body": """
<h2 id="visit">Visiting</h2>
<p>The Manzamo visitor facility, opened in 2020, has the ticket machine, shops, restaurants with sea views, toilets and free parking. The viewing path loops along the clifftop; the classic view of the elephant's trunk is near the end. Credit cards aren't accepted for the ticket.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Come for sunset, but arrive early, as the car park fills.</li>
  <li>Combine with the <a href="/central/blue-cave/">Blue Cave</a>, Onna's beaches and <a href="/central/yomitan/">Yomitan</a>.</li>
  <li>By car, it's about 20 minutes from the Ishikawa interchange on the expressway.</li>
</ul>
<p>See also <a href="/central/onna/">Onna</a> and <a href="/things-to-do/sunset-and-photo-spots/">sunset spots</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is Cape Manzamo?", "&yen;100 per person; preschool children are free."),
    ("What time does Cape Manzamo close?", "20:00 from March to October and 19:00 from November to February; the path is for viewing until sunset."),
],
"sources": [
    ("GLT Japan: Manzamo hours and admission", "https://www.gltjp.com/en/article/item/20432/"),
    ("ANA: Cape Manzamo", "https://www.ana.co.jp/en/in/japan-travel-planner/okinawa/0000008.html"),
    ("Jeepe: Manzamo (20-min walkway, parking)", "https://www.jeepe.jp/en/articles/manzamo-okinawa-scenic-view-1062"),
    ("GLT Japan: Manzamo facility details", "https://www.gltjp.com/en/directory/item/15041/"),
],
"related": ["/central/onna/", "/central/blue-cave/", "/things-to-do/sunset-and-photo-spots/"],
},

# ------------------------------------------------------------ AMERICAN VILLAGE
{
"path": "/central/american-village/",
"title": "American Village, Chatan: Shops, Food, Sunset Beach and Tips | Okinawa Island Guide",
"h1": "Mihama American Village",
"kicker": "Main island",
"description": "A guide to Mihama American Village in Chatan: Depot Island shops, restaurants, Sunset Beach, the seaside boardwalk, parking and getting there from Naha.",
"lead": "Mihama American Village in Chatan is an Americana-themed area of shops, restaurants, cafés, hotels, a cinema and a hot spring, about 30 minutes north of Naha. Its heart is Depot Island, a maze of colourful buildings. Sunset Beach is right next door, and the seaside boardwalk is the place to be at sunset. The big Ferris wheel that used to be its landmark has been taken down; the Depot Island clock tower is now the meeting point.",
"checked": "2026-11-28",
"facts": [
    ("Where", "Mihama, Chatan"),
    ("From Naha", "About 30 min by car"),
    ("Beaches", "Sunset Beach, Araha Beach"),
    ("Parking", "Large free car parks"),
],
"body": """
<h2 id="do">What to do</h2>
<ul>
  <li><strong>Depot Island:</strong> clothing, island-style fashion, cafés and photo spots, with an information centre in the Seaside building.</li>
  <li><strong>Sunset Beach:</strong> a man-made beach next to the village, with swimming in season and sunsets over the sea.</li>
  <li><strong>Chatan Fisharena:</strong> a boardwalk with seafood restaurants and bars, and sunset boat trips.</li>
  <li><strong>Araha Beach:</strong> a short drive south, with a palm-lined park and barbecues.</li>
  <li><strong>Food:</strong> burgers, steak and taco rice, as well as Okinawan, Thai and Indian restaurants.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
  <li>Come in the late afternoon and stay for sunset and dinner.</li>
  <li>There's plenty of free parking, but it gets busy on weekend evenings.</li>
  <li>By bus, Route 20 or 120 from Naha stops nearby.</li>
</ul>
<p>See <a href="/central/chatan/">Chatan</a> and <a href="/central/ginowan/">Ginowan</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is the American Village Ferris wheel still there?", "No. It closed and has been taken down; the Depot Island clock tower is now the landmark."),
    ("How far is American Village from Naha?", "About 30 minutes by car."),
],
"sources": [
    ("ANA: Mihama American Village", "https://www.ana.co.jp/en/ca/japan-travel-planner/okinawa/0000010.html"),
    ("Stars and Stripes Okinawa: Ferris wheel to be taken down", "https://okinawa.stripes.com/travel/ferris-wheel-at-okinawa's-mihama-american-village-to-be-taken-down.html"),
    ("Japan Uncharted: American Village (Ferris wheel closed 2022)", "https://japanuncharted.com/okinawa/theme-park/mihama-american-village-guide"),
    ("JapanTravel: Depot Island", "https://jal.japantravel.com/okinawa/mihama-american-village/5724"),
],
"related": ["/central/chatan/", "/things-to-do/sunset-and-photo-spots/", "/central/ginowan/"],
},

# ------------------------------------------------------------ ZAMAMI
{
"path": "/islands/zamami/",
"title": "Zamami Island: Ferries, Furuzamami Beach and Snorkelling | Okinawa Island Guide",
"h1": "Zamami Island",
"kicker": "Islands",
"description": "How to visit Zamami in the Kerama Islands: Queen Zamami and Ferry Zamami from Tomari Port, Furuzamami Beach, sea turtles at Ama Beach, viewpoints and whale watching.",
"lead": "Zamami is one of the Kerama Islands, part of a national park famous for some of Japan's clearest water. The express Queen Zamami takes about 50 to 70 minutes from Tomari Port in Naha, and the slower Ferry Zamami about 90 to 120 minutes. Highlights are Furuzamami Beach for snorkelling, sea turtles at Ama Beach, hilltop viewpoints and, from January to March, whale watching. Book the Queen early in summer.",
"checked": "2026-11-28",
"facts": [
    ("Express boat", "Queen Zamami, 50&ndash;70 min"),
    ("Ferry", "Ferry Zamami, 90&ndash;120 min"),
    ("Departs", "Tomari Port, Naha"),
    ("Best beach", "Furuzamami"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>The Queen Zamami leaves from Tomari Port's north pier and the Ferry Zamami from in front of the Tomarin terminal. Both usually stop at Aka Island on the way. There are typically two express and one ferry return trips a day, more in peak season. Reservations are recommended for the Queen, which sells out on summer weekends.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong>Furuzamami Beach:</strong> white sand and coral close to shore, with showers and rentals; about 20 minutes' walk or a short bus ride from the port.</li>
  <li><strong>Ama Beach:</strong> a calm bay where green turtles often feed.</li>
  <li><strong>Viewpoints:</strong> Takatsuki-yama and Kaminohama for island views and sunsets.</li>
  <li><strong>Whale watching</strong> from January to March. See <a href="/things-to-do/whale-watching/">whale watching</a>.</li>
</ul>
<p>Day trips work, but staying a night lets you enjoy the island after the day visitors leave. See <a href="/islands/kerama/">the Kerama Islands</a>.</p>
<div class="book">
  <h3>Zamami tours</h3>
  <p><a href="https://klook.tpx.lu/c9LDwmhA" {AFF}>Zamami trips on Klook</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama snorkelling on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Zamami&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p class="book">Staying over? Compare places to stay on Zamami on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Zamami, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How long is the ferry to Zamami?", "About 50 to 70 minutes on the Queen Zamami, or 90 to 120 minutes on the Ferry Zamami."),
    ("Can you see turtles on Zamami?", "Often, at Ama Beach, though sightings aren't guaranteed."),
],
"sources": [
    ("Activity Japan: Kerama ferry guide", "https://en.activityjapan.com/feature/kerama-ferry"),
    ("Okinawa Island Guide (oki-islandguide.com): Tomari to Zamami", "https://www.oki-islandguide.com/getting-here-and-around/from-tomari-port-naha-city-to-zamami-aka-port"),
    ("Bus Map Okinawa: island ferries", "https://kotsu-okinawa.org/en/index_ferry.html"),
    ("Zamami English Guide: ferries", "https://zamamienglishguide.com/ferries"),
],
"related": ["/islands/kerama/", "/islands/tokashiki/", "/things-to-do/snorkelling-and-diving/"],
},

# ------------------------------------------------------------ TOKASHIKI
{
"path": "/islands/tokashiki/",
"title": "Tokashiki Island: Aharen Beach and the Quickest Kerama Day Trip | Okinawa Island Guide",
"h1": "Tokashiki Island",
"kicker": "Islands",
"description": "How to visit Tokashiki, the closest Kerama island to Naha: the 35-minute Marine Liner from Tomari Port, Aharen and Tokashiku beaches, snorkelling, and day-trip tips.",
"lead": "Tokashiki is the largest of the Kerama Islands and the quickest to reach from Naha: the Marine Liner Tokashiki express takes about 35 minutes from Tomari Port's north pier, and the Ferry Tokashiki about 70 minutes. That makes it the easiest Kerama day trip. Its best-known beach, Aharen, has a long stretch of white sand and good snorkelling. A small environmental tax is added to the fare.",
"checked": "2026-11-28",
"facts": [
    ("Express boat", "Marine Liner, about 35 min"),
    ("Ferry", "Ferry Tokashiki, about 70 min"),
    ("Departs", "Tomari Port (north pier)"),
    ("Best beach", "Aharen"),
],
"body": """
<h2 id="getting-there">Getting there</h2>
<p>The Marine Liner Tokashiki usually runs twice a day each way, and the Ferry Tokashiki once, with extra sailings at Golden Week and in summer. Both leave from the north pier (Hokugan) of Tomari Port. From Tokashiki Port, local buses and taxis run to Aharen and Tokashiku beaches.</p>

<h2 id="do">What to do</h2>
<ul>
  <li><strong>Aharen Beach:</strong> long, white and shallow, with rentals, glass-bottom boats and snorkelling.</li>
  <li><strong>Tokashiku Beach:</strong> quieter, with turtles sometimes seen offshore.</li>
  <li><strong>Viewpoints:</strong> drive or cycle to hilltop lookouts over the islands.</li>
</ul>
<p>Choose Tokashiki for an easy day trip and a classic beach; choose <a href="/islands/zamami/">Zamami</a> for more dramatic snorkelling and an overnight stay. See <a href="/islands/kerama/">the Kerama Islands</a>.</p>
<div class="book">
  <h3>Tokashiki trips</h3>
  <p><a href="https://klook.tpx.lu/Z4TcHJKc" {AFF}>Tokashiki trips on Klook</a> &middot; <a href="https://klook.tpx.lu/7laDG8K6" {AFF}>Kerama snorkelling on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Tokashiki&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a></p>
</div>
<p class="book">Staying over? Compare places to stay on Tokashiki on <a href="{BK}" {AFF}>Booking.com</a>, with recent guest reviews and the cancellation terms shown before you book.</p>
""".replace("{BK}", booking_url("Tokashiki, Okinawa")).replace("{AFF}", AFF),
"faq": [
    ("How long is the boat to Tokashiki?", "About 35 minutes on the Marine Liner or 70 minutes on the ferry from Tomari Port."),
    ("Is Tokashiki good for a day trip?", "Yes, it's the quickest Kerama island to reach from Naha."),
],
"sources": [
    ("Okinawa Island Guide (oki-islandguide.com): Tomari to Tokashiki", "https://oki-islandguide.com/getting-here-and-around/from-tomari-port-naha-city-to-tokashiki-port"),
    ("Activity Japan: Tokashiki access", "https://en.activityjapan.com/feature/tokashikijima_access"),
    ("Bus Map Okinawa: island ferries", "https://kotsu-okinawa.org/en/index_ferry.html"),
    ("JapanTravel: Tokashiki Island ferry", "https://en.japantravel.com/article/tokashiki-island-ferry/3015"),
],
"related": ["/islands/kerama/", "/islands/zamami/", "/things-to-do/beaches/"],
},

# ------------------------------------------------------------ KABIRA
{
"path": "/islands/kabira-bay/",
"title": "Kabira Bay, Ishigaki: Glass-Bottom Boats and Viewpoints | Okinawa Island Guide",
"h1": "Kabira Bay, Ishigaki",
"kicker": "Islands",
"description": "Visiting Kabira Bay on Ishigaki: why you can't swim there, glass-bottom boat trips, the Kabira Park lookout, black pearls, and nearby beaches for swimming.",
"lead": "Kabira Bay, on Ishigaki's north-west coast, is famous for its layered turquoise water, white sand and small green islands. It's for looking rather than swimming: swimming isn't allowed because of strong currents and boat traffic, and the bay is used for black pearl farming. Instead, take a glass-bottom boat over the coral, and see the classic view from the Kabira Park lookout. It's about 30 minutes by car from Ishigaki town.",
"checked": "2026-11-28",
"facts": [
    ("Swimming", "Not allowed"),
    ("Do", "Glass-bottom boat, lookout"),
    ("From Ishigaki town", "About 30 min by car"),
    ("Swim nearby", "Sukuji Beach"),
],
"body": """
<h2 id="do">What to do</h2>
<ul>
  <li><strong>Glass-bottom boats:</strong> about 30-minute trips over coral and fish, leaving from the beach.</li>
  <li><strong>Kabira Park lookout:</strong> the postcard view over the bay.</li>
  <li><strong>Black pearls:</strong> shops near the bay sell Ishigaki's farmed pearls.</li>
  <li><strong>Swim nearby</strong> at Sukuji Beach, a few minutes away, which is shallow and calm.</li>
</ul>
<p>Combine Kabira Bay with the north of the island on day 1 of our <a href="/islands/ishigaki-itinerary-3-days/">3-day Ishigaki itinerary</a>.</p>
<div class="book">
  <h3>Kabira Bay tours</h3>
  <p><a href="https://klook.tpx.lu/mDKCxrTs" {AFF}>Kabira Bay on Klook</a> &middot; <a href="https://klook.tpx.lu/ijGYzNZm" {AFF}>Ishigaki tours on Klook</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you swim at Kabira Bay?", "No. Swimming isn't allowed; take a glass-bottom boat instead, and swim at nearby Sukuji Beach."),
    ("How far is Kabira Bay from Ishigaki town?", "About 30 minutes by car."),
],
"sources": [
    ("CNN via KTVZ: Kabira Bay, Ishigaki", "https://ktvz.com/?p=1631872"),
    ("japan-guide.com: getting to the Yaeyama Islands", "https://www.japan-guide.com/e/e7202.html"),
],
"related": ["/islands/ishigaki/", "/islands/ishigaki-itinerary-3-days/", "/islands/taketomi/"],
},

# ------------------------------------------------------------ YONAHA MAEHAMA
{
"path": "/islands/yonaha-maehama/",
"title": "Yonaha Maehama Beach, Miyako: Guide and Tips | Okinawa Island Guide",
"h1": "Yonaha Maehama Beach",
"kicker": "Islands",
"description": "Visiting Yonaha Maehama Beach on Miyako, often ranked Japan's best: the 7 km white sand, swimming area and facilities, sunset, and the view from Kurima Island.",
"lead": "Yonaha Maehama, on Miyako's south-west coast, is often ranked among Japan's best beaches: around 6 to 7 km of fine white sand and shallow, emerald water facing Kurima Island. It has a designated swimming area in season, rentals and showers (bring &yen;100 coins), and faces west for the sunset. For the best view of the whole beach, cross the 1,690 m Kurima Bridge to the observation deck on Kurima Island.",
"checked": "2026-11-28",
"facts": [
    ("Length", "About 6&ndash;7 km"),
    ("Facilities", "Swimming area, rentals, showers"),
    ("Faces", "West, for sunsets"),
    ("Best view", "From Kurima Island"),
],
"body": """
<h2 id="visit">Visiting</h2>
<p>Swim inside the marked area in season, and follow the flags. The beach is shallow and gentle, good for families. It can be busy in summer, with jet skis offshore; for somewhere quieter, try Nagamahama on Kurima Island.</p>

<h2 id="nearby">Nearby</h2>
<ul>
  <li><a href="/islands/kurima-and-ikema/">Kurima Island</a>, across the bridge, with viewpoints and cafés</li>
  <li><a href="/islands/irabu-and-shimoji/">Irabu and Shimoji</a>, about 20 minutes' drive</li>
</ul>
<p>See our <a href="/islands/miyako-itinerary-3-days/">3-day Miyako itinerary</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is Yonaha Maehama Beach?", "About 6 to 7 km."),
    ("Can you swim at Yonaha Maehama?", "Yes, in a designated swimming area during the season."),
],
"sources": [
    ("ANA: Yonaha Maehama Beach", "https://www.ana.co.jp/en/hk/japan-travel-planner/okinawa/0000006.html"),
    ("Lonely Planet: Yonaha-Maehama", "https://www.lonelyplanet.com/pois/1234012"),
    ("Lonely Planet: Nagamahama", "https://www.lonelyplanet.com/points-of-interest/nagamahama/1234014"),
    ("GLT Japan: Kurima Bridge", "https://www.gltjp.com/en/directory/item/17462/"),
],
"related": ["/islands/miyako/", "/islands/kurima-and-ikema/", "/islands/miyako-itinerary-3-days/"],
},

# ------------------------------------------------------------ KURIMA & IKEMA
{
"path": "/islands/kurima-and-ikema/",
"title": "Kurima and Ikema Islands, Miyako: Bridges, Beaches and Views | Okinawa Island Guide",
"h1": "Kurima and Ikema islands",
"kicker": "Islands",
"description": "A guide to Kurima and Ikema, the bridge-linked islands of Miyako: the Kurima Bridge (1,690 m, 1995) and Ikema Bridge (1992), viewpoints, quiet beaches and cafés.",
"lead": "Kurima and Ikema are two small islands joined to Miyako by bridges. Kurima, in the south, is reached by the 1,690 m Kurima Bridge, opened in 1995, and faces Yonaha Maehama Beach. Ikema, in the north, is reached by the Ikema Bridge, about 1.4 km long and opened in 1992, over shallow aquamarine water. Both are quick, scenic drives with quiet beaches and cafés.",
"checked": "2026-11-28",
"facts": [
    ("Kurima Bridge", "1,690 m (1995)"),
    ("Ikema Bridge", "About 1.4 km (1992)"),
    ("Kurima beach", "Nagamahama"),
    ("Ikema beaches", "Ikizu, Funakuzu"),
],
"body": """
<h2 id="kurima">Kurima Island</h2>
<p>Kurima's viewpoints, including the Ryugujo observation deck, look back over Yonaha Maehama and the bridge. Nagamahama on the north-west coast is usually much quieter than Maehama. Look for sea turtles from the bridge's low section on the Miyako side.</p>

<h2 id="ikema">Ikema Island</h2>
<p>The drive over the Ikema Bridge is one of Miyako's most beautiful. On the island, small beaches such as Ikizu and Funakuzu are good for a swim or snorkel, and the Yabiji reefs lie offshore.</p>
<p>With Irabu (Japan's longest toll-free bridge, 3,540 m), these make Miyako's three big bridges. See <a href="/islands/irabu-and-shimoji/">Irabu and Shimoji</a> and our <a href="/islands/miyako-itinerary-3-days/">Miyako itinerary</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("How long is Kurima Bridge?", "1,690 m; it opened in 1995."),
    ("When did the Ikema Bridge open?", "In 1992."),
],
"sources": [
    ("Tourist in Japan: bridges of Miyakojima", "https://www.touristinjapan.com/bridges-of-miyakojima/"),
    ("GLT Japan: Kurima Bridge", "https://www.gltjp.com/en/directory/item/17462/"),
    ("NAVITIME: scenic drives (Ikema Bridge 1992)", "https://japantravel.navitime.com/en/area/jp/guide/NTJtrv0259-th/"),
    ("Lonely Planet: Ikema-Ohashi", "https://www.lonelyplanet.com/japan/miyako-jima/attractions/yonaha-maehama/a/poi-sig/1234012/356789"),
    ("Miyako Tour: Irabu Bridge 3,540 m", "https://miyako-tour.com/en/column/bridge_20200619"),
],
"related": ["/islands/miyako/", "/islands/yonaha-maehama/", "/islands/irabu-and-shimoji/"],
},

# ------------------------------------------------------------ KARATE
{
"path": "/things-to-do/karate/",
"title": "Karate in Okinawa: The Karate Kaikan, Dojo Training and Tours | Okinawa Island Guide",
"h1": "Karate in Okinawa",
"kicker": "Things to do",
"description": "Okinawa is the birthplace of karate. How to visit the Okinawa Karate Kaikan museum, train at a dojo as a visitor, watch a class, and book karate experiences.",
"lead": "Okinawa is the birthplace of karate, which grew from local fighting arts and Chinese influences and has since spread to more than 180 countries and regions. The best place to start is the Okinawa Karate Kaikan in Tomigusuku, about 14 minutes by car from Naha Airport. Opened in 2017, it has a museum with good English explanations and interactive training exhibits, open 9:00 to 18:00 and closed on Wednesdays. Visitors can also book trial lessons at dojos across the island.",
"checked": "2026-11-28",
"facts": [
    ("Karate Kaikan", "Tomigusuku, opened 2017"),
    ("Museum hours", "9:00&ndash;18:00 (last entry 17:30)"),
    ("Closed", "Wednesdays, 30 Dec&ndash;3 Jan"),
    ("From Naha Airport", "About 14 min by car"),
],
"body": """
<h2 id="kaikan">Okinawa Karate Kaikan</h2>
<p>The Karate Kaikan was built to preserve and promote Okinawan karate. Its exhibition room covers karate's history with documents, uniforms and weapons, and an interactive area lets you try traditional training methods. The main dojo, with its natural wood floors, can be watched from the stands, and practitioners can book it for training (reservations and fees required). There's a soba restaurant, Karate Cafe Agari, open 11:00 to 15:00.</p>

<h2 id="train">Training as a visitor</h2>
<ul>
  <li><strong>Trial lessons:</strong> short introductory sessions for beginners, often with an English-speaking instructor, bookable online.</li>
  <li><strong>Training for practitioners:</strong> many traditional dojos welcome visiting karateka; arrange in advance through your own style's organisation or the Karate Kaikan.</li>
  <li><strong>Etiquette:</strong> bow when entering and leaving the dojo, follow the instructor, and take off shoes and jewellery.</li>
</ul>
<div class="book">
  <h3>Book a karate experience</h3>
  <p><!-- TP oig-karate-klook --><a href="https://klook.tpx.lu/uxfylUtU" {AFF}>Karate experiences on Klook</a> &middot; <a href="https://www.getyourguide.com/s/?q=Okinawa%20karate&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=Okinawa%20karate&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p>See also <a href="/things-to-do/ryukyu-culture-experiences/">Ryukyu culture experiences</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("Is Okinawa the birthplace of karate?", "Yes. Karate developed in Okinawa and spread around the world from there."),
    ("Can tourists train in karate in Okinawa?", "Yes, through bookable trial lessons, or by arranging dojo training in advance if you already practise."),
],
"sources": [
    ("Okinawa Karate Kaikan: about (official)", "https://www.karatekaikan.jp/en/pages/about"),
    ("japan-guide.com: Okinawa Karate Kaikan", "https://www.japan-guide.com/e/e7130.html"),
    ("NAVITIME: Karate Kaikan hours and closing days", "https://japantravel.navitime.com/en/area/jp/spot/02301-pn0002886/"),
    ("ANA: Okinawa Karate Kaikan", "https://www.ana.co.jp/en/de/japan-travel-planner/okinawa/0000003.html"),
],
"related": ["/things-to-do/ryukyu-culture-experiences/", "/south/senagajima/", "/naha/"],
},

# ------------------------------------------------------------ AWAMORI
{
"path": "/things-to-do/awamori/",
"title": "Awamori: Okinawa's Spirit, and Distilleries You Can Visit | Okinawa Island Guide",
"h1": "Awamori and distillery visits",
"kicker": "Things to do",
"description": "What awamori is, how to drink it, aged kusu, and Okinawa distilleries open to visitors, including Zuisen in Shuri (free tour and tasting) and others reachable by car.",
"lead": "Awamori is Okinawa's own distilled spirit, made from rice with black koji mould and usually 25&ndash;43% alcohol. Aged awamori is called kusu. Okinawa has dozens of distilleries, many offering free tours. The easiest to reach is Zuisen Distillery in Shuri, founded in 1887 and one of the three historic Shuri distilleries, a 10 to 15-minute walk from Shuri Station, with a free self-guided tour and tasting.",
"checked": "2026-11-28",
"facts": [
    ("Made from", "Rice and black koji"),
    ("Aged", "Kusu (3+ years)"),
    ("Easiest visit", "Zuisen, Shuri (free)"),
    ("Drink with", "Water or ice"),
],
"body": """
<h2 id="drink">How to drink it</h2>
<ul>
  <li><strong>Mizuwari:</strong> with water, the local way at dinner.</li>
  <li><strong>On the rocks</strong> for aged kusu.</li>
  <li><strong>In cocktails</strong> with shikuwasa or other local citrus.</li>
</ul>

<h2 id="distilleries">Distilleries to visit</h2>
<ul>
  <li><strong>Zuisen (Shuri, Naha):</strong> founded 1887; video, displays and free tastings; closed Sundays, holidays and some Saturdays. Combine with <a href="/naha/shuri-castle/">Shuri Castle</a>.</li>
  <li><strong>Chuko (Tomigusuku):</strong> free tours of a hand-operated distillery and a large wooden storehouse; reserve in advance.</li>
  <li><strong>Helios (Nago):</strong> tours several times a day; handy on the way north.</li>
</ul>
<p>Most distilleries outside Naha need a car; if you'll be tasting, go with a <a href="/things-to-do/private-tours/">driver or tour</a>.</p>
<div class="book">
  <h3>Awamori tours</h3>
  <p><a href="https://www.getyourguide.com/s/?q=awamori&partner_id=FSCTQJQ&utm_medium=online_publisher&cmp=okinawaislandguide" {AFF}>Awamori tastings on GetYourGuide</a> &middot; <a href="https://www.viator.com/searchResults/all?text=awamori%20Okinawa&pid=P00334768&mcid=42383&medium=link&campaign=okinawaislandguide" {AFF}>on Viator</a></p>
</div>
<p>Buying bottles to take home? See <a href="/things-to-do/shopping-and-souvenirs/">souvenirs</a> and check your home customs allowance.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What is awamori?", "Okinawa's distilled rice spirit, made with black koji mould."),
    ("Can you visit an awamori distillery in Naha?", "Yes. Zuisen Distillery near Shuri Castle offers a free self-guided tour and tasting."),
],
"sources": [
    ("Michelin Guide: awamori tours in Okinawa", "https://guide.michelin.com/hk/en/article/travel/awamori-tour-in-okinawa"),
    ("GLT Japan: Zuisen Distillery (founded 1887)", "https://www.gltjp.com/en/directory/item/13418/"),
    ("Okinawa MICE: Zuisen visit details", "https://mice.okinawastory.jp/en/en-contents/contents-all/c-131/?lang=cn"),
    ("Chuko Awamori: distillery tour (official)", "https://chuko-awamori.com/lang/en/tour"),
],
"related": ["/naha/nightlife/", "/things-to-do/okinawan-food/", "/naha/shuri-castle/"],
},

# ------------------------------------------------------------ GLASS
{
"path": "/south/ryukyu-glass-village/",
"title": "Ryukyu Glass Village, Itoman: Glass-Blowing Experience | Okinawa Island Guide",
"h1": "Ryukyu Glass Village",
"kicker": "Main island",
"description": "Visiting Ryukyu Glass Village in Itoman, Okinawa's largest handmade glass workshop: free entry, watching artisans, the glass-blowing experience, shops, and getting there.",
"lead": "Ryukyu Glass Village in Itoman is the largest handmade glass workshop on Okinawa. Entry is free: you can watch artisans working at a kiln of about 1,300&deg;C, browse the shops and museum, and try making your own piece. A guided glass-blowing session costs about &yen;4,400, and your glass is ready to collect or post a few days later. It's about 25 minutes by car from Naha Airport and 3 minutes from the Himeyuri memorial.",
"checked": "2026-11-28",
"facts": [
    ("Entry", "Free"),
    ("Glass blowing", "About &yen;4,400"),
    ("Hours", "About 9:00&ndash;18:00"),
    ("From Naha Airport", "About 25 min by car"),
],
"body": """
<h2 id="glass">About Ryukyu glass</h2>
<p>Ryukyu glass is a post-war craft that began with recycled bottles, giving it its bubbles and bold colours. Today it's one of Okinawa's most popular souvenirs.</p>

<h2 id="experience">Making your own</h2>
<p>Staff guide you through gathering molten glass, shaping and blowing it, and choosing colours and patterns. Book ahead at busy times. Simpler activities, such as painting glass or making photo frames, suit younger children.</p>

<h2 id="getting-there">Getting there</h2>
<p>Drive about 25 minutes from Naha Airport. By bus, change at Itoman Bus Terminal for the Ryukyu Glass Village stop. Combine it with <a href="/south/itoman/">Itoman</a>, the <a href="/south/battle-of-okinawa-peace-memorials/">peace memorials</a> or <a href="/south/okinawa-world/">Okinawa World</a>. There are other glass studios in Onna and Uruma if you're staying further north.</p>
<div class="book">
  <h3>Book a glass-blowing session</h3>
  <p><!-- TP oig-glass-klook --><a href="https://klook.tpx.lu/NYf6lBpq" {AFF}>Glass blowing on Klook</a> &middot; <a href="https://klook.tpx.lu/44J7QPFl" {AFF}>Culture experiences on Klook</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("How much is glass blowing at Ryukyu Glass Village?", "About &yen;4,400 per person; prices vary by item."),
    ("Is Ryukyu Glass Village free?", "Yes, entry is free."),
],
"sources": [
    ("Stars and Stripes Okinawa: Ryukyu Glass Village (&yen;4,400 experience)", "https://okinawa.stripes.com/travel/ryukyu-glass-village.html"),
    ("Jeepe: Ryukyu Glass Village (free entry, access)", "https://www.jeepe.jp/en/articles/ryukyu-glass-village-1911"),
    ("Stars and Stripes: largest handmade glass workshop", "https://www.stripes.com/living/pacific_travel/2025-09-11/ryukyu-glass-village-okinawa-19015697.html"),
    ("Okinawa Island Guide (oki-islandguide.com): hours", "https://oki-islandguide.com/attractions/ryukyu-glass-village"),
],
"related": ["/south/itoman/", "/things-to-do/ryukyu-culture-experiences/", "/things-to-do/shopping-and-souvenirs/"],
},

# ------------------------------------------------------------ WITHOUT A CAR
{
"path": "/plan/okinawa-without-a-car/",
"title": "Okinawa Without a Car: A Car-Free Itinerary | Okinawa Island Guide",
"h1": "Okinawa without a car",
"kicker": "Plan your trip",
"description": "How to see Okinawa without driving: a car-free plan using the Yui Rail, express buses, day tours and ferries, where to stay, and which places are hard to reach.",
"lead": "You can have a great trip to Okinawa without a car if you base yourself in Naha. The Yui Rail monorail covers the airport, Kokusai-dori and Shuri; ferries from Tomari Port reach the Kerama Islands; express buses run to Nago and Churaumi; and day tours cover the north and south. What's hard without a car is the far north (Yanbaru), the east coast islands and lesser-known beaches.",
"checked": "2026-11-28",
"facts": [
    ("Base", "Naha"),
    ("Monorail", "Airport, Kokusai-dori, Shuri"),
    ("North", "Express bus or day tour"),
    ("Hard car-free", "Yanbaru, east coast"),
],
"body": """
<h2 id="plan">A 5-day car-free plan</h2>
<ol>
  <li><strong>Day 1:</strong> monorail from the airport; <a href="/naha/kokusai-dori/">Kokusai-dori</a> and <a href="/naha/makishi-market/">Makishi Market</a>.</li>
  <li><strong>Day 2:</strong> monorail to <a href="/naha/shuri-castle/">Shuri Castle</a>; walk to Zuisen <a href="/things-to-do/awamori/">awamori distillery</a>.</li>
  <li><strong>Day 3:</strong> northern day tour: Churaumi, Kouri Island and Cape Manzamo.</li>
  <li><strong>Day 4:</strong> ferry to <a href="/islands/tokashiki/">Tokashiki</a> or <a href="/islands/zamami/">Zamami</a>.</li>
  <li><strong>Day 5:</strong> southern half-day tour, or bus to <a href="/central/american-village/">American Village</a>.</li>
</ol>

<h2 id="how">How to get around</h2>
<ul>
  <li><strong>Yui Rail:</strong> 1- and 2-day passes; Suica works at the gates.</li>
  <li><strong><a href="/plan/buses/">Buses</a>:</strong> cash or OKICA; express routes to Nago and Motobu.</li>
  <li><strong>Day tours:</strong> the simplest way to see the north. See <a href="/plan/day-trips-from-naha/">day trips from Naha</a>.</li>
  <li><strong>Taxis:</strong> affordable for short hops in Naha.</li>
</ul>
<p>Outer islands such as <a href="/islands/ishigaki/">Ishigaki</a> also work car-free with ferries and tours.</p>
<div class="book">
  <h3>Book tours</h3>
  <p><a href="https://klook.tpx.lu/F8BKF7M2" {AFF}>Day tours on Klook</a> &middot; <a href="https://kkday.tpx.lu/wySVf3US" {AFF}>Northern tours on KKday</a> &middot; <a href="https://klook.tpx.lu/Hzo5D61V" {AFF}>Okinawa bus passes on Klook</a> &middot; <a href="https://klook.tpx.lu/1YO7Vgyp" {AFF}>Yui Rail passes</a></p>
</div>
""".replace("{AFF}", AFF),
"faq": [
    ("Can you visit Okinawa without a car?", "Yes, if you base yourself in Naha and use the monorail, buses, ferries and day tours."),
    ("Where should I stay in Okinawa without a car?", "Naha, near a Yui Rail station."),
],
"sources": [
    ("Visit Okinawa Japan: local buses (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/okinawa-by-bus/local-buses/"),
    ("Hoshino Resorts: Okinawa by local bus", "https://hoshinoresorts.com/en/guide/area/okinawa-area/okinawa/okinawa-island/howtoride_bus/"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/plan/buses/", "/plan/day-trips-from-naha/", "/where-to-stay/naha/"],
},

# ------------------------------------------------------------ FROM ASIA
{
"path": "/plan/okinawa-from-taiwan-korea-hong-kong/",
"title": "Getting to Okinawa from Taiwan, Korea and Hong Kong | Okinawa Island Guide",
"h1": "Getting to Okinawa from Taiwan, Korea and Hong Kong",
"kicker": "Plan your trip",
"description": "Flights to Naha from Taipei, Seoul, Busan and Hong Kong, direct flights to Ishigaki and Miyako, and the Yaima Maru ferry between Keelung and Ishigaki that began in May 2026.",
"lead": "Okinawa is close to East Asia: Naha has direct flights from Taipei, Seoul, Busan, Hong Kong and other cities, many on low-cost airlines, and flights from Taipei take around 1.5 hours. Some routes go straight to Ishigaki or Miyako. Since 28 May 2026, the Yaima Maru ferry has also linked Keelung in northern Taiwan with Ishigaki overnight, in about 8 hours, the first regular passenger ferry on the route since 2008.",
"checked": "2026-11-28",
"facts": [
    ("Taipei &rarr; Naha", "About 1.5 h flight"),
    ("Direct routes", "Taipei, Seoul, Busan, Hong Kong"),
    ("Ferry", "Keelung &harr; Ishigaki, about 8 h"),
    ("Ferry since", "28 May 2026"),
],
"body": """
<h2 id="flights">Flights</h2>
<p>Routes and airlines change often, especially with low-cost carriers, so compare options for your dates. Flights from Seoul take about 2 to 2.5 hours and from Hong Kong about 2 hours. If you're visiting the Yaeyama Islands, check for direct flights to Ishigaki, which avoid a change in Naha.</p>
<div class="book">
  <h3>Compare flights</h3>
  <p><a href="https://aviasales.tpx.lu/EGnmnwOw" {AFF}>Search flights to Okinawa on Aviasales</a></p>
</div>

<h2 id="ferry">The Keelung&ndash;Ishigaki ferry</h2>
<p>The Yaima Maru, run by Shosen Yaima (Yaima Line), carries up to 545 passengers on the 270 km crossing, with cabins and dormitory rooms. It sails overnight, leaving Keelung late in the evening and arriving in Ishigaki the next morning. In its first months it ran once or twice a week; check the current schedule before planning around it. See <a href="/islands/ishigaki/">Ishigaki</a>.</p>

<h2 id="tips">Tips</h2>
<ul>
  <li>Check your entry rules; see <a href="/plan/entry-requirements/">entry requirements</a>.</li>
  <li>Low-cost fares often exclude checked bags.</li>
  <li>Combine Okinawa with the mainland using a domestic flight; see <a href="/plan/japan-and-okinawa-itinerary/">adding Okinawa to a Japan trip</a>.</li>
</ul>
""".replace("{AFF}", AFF),
"faq": [
    ("Is there a ferry from Taiwan to Okinawa?", "Yes. Since 28 May 2026 the Yaima Maru has sailed between Keelung and Ishigaki, taking about 8 hours."),
    ("How long is the flight from Taipei to Okinawa?", "About 1.5 hours to Naha."),
],
"sources": [
    ("Jiji Press via Adnkronos: Keelung&ndash;Ishigaki ferry", "https://english.adnkronos.com/2026/05/28/ferry-service-to-link-japans-ishigaki-island-taiwan-city/"),
    ("Focus Taiwan: Yaima Maru maiden voyage", "https://focustaiwan.tw/business/202605280018"),
    ("Traffic News: Yaima Maru details (Japanese)", "https://trafficnews.jp/post/665153"),
    ("Antara (Kyodo): route suspended in 2008", "https://jogja.antaranews.com/berita/831747/okinawa-jepang-terhubung-kembali-dengan-taiwan-setelah-18-tahun"),
    ("Kupi: flights from Okinawa", "https://www.kupi.com/en/flights/from-okinawa"),
],
"related": ["/plan/getting-there/", "/islands/ishigaki/", "/plan/entry-requirements/"],
},

# ------------------------------------------------------------ STAY NAHA
{
"path": "/where-to-stay/naha/",
"title": "Where to Stay in Naha: Best Areas for Every Trip | Okinawa Island Guide",
"h1": "Where to stay in Naha",
"kicker": "Where to stay",
"description": "The best areas to stay in Naha: Kokusai-dori and Makishi, Kencho-mae, Omoromachi, Tomari for ferries, Shuri and Asahibashi, with who each suits and transport tips.",
"lead": "For most visitors, the best place to stay in Naha is near Kokusai-dori, between Kencho-mae and Makishi monorail stations, for restaurants, shops and easy transport. Kencho-mae is handy for the airport and buses; Omoromachi is newer and quieter, with big shopping centres; Tomari suits early ferries to the Keramas; and Shuri is calm and close to the castle. Choose somewhere within a few minutes' walk of a Yui Rail station.",
"checked": "2026-11-28",
"facts": [
    ("Best overall", "Kokusai-dori / Makishi"),
    ("Airport and buses", "Kencho-mae, Asahibashi"),
    ("Ferries", "Tomari"),
    ("Quiet", "Shuri, Omoromachi"),
],
"body": """
<h2 id="areas">Areas compared</h2>
<div class="table-wrap"><table>
  <caption>Where to stay in Naha</caption>
  <thead><tr><th scope="col">Area</th><th scope="col">Best for</th><th scope="col">Nearest station</th></tr></thead>
  <tbody>
    <tr><th scope="row">Kokusai-dori / Makishi</th><td>First-timers, food, nightlife</td><td>Makishi, Miebashi</td></tr>
    <tr><th scope="row">Kencho-mae</th><td>Airport access, buses, business hotels</td><td>Kencho-mae</td></tr>
    <tr><th scope="row">Asahibashi</th><td>Naha Bus Terminal and buses across the island</td><td>Asahibashi</td></tr>
    <tr><th scope="row">Tomari</th><td>Early ferries to the Kerama Islands</td><td>Miebashi (10 min walk)</td></tr>
    <tr><th scope="row">Omoromachi</th><td>Families, shopping malls, quieter streets</td><td>Omoromachi</td></tr>
    <tr><th scope="row">Shuri</th><td>History, calm evenings</td><td>Shuri</td></tr>
  </tbody>
</table></div>
<!-- hotel links to add once traffic history is established -->

<h2 id="tips">Tips</h2>
<ul>
  <li>Parking at Naha hotels often costs extra; if you'll rent a car, check before booking.</li>
  <li>Many hotels hold bags before check-in; see <a href="/plan/luggage-storage/">luggage storage</a>.</li>
  <li>From 1 February 2027, Okinawa adds a 2% accommodation tax (capped at &yen;2,000 per person per night).</li>
</ul>
<p>See <a href="/where-to-stay/">where to stay in Okinawa</a> for beach areas.</p>
{BOOKING}
""".replace("{AFF}", AFF).replace("{BOOKING}", '<p class="book">Compare hotels in Naha on ' + booking_link("Naha, Okinawa", "Booking.com") + ", with recent guest reviews and the cancellation terms shown before you book.</p>"),
"faq": [
    ("Where is the best area to stay in Naha?", "Near Kokusai-dori, between Kencho-mae and Makishi stations."),
    ("Is Naha a good base for Okinawa?", "Yes, especially without a car or for a short trip."),
],
"sources": [
    ("Yui Rail: area guide (official)", "https://yui-rail.co.jp/navi/en/?p=246"),
    ("Okinawa Prefecture: accommodation tax notice (official, PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/038/948/syukuhakuzei_en_poster.pdf"),
],
"related": ["/where-to-stay/", "/naha/", "/plan/okinawa-without-a-car/"],
},

# ------------------------------------------------------------ STAY ISHIGAKI
{
"path": "/where-to-stay/ishigaki/",
"title": "Where to Stay on Ishigaki: Town, Resorts or the North | Okinawa Island Guide",
"h1": "Where to stay on Ishigaki",
"kicker": "Where to stay",
"description": "The best areas to stay on Ishigaki: Ishigaki town near the ferry terminal for island-hopping, beach resorts on the south and west coasts, and quiet stays near Kabira and the north.",
"lead": "If you plan to island-hop, stay in Ishigaki town near the Ritou (remote islands) ferry terminal, where you'll find most restaurants and easy walks to the boats for Taketomi and Iriomote. For a beach holiday, choose a resort on the coast, such as around Maezato or Fusaki; for peace and nature, stay near Kabira or in the far north. Outside town, you'll want a car.",
"checked": "2026-11-28",
"facts": [
    ("Island-hopping", "Ishigaki town, near the port"),
    ("Beach resorts", "Maezato, Fusaki"),
    ("Quiet", "Kabira, north"),
    ("Outside town", "Car needed"),
],
"body": """
<h2 id="areas">Areas</h2>
<ul>
  <li><strong>Ishigaki town:</strong> walk to the ferry terminal, Euglena Mall and dozens of restaurants serving Ishigaki beef. Best for short stays and day trips.</li>
  <li><strong>South and west coast resorts:</strong> beachfront hotels with pools, 10&ndash;20 minutes from town.</li>
  <li><strong>Kabira and the north:</strong> guesthouses and small hotels near <a href="/islands/kabira-bay/">Kabira Bay</a>, with dark skies for stargazing.</li>
</ul>
<!-- hotel links to add once traffic history is established -->
<p>Getting around outside town: rent a car, or a scooter or e-bike if you're confident on two wheels (<a href="https://klook.tpx.lu/kc9gJn5C" rel="sponsored nofollow noopener" target="_blank">scooter rentals on Klook</a>).</p>
<p>Staying a night on <a href="/islands/taketomi/">Taketomi</a> or <a href="/islands/iriomote/">Iriomote</a> is also worth it. See our <a href="/islands/ishigaki-itinerary-3-days/">3-day itinerary</a>.</p>
{BOOKING}
""".replace("{AFF}", AFF).replace("{BOOKING}", '<p class="book">Compare hotels on Ishigaki on ' + booking_link("Ishigaki, Okinawa", "Booking.com") + ", with recent guest reviews and the cancellation terms shown before you book.</p>"),
"faq": [
    ("Where should I stay on Ishigaki for island-hopping?", "In Ishigaki town, near the remote islands ferry terminal."),
    ("Do I need a car on Ishigaki?", "Not if you stay in town and focus on ferries; yes for the north and beaches."),
],
"sources": [
    ("japan-guide.com: getting to the Yaeyama Islands", "https://www.japan-guide.com/e/e7202.html"),
    ("Visit Okinawa Japan: ferries between islands (official)", "https://visitokinawajapan.com/plan-your-trip/getting-around-okinawa/ferries-between-islands/"),
],
"related": ["/islands/ishigaki/", "/where-to-stay/", "/islands/ishigaki-itinerary-3-days/"],
},

# ------------------------------------------------------------ STAY MIYAKO
{
"path": "/where-to-stay/miyako/",
"title": "Where to Stay on Miyako: Hirara, Beach Resorts or Irabu | Okinawa Island Guide",
"h1": "Where to stay on Miyako",
"kicker": "Where to stay",
"description": "The best areas to stay on Miyako: Hirara town for restaurants and value, beach resorts near Yonaha Maehama and Shigira, and Irabu and Shimoji for quiet luxury and diving.",
"lead": "Miyako is a driving island, so choose your base by style. Hirara, the main town, has the most restaurants and good-value hotels. For a classic beach holiday, stay near Yonaha Maehama or at the big resorts around Shigira on the south coast. Irabu and Shimoji, across the Irabu Bridge, have quieter luxury hotels and are best for divers.",
"checked": "2026-11-28",
"facts": [
    ("Value, food", "Hirara"),
    ("Beach", "Yonaha Maehama, Shigira"),
    ("Quiet, diving", "Irabu, Shimoji"),
    ("Car", "Essential"),
],
"body": """
<h2 id="areas">Areas</h2>
<ul>
  <li><strong>Hirara:</strong> restaurants, izakaya and convenience; 10&ndash;20 minutes from most beaches.</li>
  <li><strong>Yonaha Maehama and the south-west:</strong> beachfront hotels next to <a href="/islands/yonaha-maehama/">Miyako's best-known beach</a>.</li>
  <li><strong>Shigira (south coast):</strong> a large resort area with golf and several hotels.</li>
  <li><strong><a href="/islands/irabu-and-shimoji/">Irabu and Shimoji</a>:</strong> villas and resorts near 17END and the dive sites.</li>
</ul>
<!-- hotel links to add once traffic history is established -->
<p>See our <a href="/islands/miyako-itinerary-3-days/">3-day Miyako itinerary</a> and <a href="/where-to-stay/">where to stay in Okinawa</a>.</p>
{BOOKING}
""".replace("{AFF}", AFF).replace("{BOOKING}", '<p class="book">Compare hotels on Miyako on ' + booking_link("Miyakojima, Okinawa", "Booking.com") + ", with recent guest reviews and the cancellation terms shown before you book.</p>"),
"faq": [
    ("Where should I stay on Miyako?", "Hirara for value and restaurants; near Yonaha Maehama or Shigira for beaches; Irabu for quiet luxury."),
    ("Do you need a car on Miyako?", "Practically yes; the sights are spread out and buses are limited."),
],
"sources": [
    ("Visit Okinawa Japan: Miyako Island (official)", "https://visitokinawajapan.com/destinations/miyako-islands/miyako-island/"),
    ("Lonely Planet: Yonaha-Maehama", "https://www.lonelyplanet.com/pois/1234012"),
],
"related": ["/islands/miyako/", "/where-to-stay/", "/islands/miyako-itinerary-3-days/"],
},

# ------------------------------------------------------------ PACKING
{
"path": "/plan/packing-list/",
"title": "Okinawa Packing List: What to Bring for Every Season | Okinawa Island Guide",
"h1": "Okinawa packing list",
"kicker": "Plan your trip",
"description": "What to pack for Okinawa: beach gear, rash guards and reef shoes, rain and typhoon kit, winter layers, plug adaptors, documents, and what's easy to buy locally.",
"lead": "Pack light, breathable clothes, a rash guard and reef shoes for the sea, and a light rain jacket for showers. From November to March add a warm layer and a windproof jacket. Bring your International Driving Permit if you'll drive, a Type A plug adaptor if needed (Japan uses 100 V), and some cash. Sunscreen, vinegar for jellyfish stings and most beach gear are easy to buy locally.",
"checked": "2026-11-28",
"facts": [
    ("Plugs", "Type A, 100 V"),
    ("Sea", "Rash guard, reef shoes"),
    ("Winter", "Warm layer, windproof jacket"),
    ("Documents", "Passport, IDP if driving"),
],
"body": """
<h2 id="essentials">Essentials</h2>
<ul>
  <li>Passport, and an International Driving Permit (1949 Geneva) if you'll drive. See <a href="/plan/driving-in-okinawa/">driving</a>.</li>
  <li><a href="/plan/travel-insurance/">Travel insurance</a> details and an <a href="/plan/esim/">eSIM</a>.</li>
  <li>Some yen in cash. See <a href="/plan/money-and-payments/">money and payments</a>.</li>
  <li>Type A plug adaptor and a small power bank.</li>
</ul>

<h2 id="beach">For the beach</h2>
<ul>
  <li>Rash guard or thin wetsuit (sun and jellyfish protection)</li>
  <li>Reef shoes or water shoes</li>
  <li>Reef-friendly sunscreen, hat and sunglasses</li>
  <li>Dry bag for your phone</li>
</ul>

<h2 id="seasons">By season</h2>
<ul>
  <li><strong>Summer (June&ndash;September):</strong> very light clothes, refillable water bottle, rain jacket; see <a href="/plan/okinawa-in-summer/">summer</a>.</li>
  <li><strong>Rainy season (May&ndash;June):</strong> umbrella and quick-dry shoes; see <a href="/plan/rainy-season/">rainy season</a>.</li>
  <li><strong>Winter (December&ndash;February):</strong> sweater or fleece, light down or windproof jacket; see <a href="/plan/okinawa-in-winter/">winter</a>.</li>
</ul>

<h2 id="buy-there">Easy to buy there</h2>
<p>Convenience stores and drugstores sell sunscreen, umbrellas, snacks and toiletries, and beach shops rent snorkelling gear. Hiking? Add sturdy shoes and insect repellent for <a href="/things-to-do/hiking-and-waterfalls/">forest trails</a>.</p>
""".replace("{AFF}", AFF),
"faq": [
    ("What plug does Okinawa use?", "Type A (two flat pins), 100 V, the same as the rest of Japan."),
    ("Do I need warm clothes for Okinawa?", "From November to March, yes: bring a warm layer and a windproof jacket for cool, breezy days."),
],
"sources": [
    ("JNTO: electricity and plugs in Japan", "https://www.japan.travel/en/plan/"),
    ("Okinawa Prefecture: habu jellyfish leaflet (official PDF)", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/005/074/r8_english_leaflet.pdf"),
],
"related": ["/plan/best-time-to-visit/", "/plan/dangerous-sea-life/", "/plan/driving-in-okinawa/"],
},

]
