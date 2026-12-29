# -*- coding: utf-8 -*-
# Foundation articles and glossary – English. Mirrors more_he.py; same order and keys.

FINE = 'Written by the Tzur team of experts. Disclosure: Tzur Systems sells batteries and inverters. This is general information; the binding figures are those in the manufacturer\'s documents and in the quote. You may share this article in full, crediting the source: Tzur Systems.'
CTA_H = 'Want us to size it for you?'
CTA_P = 'Tell us what runs in your home on Shabbat, and a Tzur advisor will match a system to it.'

def A(slug, pdf, title, desc, h1, lead, body, label='Article · Tzur Knowledge Center', cta_h=CTA_H, cta_p=CTA_P):
    return dict(slug=slug, pdf=pdf + '-en.pdf', title=title, desc=desc, label=label, h1=h1, lead=lead,
                body=body, cta_h=cta_h, cta_p=cta_p, fine=FINE)

K = '/en/knowledge/'

STORAGE = A('home-storage', 'home-storage',
 'What is a home storage system, and how does it work?',
 'A home storage system is a private tank of electricity: a battery that stores power and an inverter that runs the house from it. How it works on Shabbat and during outages.',
 'A private tank<br>of electricity.', 'What is in the system, how it charges, and what it gives you on Shabbat and during the week.', f'''
<p class="hub-short">A storage system is a private "tank" of electricity. It charges during the week, and on Shabbat the house runs on it.</p>
<p>The system charges from the grid, or from solar panels if you have them. When needed, it powers the house from the energy stored in it.</p>
<h2><span class="k">01</span>Two main parts</h2>
<div class="hub-items">
<div><h3>The battery</h3><p>Stores the electricity. Its size is measured in kWh, and it sets how many hours the house can run on it. <a href="{K}depth-of-discharge/">What usable kWh means</a></p></div>
<div><h3>The inverter</h3><p>Turns the battery's power into the power your appliances use, and also charges the battery. <a href="{K}inverter/">What an inverter is</a></p></div>
</div>
<h2><span class="k">02</span>What happens on Shabbat</h2>
<p>Before Shabbat begins, the house switches to run on the battery alone. All Shabbat long, the house uses power that was stored before Shabbat. No generator noise, no fumes, and no depending on the neighbors.</p>
<h2><span class="k">03</span>And during the week</h2>
<p>The same system can also protect you during power outages. Exactly what keeps working depends on how the system is connected: which circuits in the house it backs up, and how much charge the battery has at that moment.</p>
<p class="hub-note">How many batteries does your home need? <a href="{K}sizing/">How to size a system</a>, or <a href="/en/calculator/">the Tzur calculator</a>.</p>
''')

ACDC = A('ac-and-dc', 'ac-and-dc',
 'AC vs. DC power: what is the difference, and why does it matter to you?',
 'AC is the power in your wall socket; DC is the power in the battery and the panels. Why every system has an inverter, and why its efficiency sets how much power is left for Shabbat.',
 'Two kinds of power,<br>one inverter between them.', 'Why the battery cannot power the house directly, and what that means for the energy left for Shabbat.', f'''
<p class="hub-short">Your appliances run on AC. The battery stores DC. The inverter translates between them.</p>
<div class="hub-vs">
<div><div class="t">AC · alternating current</div><div class="v">The socket</div><div></div><div class="s">The power that reaches the wall socket. Every appliance in the house runs on it.</div></div>
<div><div class="t">DC · direct current</div><div class="v">The battery</div><div></div><div class="s">The power stored in the battery and produced by solar panels.</div></div>
</div>
<h2><span class="k">01</span>Why you need an inverter</h2>
<p>Household appliances cannot use DC directly. So every storage system has an inverter that turns DC into AC. In the other direction, when the battery charges from the grid, the inverter turns AC into DC.</p>
<h2><span class="k">02</span>Why it matters to you</h2>
<p>Every conversion loses a little energy. A quality inverter loses very little, so more of the energy you stored actually reaches your appliances. Good inverters reach roughly 97% efficiency or more. That leaves more power for Shabbat from the same battery.</p>
<p class="hub-note">The question to ask: what is the efficiency of the inverter in the quote? <a href="{K}inverter/">More on inverters</a></p>
''')

