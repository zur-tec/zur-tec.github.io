# -*- coding: utf-8 -*-
# Knowledge Center content – English. After any change: python3 _tools/hub/build.py

INDEX = dict(
    slug='knowledge',
    title='Tzur Knowledge Center',
    desc='Short guides, articles and videos on Shabbat power, batteries, inverters and solar panels. Plain language, no equipment prices.',
    label='Knowledge Center',
    h1='Know before<br>you buy.',
    lead='Everything worth knowing about Shabbat power, batteries, inverters and solar panels, in plain language. Written by Tzur\'s experts. You may share any piece in full, crediting the source.',
    cards=[
        ('Short guide', 'Six questions before you buy a Shabbat battery', 'Ask them about every quote, ours included. Plus a table for comparing offers side by side.', 'six-questions', 'Read'),
        ('Article', 'Solar panels or another battery?', 'What keeps the lights on over Shabbat, and what cuts the weekday bill. With an 8-panel example and real numbers.', 'panels-or-batteries', 'Read'),
        ('Videos', 'Get to know your inverter', 'Short videos on the Deye inverter screen and on installing a BSL battery (in Hebrew).', '/סרטוני-הדרכה/', 'Watch'),
    ],
)

SIX = dict(
    slug='six-questions',
    title='Six questions before you buy a Shabbat battery',
    desc='Six questions to ask about any Shabbat battery quote: usable capacity, inverter, warranty, service, model and importer. Plus three that most people discover too late.',
    label='Short guide · Tzur Knowledge Center',
    h1='Six questions<br>before you buy.',
    lead='Ask them about every quote, ours included. A supplier who answers clearly and in writing probably knows what they are selling.',
    pdf='six-questions-en.pdf',
    body='''
<ol class="hub-qs">
<li><div><h3>How many usable kWh do I actually get?</h3><p>The battery shows one number, but not all of it can be used. Usable capacity is what decides how many hours the house runs over Shabbat.</p></div></li>
<li><div><h3>What can the inverter run at the same time?</h3><p>An undersized inverter shuts down exactly when the air conditioner or fridge kicks in. Ask for a calculation based on the appliances you run together.</p></div></li>
<li><div><h3>What does the warranty really cover?</h3><p>Do they come to your home? Who takes the battery out and puts it back when there is a fault? Who pays for the technician's visit, the removal and the transport? Ask to see it in writing.</p></div></li>
<li><div><h3>Who looks after me after installation?</h3><p>Ask who you call when there is a fault, and who is responsible for fixing it. It is also worth knowing whether you can contact the importer directly.</p></div></li>
<li><div><h3>Exactly which model am I getting?</h3><p>Ask in writing for the manufacturer and model, the cell type and the number of charge cycles. The same brand can sell several tiers. Also photograph and keep the serial number on the battery, since the warranty is claimed by it.</p></div></li>
<li><div><h3>Who is the importer in Israel?</h3><p>The importer is the one who has to stand behind the warranty years from now. Ask who it is and how long they have been in the field.</p></div></li>
</ol>
<h2><span class="k">Three more</span>that most people discover too late.</h2>
<div class="hub-items">
<div><h3>What isn't included in the price?</h3><p>Check whether the price includes the inverter, delivery, carrying it upstairs and installation. Sometimes people find out only on delivery day.</p></div>
<div><h3>Who carries the battery into the house?</h3><p>A 15 kWh battery weighs about 130 kg. On a high floor with no elevator, book a porter in advance.</p></div>
<div><h3>When will it arrive?</h3><p>Ask for a delivery date in writing, and don't book an installer before the equipment has arrived.</p></div>
</div>
<h2 class="pb"><span class="k">Comparing offers</span>Fill it in for each supplier.</h2>
<p>Print or copy it, fill it in for each supplier, and you'll see at once where an answer is missing.</p>
<div class="tablewrap"><table class="hub-table fill"><thead><tr><th>What to check</th><th>Offer 1</th><th>Offer 2</th></tr></thead><tbody>
<tr><td>Supplier</td><td></td><td></td></tr>
<tr><td>Battery model and manufacturer</td><td></td><td></td></tr>
<tr><td>Usable kWh</td><td></td><td></td></tr>
<tr><td>Inverter power (kW)</td><td></td><td></td></tr>
<tr><td>Warranty: how many years, and what's covered</td><td></td><td></td></tr>
<tr><td>Home visits: who comes and who pays</td><td></td><td></td></tr>
<tr><td>Who to call for a fault</td><td></td><td></td></tr>
<tr><td>Importer</td><td></td><td></td></tr>
<tr><td>Not included in the price</td><td></td><td></td></tr>
<tr><td>Delivery date</td><td></td><td></td></tr>
</tbody></table></div>
''',
    cta_h='Got a quote?',
    cta_p='Email it to us or call, and a Tzur advisor will go through it with you.',
    fine='Written by Tzur\'s team of experts. Disclosure: Tzur Systems sells batteries and inverters. This is general information; the binding details are those in the manufacturer\'s documents and in the quote. You may share this guide in full, crediting the source: Tzur Systems.',
)