INVERTER = A('inverter', 'inverter',
 'What is an inverter, and how is its size measured?',
 'The inverter sets how many appliances can run at once; the battery sets for how long. What surge power is, and why an undersized inverter shuts off when the fridge starts.',
 'The inverter:<br>the heart of the system.', 'What the inverter does, what the number on it means, and how to know it is enough for your home.', f'''
<p class="hub-short">The inverter sets how many appliances run at once. The battery sets for how long.</p>
<p>The inverter decides when to charge the battery and when to power the house from it, and it is what actually delivers power to your appliances.</p>
<h2><span class="k">01</span>What the number means</h2>
<p>Inverter size is measured in kilowatts (or kVA). A 6 kW inverter can run appliances that together draw up to 6 kW. It does not tell you for how long; the battery decides that.</p>
<p>Example: a fridge, a freezer, lights and a hot plate run together on less than two kilowatts most of the time. Add an air conditioner and an urn heating up, and the number climbs. So add up everything that might run at the same moment, and leave a margin.</p>
<h2><span class="k">02</span>The moment the fridge starts</h2>
<p>Fridges and air conditioners draw far more for a second when they start. This is called surge power. Quality inverters handle roughly double their rated power for a few seconds. An undersized inverter shuts off exactly when the fridge kicks in.</p>
<h2><span class="k">03</span>How much you need</h2>
<div class="hub-items">
<div><h3>An average home on Shabbat</h3><p>A 6 kW inverter is usually enough.</p></div>
<div><h3>A home with several air conditioners</h3><p>Needs a larger inverter, or several inverters in parallel.</p></div>
</div>
<p class="hub-note">Off-grid or hybrid? <a href="{K}off-grid-or-hybrid/">The difference between the two types</a></p>
''')

DOD = A('depth-of-discharge', 'depth-of-discharge',
 'What is depth of discharge, and why does it change the real price of a battery?',
 'You cannot use every kWh printed on a battery. Depth of discharge and usable capacity: what to compare between batteries, and the one question to ask the seller.',
 'The number on the label,<br>and what is left.', 'How much energy you can really take from a battery, and why that is the number to compare.', f'''
<p class="hub-short">Compare usable capacity, not the big number on the label.</p>
<p>Every battery carries a number, for example 15 kWh. But you are not allowed to use all of it. <strong>Depth of discharge</strong> tells you what percentage you can drain without harming the battery.</p>
<div class="hub-vs">
<div><div class="t">10 kWh at 50% depth of discharge</div><div class="v">5 kWh</div><div></div><div class="s">As with old lead-acid batteries, where only about half is recommended for use.</div></div>
<div class="on"><div class="t">10 kWh at 95% depth of discharge</div><div class="v">9.5 kWh</div><div></div><div class="s">Lithium iron phosphate batteries let you use 90% to 100%, depending on the manufacturer.</div></div>
</div>
<h2><span class="k">Example</span>A 15.36 kWh BSL battery</h2>
<p>According to the manufacturer's spec, its depth of discharge is 95%, so its usable capacity is 14.59 kWh. That is the number that sets how many hours the house runs on Shabbat.</p>
<h2><span class="k">Ask the seller</span>One question that prevents a mistake</h2>
<p>"How many kWh do I actually get, and for how many cycles is that guaranteed?"</p>
<p class="hub-note">More questions like this: <a href="{K}six-questions/">Six questions before buying a battery</a></p>
''')

OFFGRID = A('off-grid-or-hybrid', 'off-grid-or-hybrid',
 'Off-grid or hybrid inverter: which is right for you?',
 'Off-grid is simple, reliable and especially suited to Shabbat power. Hybrid works with the grid and with solar panels. Which fits which home.',
 'Off-grid,<br>or hybrid?', 'Two kinds of inverter, and one question that decides it: do you have solar, or plan to?', f'''
<p class="hub-short">Shabbat power and outage backup, without solar: off-grid. Solar, or unusually high demand: hybrid.</p>
<div class="hub-vs">
<div><div class="t">Off-grid</div><div class="v">Simple</div><div></div><div class="s">Powers the house from the battery and uses the grid only to charge it. Reliable, easy to run on Shabbat and less expensive. When its capacity is enough for the home, it is usually the right choice for a Shabbat power system.</div></div>
<div><div class="t">Hybrid</div><div class="v">Flexible</div><div></div><div class="s">Works alongside the grid, takes power from solar panels, can charge the battery when electricity is cheap and has more programming options. Suits homes with solar or planning solar, and homes that need high power.</div></div>
</div>
<p>Tzur's experts will match the type to you once they understand what is in your home.</p>
<p class="hub-note">Considering panels? <a href="{K}panels-or-batteries/">Solar panels or another battery</a>. Want to see how each inverter is set up? <a href="/סרטוני-הדרכה/">The training videos (Hebrew)</a></p>
''')

SIZING = A('sizing', 'sizing',
 'Sizing a system for your home: how many batteries do you need for Shabbat?',
 'Two questions set the system: how much power the house uses on Shabbat, and what runs at the same time. An example table for a typical home, and what drives consumption up.',
 'How many batteries<br>for Shabbat?', 'Two questions, one table, and what changes the math in summer.', f'''
<p class="hub-short">How much the house uses on Shabbat sets the battery. What runs at once sets the inverter.</p>
<h2><span class="k">01</span>A typical home, one Shabbat</h2>
<p>Shabbat lasts about 25 hours. These numbers are a first estimate only, since consumption depends on each appliance model and on each family's habits.</p>
<div class="tablewrap"><table class="hub-table"><thead><tr><th>Appliance</th><th>Hours on Shabbat</th><th>Estimated use</th></tr></thead><tbody>
<tr><td>Fridge</td><td>25 hours</td><td>about 1 to 1.5 kWh</td></tr>
<tr><td>Freezer</td><td>25 hours</td><td>about 1 to 1.5 kWh</td></tr>
<tr><td>5 LED bulbs</td><td>8 to 10 hours</td><td>about 0.5 kWh</td></tr>
<tr><td>Hot plate</td><td>18 to 20 hours</td><td>about 3 to 6 kWh</td></tr>
<tr><td>Urn</td><td>Throughout Shabbat</td><td>about 1.5 to 2.5 kWh</td></tr>
<tr><td><strong>Total</strong></td><td></td><td><strong>about 7 to 12 kWh</strong></td></tr>
</tbody></table></div>
<p>Compare the consumption to the battery's <a href="{K}depth-of-discharge/">usable capacity</a>, and leave a margin.</p>
<h2><span class="k">02</span>What drives consumption up</h2>
<p>Mostly air conditioners. One air conditioner running for a few hours can add several kWh, and in summer that is very noticeable. A home that wants air conditioning on Shabbat usually needs two batteries or more.</p>
<h2><span class="k">03</span>No guessing</h2>
<p>In <a href="/en/calculator/">the Tzur calculator</a> you enter the appliances in your home and the hours they run. Its result is also a first estimate. The final recommendation on battery and inverter comes after an advisor's check.</p>
''', cta_h='List what runs on Shabbat', cta_p='Send us the list, and a Tzur advisor will calculate the size for you.')