PANELS = dict(
    slug='panels-or-batteries',
    title='Solar panels or another battery: which pays off?',
    desc='For Shabbat, a battery is cheaper. For cutting the electricity bill, panels can pay off. A simple comparison with an 8-panel example, cost per kWh and what to check before deciding.',
    label='Article · Tzur Knowledge Center',
    h1='Panels,<br>or another battery?',
    lead='What really keeps the power on over Shabbat, and what cuts the bill on weekdays. A simple comparison with real numbers.',
    pdf='panels-or-batteries-en.pdf',
    body='''
<p class="hub-short">For Shabbat, a battery is cheaper. For cutting the electricity bill, panels can pay off.</p>
<p>A battery stores power and delivers it at night and on cloudy days too. A panel produces power only when the sun shines, but it does so every day, weekdays included.</p>
<p><strong>Tzur's rule:</strong> first decide how many batteries you need to get through a winter Shabbat, as if there were no panels. Only then, separately, check whether panels would pay back the investment.</p>

<h2><span class="k">01</span>What each one gives you</h2>
<div class="tablewrap"><table class="hub-table"><thead><tr><th></th><th>Batteries</th><th>Solar panels</th></tr></thead><tbody>
<tr><td>Friday night</td><td>Supply power</td><td>Produce nothing</td></tr>
<tr><td>Cloudy winter Shabbat</td><td>Whatever was charged in advance</td><td>Little, and you can't know in advance how much</td></tr>
<tr><td>Summer Shabbat, daytime</td><td>Supply power</td><td>Supply the house and charge the batteries</td></tr>
<tr><td>Two-day Yom Tov, or Yom Tov next to Shabbat</td><td>Whatever was charged before the holiday</td><td>If it's sunny, charge on day one for day two</td></tr>
<tr><td>Weekdays</td><td>Store power for the evening</td><td>Lower the electricity bill</td></tr>
<tr><td>What the home needs</td><td>Space for batteries and an inverter</td><td>A free roof, sun without shade, and a suitable inverter</td></tr>
</tbody></table></div>

<h2><span class="k">02</span>Example: 8 panels on the roof</h2>
<p>Eight 650-watt panels on a south-facing roof. A kWh is the unit you pay for on the electricity bill.</p>
<div class="hub-stats">
<div class="hub-stat"><b>5.2</b><span>kW, system size</span></div>
<div class="hub-stat"><b>8,300</b><span>kWh a year, roughly</span></div>
<div class="hub-stat"><b>14</b><span>kWh on an average winter day</span></div>
<div class="hub-stat"><b>160</b><span>kWh in an average week</span></div>
<div class="hub-stat g"><b>₪5,300</b><span>savings a year at most, if all the power is used at home</span></div>
<div class="hub-stat"><b>₪4,000</b><span>income a year, if all the power is sold to the grid</span></div>
</div>
<p><strong>And the batteries?</strong> On an average winter day the 8 panels produce, over the day, about as much as one 15 kWh battery. But that's an average: on a cloudy Shabbat they produce much less, and at night nothing. Skipping a battery because of the panels can leave you without power exactly on a rainy Shabbat.</p>
<p class="hub-note">Assumes 1,600 kWh a year per kW. Savings at 63.52 agorot per kWh including VAT, the household tariff from July 2026. Grid sales at about 48 agorot, possible only for a grid-connected system with approval. Power that is neither used nor sold saves nothing. Winter output is our estimate from the seasonal ratio.</p>

<h2><span class="k">03</span>What a Shabbat kWh costs</h2>
<p>Say you want another 14 kWh for a winter Shabbat, about what the 8 panels produce on an average winter day. Here is how the two options compare:</p>
<div class="hub-vs">
<div class="on"><div class="t">Batteries</div><div class="v">₪450–550</div><div>per kWh</div><div class="s">14 kWh: about ₪6,300–7,700<br>Available at night and on a rainy Shabbat too, if charged in advance</div></div>
<div><div class="t">8 panels</div><div class="v">₪1,100–1,300</div><div>per kWh</div><div class="s">14 kWh: about ₪15,600–18,200<br>Only while the sun shines. On a cloudy Shabbat, much less</div></div>
</div>
<p class="hub-short">For a winter Shabbat, a kWh from a battery costs less than half a kWh from a panel.</p>
<p>On the other hand, panels produce every weekday, and there they can save up to about ₪5,300 a year, as in the example. A battery on its own produces nothing. So the right question isn't "which is cheaper" but what you are buying it for.</p>
<p class="hub-note"><b>How we calculated:</b> panels at ₪3,000 to ₪3,500 per installed kW, including mounting, without permits, divided by 14 kWh. Batteries by their rated capacity. Inverter, battery installation and grid connection are not included. All prices include VAT, are estimates for December 2026 and are not a quote.</p>

<h2><span class="k">04</span>What you don't see at first</h2>
<div class="hub-items">
<div><h3>A bigger inverter</h3><p>The inverter carries power from the batteries and panels into the house. To also run a dryer or oven on weekdays, you need a bigger, more expensive inverter than Shabbat alone requires.</p></div>
<div><h3>Mounting and permits</h3><p>Panels must be anchored to the wind-load standard, with a structural engineer's approval and an inspection by a licensed electrical inspector. Never just lay them on the roof: a panel blown off by the wind is a danger to life.</p></div>
<div><h3>Who installs</h3><p>Tzur Systems installs panels on roofs larger than 50 m², or in special cases. On a small roof, installation is usually done with permits. Don't compromise on an unprofessional installer: it risks electric shock, fire and falling panels.</p></div>
<div><h3>Tiled roof</h3><p>Special hooks are needed, and the panels sit close to the roof.</p></div>
<div><h3>Shade</h3><p>A solar water heater, a tree or a nearby building lowers output.</p></div>
<div><h3>Lifespan</h3><p>An inverter lasts about 10 to 15 years. Panels usually last 25 years or more, but heat wears them faster. So the investment should pay back well before 15 years.</p></div>
</div>

<h2><span class="k">05</span>How to calculate for your home</h2>
<ol class="hub-steps">
<li><div>Work out how much power the house uses over a winter Shabbat, from candle lighting to havdalah.</div></li>
<li><div>Set the number of batteries by that, as if there were no panels.</div></li>
<li><div>Ask for two quotes, without panels and with panels, including inverter, mounting, permits and grid connection. Ask exactly what's included: sometimes the per-panel price includes mounting but not permits.</div></li>
<li><div>Divide the price difference by the yearly savings. The result is the number of years until the investment pays back. For example, if the difference is 5 times the yearly savings, it pays back after 5 years.</div></li>
</ol>

<h2><span class="k">06</span>Who it suits</h2>
<div class="hub-items">
<div><h3>Consider panels if</h3><p>Your roof gets full sun and is suitable for mounting, you use a lot of power by day or can sell to the grid, and you plan to stay in the home for years.</p></div>
<div><h3>Start with batteries if</h3><p>The goal is Shabbat, the roof is small, shaded or shared, or you are renting.</p></div>
</div>
<p>Thinking of adding panels later? Say so up front, so we choose an inverter that will suit them too.</p>
''',
    cta_h='We\'ll calculate it for you.',
    cta_p='Send us your roof size, an electricity bill and a list of the appliances you run on Shabbat.',
    fine='Written by Tzur\'s team of experts. Disclosure: Tzur Systems sells batteries and inverters. All figures are initial estimates for December 2026 and are not a quote; results differ from home to home. You may share this article in full, crediting the source: Tzur Systems.',
)