PLACE = A('placement', 'placement',
 'Where can the storage system go in your home?',
 'A storeroom, utility room, service balcony or parking spot. What to check: water and sun, temperature, ventilation, distance from the electrical panel and noise. And how much a battery weighs.',
 'Where does<br>the system go?', 'A storage system takes about the space of a small cabinet. Five things to check before choosing a spot.', f'''
<p class="hub-short">A 15 kWh battery weighs about 130 kg, so it stands on the floor or hangs on a strong wall.</p>
<p>Common spots: a storeroom, a utility room, a service balcony or a parking spot, subject to the manufacturer's instructions.</p>
<h2><span class="k">01</span>What to check</h2>
<ol class="hub-steps">
<li><div><h3>Protection from water and sun</h3><p>An open space needs equipment with a high protection rating (IP65), preferably in the shade.</p></div></li>
<li><div><h3>Temperature</h3><p>Extreme heat shortens a battery's life. Check the temperature range in the model's spec.</p></div></li>
<li><div><h3>Ventilation</h3><p>The inverter warms up while working and needs air around it.</p></div></li>
<li><div><h3>Distance from the electrical panel</h3><p>The closer it is, the simpler the installation.</p></div></li>
<li><div><h3>Noise</h3><p>The inverter has a quiet fan. Installing it right next to a bedroom is not recommended.</p></div></li>
</ol>
<h2><span class="k">Example</span>A BSL battery on the wall</h2>
<p>According to the manufacturer's manual, it hangs on a concrete or solid-block wall at least 10 cm thick that bears more than 200 kg, and not on a wooden wall. A ventilated structure is recommended, with no direct sun, rain or snow. Dimensions: 56 cm wide, 83 cm high and 23.5 cm deep.</p>
<p class="hub-note">The final location is set by the model's installation instructions and a licensed electrician's inspection. <a href="/סרטוני-הדרכה/">Video: getting ready for the battery installation (Hebrew)</a></p>
''')

TYPES = A('battery-types', 'battery-types',
 'Lithium iron phosphate, regular lithium and lead-acid: what is the difference?',
 'Three battery types, and why lithium iron phosphate (LFP) is today\'s standard for home batteries: safety, thousands of cycles and nearly full use.',
 'Three types,<br>one standard.', 'Lead-acid, regular lithium and lithium iron phosphate. What each gives you at home.', f'''
<p class="hub-short">Lithium iron phosphate (LFP) is today's standard for home batteries.</p>
<div class="hub-items">
<div><h3>Lead-acid</h3><p>The old generation. Cheap to buy, but very heavy, lasts fewer years and only a small part of it is usable. Over the years it usually ends up costing more.</p></div>
<div><h3>Regular lithium</h3><p>As in phones and some cars. Stores a lot of energy in little weight. At home, where weight matters less, that advantage is small.</p></div>
<div><h3>Lithium iron phosphate</h3><p>Very safe, barely heats up, withstands thousands of charge cycles and lets you use almost all of its capacity.</p></div>
<div><h3>At Tzur</h3><p>Every battery Tzur installs is lithium iron phosphate.</p></div>
</div>
<p class="hub-note">How many years does it last? <a href="{K}battery-life/">A battery's lifespan</a></p>
''')

LIFE = A('battery-life', 'battery-life',
 'How many years does a battery last, and what shortens its life?',
 'A quality LFP battery is rated for 6,000 cycles or more and about 15 years. What shortens its life, and why for a Shabbat system age matters more than cycle count.',
 'How many years<br>does it last?', 'Cycles, years, and three things that age a battery faster.', f'''
<p class="hub-short">A quality LFP battery is usually rated for 6,000 charge cycles or more, with a design life of about 15 years.</p>
<p>Even after that many cycles the battery does not "die". It keeps working, just with less capacity.</p>
<h2><span class="k">01</span>What shortens a battery's life</h2>
<ol class="hub-steps">
<li><div><h3>Heat</h3><p>A battery standing in direct sun ages faster. <a href="{K}placement/">Where to install</a></p></div></li>
<li><div><h3>Full discharge, again and again</h3><p>A correctly set-up system always leaves a small reserve.</p></div></li>
<li><div><h3>An inverter that does not match the battery</h3><p>The inverter and the battery need to "talk", meaning the inverter reads the battery's state and charges accordingly.</p></div></li>
</ol>
<h2><span class="k">02</span>A battery for Shabbat</h2>
<p>In a Shabbat system the battery works mainly once a week, so it builds up few cycles a year. Its lifespan is then set mostly by its age and the conditions it stands in.</p>
''')

GEN = A('batteries-vs-generator', 'batteries-vs-generator',
 'Batteries vs. a Shabbat generator: the full comparison',
 'A Shabbat generator costs money every month, is noisy, pollutes, and depends on a neighbor and on fuel. A storage system is paid for once. A comparison in five points.',
 'Still on<br>a generator?', 'Cost, quiet, reliability and safety. And what the system gives you during the week.', f'''
<p class="hub-short">A generator is paid for every month. A storage system is paid for once, and charged with ordinary electricity.</p>
<p>Many neighborhoods use shared generators on Shabbat. According to a report in Calcalist, producing a kWh with such generators costs roughly 3 to 4 shekels, several times the cost at power plants. According to a government decision, these generators are also a safety hazard and pollute the environment.</p>
<ol class="hub-steps">
<li><div><h3>Long-term cost</h3><p>A generator is paid for every month. A storage system is paid for once.</p></div></li>
<li><div><h3>Quiet and clean air</h3><p>No noise and no fumes.</p></div></li>
<li><div><h3>Reliability</h3><p>The system does not depend on a neighbor, on fuel or on a fault in the neighborhood generator.</p></div></li>
<li><div><h3>Safety</h3><p>No improvised connections and no cables running between buildings.</p></div></li>
<li><div><h3>A weekday bonus</h3><p>The system can also protect the house during power outages. Exactly what keeps working depends on how it is connected and how much charge the battery has.</p></div></li>
</ol>
<p>Dozens of Tzur customers have already switched from a generator to batteries.</p>
''', cta_h='Ready to leave the generator?', cta_p='Tell us what runs in your home on Shabbat, and we will build you a system.')

_G = [
 ('Electricity basics', [
  ('ac', 'AC power (alternating current)', 'The power that comes from the wall socket. Every appliance in the house runs on it.'),
  ('dc', 'DC power (direct current)', 'The power stored in the battery and produced by solar panels. Appliances cannot use it directly, so an inverter is needed.'),
  ('volt', 'Volt (V)', 'The "pressure" of electricity. Homes run at 230 volts; a home battery usually works at 48 or 51.2 volts.'),
  ('kw', 'Kilowatt (kW)', 'How much power flows at a given moment, like the width of a tap. A small air conditioner draws about one kilowatt while running.'),
  ('kwh', 'kWh (kilowatt-hour)', 'The amount of energy used or stored, like the amount of water in a tank. A one-kilowatt appliance running for one hour uses one kWh.'),
  ('kva', 'kVA (kilovolt-ampere)', 'Another way to measure power, mainly for inverters and grid connections. Close to a kilowatt, but not identical.'),
  ('phase', 'Single-phase and three-phase', 'Most apartments have a single-phase connection (one line). Large homes and institutions have three-phase (three lines), which allows higher power.'),
  ('surge', 'Surge power (starting power)', 'Appliances with a motor, such as a fridge or air conditioner, draw far more for a second when they start. A good inverter must handle that moment.'),
 ]),
 ('Batteries', [
  ('battery', 'Battery', 'The device that stores electricity, like a water tank for power.'),
  ('capacity', 'Capacity', 'How much energy the battery can store, in kWh. For example: a 15 kWh battery.'),
  ('usable', 'Usable capacity', 'The part of the capacity you can really use without harming the battery. This is the number worth comparing.'),
  ('dod', 'Depth of discharge (DoD)', 'What percentage of the battery may be drained. A 10 kWh battery at 90% depth of discharge gives you 9 kWh in practice.'),
  ('cycle', 'Charge cycle', 'One full charge and one discharge. Quality lithium batteries withstand thousands of cycles.'),
  ('lfp', 'Lithium iron phosphate (LFP / LiFePO4)', 'The safest and most durable home battery type today. Barely heats up and lasts many years.'),
  ('lead', 'Lead-acid battery', 'The old generation. Heavy, lasts fewer years, and only a small part of it is usable.'),
  ('bms', 'BMS (battery management system)', 'The "brain" inside the battery. Protects it from overcharge, over-discharge and heat.'),
  ('ip', 'Protection rating (IP)', 'How well a device is protected from dust and water. IP65 suits an open balcony too. IP20 suits only a closed, dry room.'),
  ('integrator', 'Integrator', 'A company that assembles other manufacturers\' cells and management system into a complete battery. Worth checking who made each part of the model in the quote.'),
 ]),
 ('Inverters and the system', [
  ('inverter', 'Inverter', 'The device that turns the battery\'s DC into the AC the house uses. It also charges the battery from the grid or from panels.'),
  ('size', 'Inverter size', 'How many appliances can run together, in kilowatts. A 6 kW inverter can run appliances that together draw up to 6 kW.'),
  ('offgrid', 'Off-grid inverter', 'An inverter that powers the house from the battery and uses the grid only for charging. Simple, reliable, and especially suited to Shabbat power.'),
  ('hybrid', 'Hybrid inverter', 'An inverter that works with the grid and with solar panels, and manages between them and the battery.'),
  ('transfer', 'Transfer time', 'How long the system takes to switch from the grid to the battery. In good systems it is milliseconds, and the lights do not flicker.'),
  ('parallel', 'Parallel connection', 'Connecting several inverters or several batteries together for more power or more capacity.'),
  ('comm', 'Battery–inverter communication', 'The battery reports its state of charge to the inverter, which charges and discharges accordingly. Without it, the inverter is "guessing".'),
  ('monitor', 'Monitoring', 'An app or screen that shows how much charge is left and how much the house is using.'),
 ]),
 ('Solar and institutions', [
  ('panel', 'Solar panel', 'A panel that turns sunlight into DC power.'),
  ('kwp', 'Kilowatt-peak (kWp)', 'The size of a solar system. A 10 kWp system produces up to 10 kW at peak hours.'),
  ('yield', 'Annual yield', 'How many kWh a solar system produces in a year. Depends on the roof\'s direction, shading and region.'),
  ('grid', 'Grid-tied system', 'A solar system that sells its power to the grid and does not store it.'),
  ('supplier', 'Private electricity supplier', 'A company that sells household power instead of the national electric company, sometimes at a discount. The lines and the meter stay the same.'),
  ('institution', 'Institutional storage system', 'A large system, usually three-phase, for a synagogue, yeshiva or institution. Designed around the consumption of a whole building.'),
 ]),
]
_gb = ''
for i, (sec, items) in enumerate(_G, 1):
    _gb += f'<h2><span class="k">{i:02d}</span>{sec}</h2>\n<div class="hub-items">\n'
    for key, term, text in items:
        _gb += f'<div id="{key}"><h3>{term}</h3><p>{text}</p></div>\n'
    _gb += '</div>\n'