KNOCK = dict(
    slug='knockout-questions',
    title='What the seller won\'t tell you: 8 questions that sink a bad Shabbat battery',
    desc='8 insider questions that unserious sellers fail: manufacturer or integrator, white-label "sticker" products, authorized or private importer, cell grade, written warranty and more.',
    label='The seller test · Tzur Knowledge Center',
    h1='Your battery may be<br>just a sticker.',
    lead='8 questions from behind the scenes of the battery world. A serious seller answers them easily and in writing. Others start to stammer. Ask them before you pay, and see who is left standing.',
    pdf='knockout-questions-en.pdf',
    body='''
<p class="hub-short">Most regrets don't come on installation day. They come on the day of the first fault, when you find out what you really bought, and from whom.</p>
<p>Two quotes can look identical: same capacity, same warranty years, different price. The difference hides in places nobody explains. So here they are.</p>
<ol class="hub-k">
<li><h3>Is this battery from a manufacturer, or from an integrator?</h3>
<p class="hub-why"><b>Why it matters</b>A manufacturer makes its own cells, which store the energy, and its own management system (BMS), which runs them. An integrator buys cells and a BMS from different suppliers and assembles them into a battery. With an integrator, one name can hide several quality levels, depending on which cells were bought that month. There are also what the trade calls "sticker products": a generic battery off a production line, wearing the label of a brand that doesn't actually make anything.</p>
<p class="hub-flag"><b>Red flag</b>"It's our own brand" or "it's an excellent battery", with no name for the cell maker or the BMS.</p></li>
<li><h3>Who made the cells, and what grade are they?</h3>
<p class="hub-why"><b>Why it matters</b>Lithium cells are sold on the world market in grades. Top-grade cells passed all of the maker's tests. Lower-grade cells, or cells of unknown origin, sell cheaply and look the same from the outside. The difference shows up after a year or two, when capacity drops faster than expected.</p>
<p class="hub-flag"><b>Red flag</b>"Lithium is lithium", or "that's a trade secret".</p></li>
<li><h3>Is the importer authorized by the manufacturer, or private?</h3>
<p class="hub-why"><b>Why it matters</b>An authorized importer has an agreement with the manufacturer: the manufacturer backs the warranty, sends spare parts and updates the software. A private importer buys stock wherever it's cheap, with no official link to the maker. So who will honor the warranty, and in how many years? And if he buys an integrator's product, he doesn't always know exactly what to order. For you, it's a pig in a poke.</p>
<p class="hub-flag"><b>Red flag</b>No letter of authorization from the manufacturer, or "no need, we give the warranty ourselves".</p></li>
<li><h3>Who gives the warranty, and can I see it in writing before I pay?</h3>
<p class="hub-why"><b>Why it matters</b>"Five years' warranty" is a sentence. The question is whose: the seller's, the importer's or the manufacturer's, and what it covers. One more thing that's easy to miss: a deal with no invoice and no VAT may be cheaper today, but without a document you have no proof of the deal, and claiming a warranty becomes very hard.</p>
<p class="hub-flag"><b>Red flag</b>A verbal promise, "we'll sort it out", or a special price "without a receipt".</p></li>
<li><h3>Do I look like I can haul 130 kilos?</h3>
<p class="hub-why"><b>Why it matters</b>On the day of a fault, someone has to get the battery down the stairs. A 15 kWh battery weighs about 130 kg. "Lab warranty" sometimes means you book an electrician to disconnect it, a porter to carry it down, transport to the lab, and then all of it again in reverse. Even when the repair itself is free, getting there can cost several hundred shekels and leave you without power on Shabbat.</p>
<p class="hub-flag"><b>Red flag</b>"We send it to the lab", without saying who disconnects it, who transports it and who pays.</p></li>
<li><h3>What is the exact model code, and is it in the quote?</h3>
<p class="hub-why"><b>Why it matters</b>The same brand and the same capacity can be two different batteries, with different cells, BMS and warranty terms. Only the exact model code, in the quote and on the warranty certificate, says what you will actually get. When the battery arrives, photograph and keep the serial number: the warranty is claimed by it.</p>
<p class="hub-flag"><b>Red flag</b>The quote only says "16 kWh battery".</p></li>
<li><h3>Real talk: how much juice did I actually buy?</h3>
<p class="hub-why"><b>Why it matters</b>"Juice" here means usable kilowatt-hours (kWh). The label shows total capacity. In practice the battery must not be drained completely, so the usable part is smaller, and it differs from model to model. Between two 16 kWh batteries the gap can reach a kWh and a half or more. On a long winter Shabbat, that's the difference between a fridge that runs until havdalah and one that shuts off at noon.</p>
<p class="hub-flag"><b>Red flag</b>The seller only quotes the number on the label.</p></li>
<li><h3>Wait, does the battery even talk to my inverter??</h3>
<p class="hub-why"><b>Why it matters</b>A good battery connects to the inverter with a communication cable and reports at every moment how much charge is left and at what temperature. That's how the inverter charges and discharges correctly. A battery that isn't on the inverter's compatibility list works "blind", by voltage only. The system runs, but less precisely, and sometimes the battery turns out to empty early or never fully charge.</p>
<p class="hub-flag"><b>Red flag</b>"It works with any inverter".</p></li>
</ol>
<h2><span class="k">Your score</span>How many clear answers did you get?</h2>
<div class="hub-score">
<div><b>8 of 8</b><span>A serious seller. Now you can compare prices.</span></div>
<div><b>5 to 7</b><span>Ask for what's missing in writing, before you pay.</span></div>
<div><b>Under 5</b><span>Don't rush. This is the time to keep looking.</span></div>
</div>
<p>At Tzur we answer all eight questions, in writing, before you pay. We work only with authorized importers and leading manufacturers.</p>
''',
    cta_h='Ask us.',
    cta_p='Send us the questions, or a quote you received, and we\'ll answer each one in writing.',
    fine='Written by Tzur\'s team of experts. Disclosure: Tzur Systems sells batteries and inverters. This is general information and does not refer to any specific company or brand. The binding details are those in the manufacturer\'s documents, the quote and the warranty certificate. You may share this guide in full, crediting the source: Tzur Systems.',
)
INDEX['cards'].insert(0, ('The seller test', 'Your battery may be just a sticker', '8 behind-the-scenes questions that unserious sellers fail. Ask before you pay.', 'knockout-questions', 'Read'))