GLOSSARY = A('glossary', 'glossary',
 'Glossary: 32 terms worth knowing before you buy a battery',
 'kWh, kilowatt, depth of discharge, BMS, off-grid, hybrid and more. Every term in plain language, with an example from the home.',
 'The words in the quote,<br>made simple.', 'Every term in plain language, with an example from the home. Keep this page handy when you read a quote.',
 _gb, label='Glossary · Tzur Knowledge Center', cta_h='Found a word that is not here?', cta_p='Write to us, and we will add it and explain.')

ARTICLES = [STORAGE, SIZING, INVERTER, DOD, OFFGRID, ACDC, PLACE, TYPES, LIFE, GEN, GLOSSARY]

CARDS = [
 ('Basics', STORAGE['title'], 'Battery, inverter, and what happens on Shabbat and in outages.', STORAGE['slug']),
 ('Sizing', SIZING['title'], 'An example table for a typical home, and what raises consumption in summer.', SIZING['slug']),
 ('Inverters', INVERTER['title'], 'How many appliances at once, and what happens when the fridge starts.', INVERTER['slug']),
 ('Batteries', DOD['title'], 'The number on the label versus what you can really use.', DOD['slug']),
 ('Inverters', OFFGRID['title'], 'Two types, and one question that decides it.', OFFGRID['slug']),
 ('Basics', ACDC['title'], 'Why every system has an inverter, and why its efficiency matters.', ACDC['slug']),
 ('Installation', PLACE['title'], 'Five things to check before choosing a spot.', PLACE['slug']),
 ('Batteries', TYPES['title'], 'Lead-acid, regular lithium and lithium iron phosphate.', TYPES['slug']),
 ('Batteries', LIFE['title'], 'Cycles, years, and what ages a battery faster.', LIFE['slug']),
 ('Comparison', GEN['title'], 'Cost, quiet, reliability and safety, in five points.', GEN['slug']),
 ('Glossary', GLOSSARY['title'], 'Every word in the quote, in plain language.', GLOSSARY['slug']),
]
