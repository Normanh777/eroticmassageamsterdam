# City pages: three layouts and rotating wording, so the pages differ in text and in design. Executed inside build.py's namespace.
CITY_TYPE = {}
for _n in ("Schiphol", "Hoofddorp", "Aalsmeer", "Vianen", "Amstelveen", "Almere"):
    CITY_TYPE[_n] = "travel"      # airports, offices, commuters
for _n in ("Haarlem", "Utrecht", "Den Haag", "Rotterdam", "Delft", "Leiden", "Eindhoven", "Maastricht", "Zaandam", "Zandvoort"):
    CITY_TYPE[_n] = "city"        # cities and places people visit
for _n in ("Hilversum", "Naarden", "Bussum", "Huizen", "Laren", "Weesp", "Diemen", "Purmerend", "Uithoorn", "Heemskerk"):
    CITY_TYPE[_n] = "home"        # residential places
PKG_BY_ID = {p[1]: p for p in PACKAGES}


def _v(options, i):
    return options[i % len(options)]


def city_inner(slug, name, nl=False):
    i = [c for _, c in CITIES].index(name)
    kind = CITY_TYPE[name]
    a, b = (NL_CITY if nl else CITY_TEXT)[name]
    h_more, about, tip = CITY_MORE[name][1 if nl else 0]
    ids = CITY_MORE[name][2]
    far = name in FAR
    price = PRICE_OF.get(name, "")
    pm = re.match(r"(\d) hours (.*)", price)
    amount = pm.group(2) if pm else price
    hours = pm.group(1) if pm else None
    near = NEAR[name]
    N = E(name)
    P_ = (lambda p: NLMAP[p]) if nl else (lambda p: p)
    city_url = lambda x: P_(f"/{CITY_SLUG[x]}/")
    photo = PKG_BY_ID[ids[0]][5]

    # quick facts
    if nl:
        quick = {"Tarief": (f"{amount}, minimaal {hours} uur" if pm else f"{price} per uur"), "Extra uur": "€ 160",
                 "Aankomst": "In overleg" if far else "Binnen een uur", "Open": "Dagelijks vanaf 16:00"}
    else:
        quick = {"Rate": (f"{amount}, minimum {hours} hours" if pm else f"{price} per hour"), "Extra hour": "€ 160",
                 "Arrival": "By arrangement" if far else "Within an hour", "Open": "Daily from 16:00"}
    quick_html = '<dl class="facts quick">' + "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in quick.items()) + "</dl>"

    # price sentence, three wordings
    if nl:
        price_line = _v([
            (f"Voor {name} rekenen wij {amount} bij een boeking van minimaal {NUM_NL[hours]} uur." if pm else f"Een uur massage in {name} kost {price}.") + " Wilt u langer, dan komt daar € 160 per uur bij.",
            (f"In {name} boekt u minimaal {NUM_NL[hours]} uur, voor {amount}." if pm else f"Het uurtarief in {name} is {price}.") + " Elk volgend uur kost € 160, en wij bevestigen het bedrag altijd vooraf in de chat.",
            (f"Het tarief voor {name} is {amount}; daarvoor komt uw masseuse minimaal {NUM_NL[hours]} uur." if pm else f"{name}: {price} voor het eerste uur.") + " Verlengen kost € 160 per uur. U weet het totaalbedrag voordat u boekt.",
        ], i)
        arr = (f"Omdat {name} ver van Amsterdam ligt, spreken wij de aankomsttijd met u af in de chat." if far else _v([
            f"Uw masseuse vertrekt uit Amsterdam en is binnen een uur in {name}.",
            f"Reken voor {name} op een aankomst binnen een uur nadat uw boeking is bevestigd.",
            f"Vanuit Amsterdam is uw masseuse binnen een uur bij u in {name}."], i))
        book = _v([
            f"Open de chat en geef uw adres of hotel in {name} door, met de tijd die u uitkomt en de masseuse van uw voorkeur. Wij laten weten of zij beschikbaar is en wat het kost.",
            f"Eén bericht in de chat is genoeg: waar u bent in {name}, hoe laat u wilt en wie u graag ontvangt. Daarna bevestigen wij tijd en tarief.",
            f"Boeken gaat via de chat. Noem uw locatie in {name}, het gewenste tijdstip en eventuele wensen. U krijgt van ons een bevestiging met het tarief.",
            f"Stuur ons via de chat uw adres in {name} en het tijdstip. Heeft u al een masseuse gekozen, noem dan haar naam. Wij regelen de rest en bevestigen alles vooraf."], i)
        lead = _v([f"Uw masseuse komt naar uw hotel of naar u thuis in {name}.", f"Erotische massage op locatie in {name}, op het tijdstip dat u kiest.",
                   f"Geen salon, maar een masseuse die bij u in {name} langskomt."], i)
    else:
        price_line = _v([
            (f"For {name} we charge {amount} for a booking of at least {NUM_EN[hours]} hours." if pm else f"One hour of massage in {name} is {price}.") + " If you would like longer, every extra hour is € 160.",
            (f"In {name} you book at least {NUM_EN[hours]} hours, for {amount}." if pm else f"The hourly rate in {name} is {price}.") + " Each following hour is € 160, and we always confirm the amount in the chat beforehand.",
            (f"The rate for {name} is {amount}; for that your masseuse stays at least {NUM_EN[hours]} hours." if pm else f"{name}: {price} for the first hour.") + " Extending is € 160 per hour. You know the total before you book.",
        ], i)
        arr = (f"Because {name} is far from Amsterdam, we agree the arrival time with you in the chat." if far else _v([
            f"Your masseuse leaves from Amsterdam and is in {name} within an hour.",
            f"For {name}, count on an arrival within an hour after your booking is confirmed.",
            f"From Amsterdam your masseuse is with you in {name} within an hour."], i))
        book = _v([
            f"Open the chat and give us your address or hotel in {name}, the time that suits you and the masseuse you prefer. We let you know if she is available and what it costs.",
            f"One message in the chat is enough: where you are in {name}, what time you would like and who you would like to receive. We then confirm time and rate.",
            f"Booking is done by chat. Mention your location in {name}, the time you prefer and any wishes. You receive a confirmation with the rate.",
            f"Send us your address in {name} and the time through the chat. If you have already chosen a masseuse, mention her name. We arrange the rest and confirm everything beforehand."], i)
        lead = _v([f"Your masseuse comes to your hotel or home in {name}.", f"Outcall erotic massage in {name}, at the time you choose.",
                   f"No salon, but a masseuse who visits you in {name}."], i)

    # three massages highlighted per city, different ones each time
    ms = MASSAGES_NL if nl else MASSAGES
    picks = [ms[(i + k * 2) % len(ms)] for k in range(3)]
    m_tiles = "".join(f'<li><a class="tile" href="{P_(f"/{s}/")}"><span class="tile-b"><h3>{E(n)}</h3><p>{E(d)}</p></span></a></li>' for s, n, d in picks)
    m_head = _v(["Drie massages om uit te kiezen", "Welke massage past bij u?", "Onze suggesties"] if nl else ["Three massages to choose from", "Which massage suits you?", "Our suggestions"], i)
    m_all = (f'<p class="center"><a class="link" href="/nl/massages/">Alle negen massages bekijken</a></p>' if nl else '<p class="center"><a class="link" href="/services/">View all nine massages</a></p>')
    massages_sec = f'<section class="sec sec-alt sec-c"><div class="wrap"><h2>{m_head}</h2><ul class="tiles tiles-3">{m_tiles}</ul>{m_all}</div></section>'

    # packages
    if nl:
        pk_cards = "".join(pkg_card_nl(PKG_BY_ID[x]).replace(f'href="/packages/{x}/" hreflang="en">Meer informatie (Engels)', f'href="/nl/pakketten/{x}/">Meer over dit pakket') for x in ids)
        pk_chips = "".join(f'<li><a href="/nl/pakketten/{x}/">{E(PKG_NL[x][0])}</a></li>' for x in ids) + '<li><a href="/nl/pakketten/">Alle pakketten</a></li>'
        pk_h = f"Pakketten die bij {N} passen"
        pk_note = f"Het tarief voor een pakket in {N} bevestigen wij in de chat."
    else:
        pk_cards = "".join(pkg_card(PKG_BY_ID[x]) for x in ids)
        pk_chips = "".join(f'<li><a href="/packages/{x}/">{E(PKG_NAME_EN[x])}</a></li>' for x in ids) + '<li><a href="/packages/">All packages</a></li>'
        pk_h = f"Packages that suit {N}"
        pk_note = f"We confirm the rate for a package in {N} in the chat."
    pk_cards = re.sub(r' id="[a-z-]+"', "", pk_cards)

    near_links = join_links([f'<a href="{city_url(x)}">{E(x)}</a>' for x in near], "en" if nl else "and") if near else ""
    near_p = ((f"<p>Verblijft u net buiten {N}? Wij komen ook in {near_links}.</p>" if nl else f"<p>Staying just outside {N}? We also visit {near_links}.</p>") if near else "")
    outcall = (f'<p>Nieuw bij ons? Lees hoe een <a href="/nl/erotische-massage-aan-huis/">erotische massage aan huis</a> verloopt.</p>' if nl
               else '<p>New to this? Read how an <a href="/outcall-massage-amsterdam/">outcall massage</a> works.</p>')
    T = (lambda en, nl_: nl_) if nl else (lambda en, nl_: en)
    prices_link = T('See all <a href="/prices/">prices</a>.', 'Bekijk alle <a href="/nl/prijzen/">prijzen</a>.')
    book_more = T('Read more on the <a href="/bookings/">bookings</a> page.', 'Lees meer op de pagina <a href="/nl/boeken/">boeken</a>.')
    hours_s = HOURS_NL if nl else HOURS_EN
    girls_h = _v(["Onze masseuses", f"Wie komt er naar {name}?", "Kies uw masseuse"] if nl else ["Our masseuses", f"Who comes to {name}?", "Choose your masseuse"], i)
    girls = (f'<section class="sec sec-wine sec-c"><div class="wrap"><h2>{E(girls_h)}</h2><ul class="cards">{"".join(card(m) for m in city_girls(name, 8))}</ul>'
             f'<p class="center"><a class="link" href="{P_("/our-masseuses/")}">{T("View all masseuses", "Bekijk alle masseuses")}</a></p></div></section>')
    fig = pic(photo, T(f"Erotic massage in {name}", f"Erotische massage in {name}"), 600, 400, eager=True)
    intro_h = T(f"Erotic massage at your hotel or home in {N}", f"Erotische massage aan huis of in uw hotel in {N}")
    steps = [(T("Send a message", "Stuur een bericht"), book),
             (T("Your masseuse travels to you", "Uw masseuse komt naar u toe"), arr + " " + hours_s),
             (T("Enjoy your massage", "Geniet van uw massage"), T("She brings the oil. All you need is a made bed with a large towel and a shower.", "Zij neemt de olie mee. U heeft alleen een opgemaakt bed met een grote handdoek en een douche nodig."))]
    steps_html = '<ol class="steps">' + "".join(f"<li><h3>{E(h)}</h3><p>{E(p)}</p></li>" for h, p in steps) + "</ol>"
    price_h = T(f"Price in {N}", f"Prijs in {N}")
    arr_h = T(f"How quickly can your masseuse be in {N}?", f"Hoe snel kan uw masseuse in {N} zijn?")
    book_h = T("How to book", "Zo boekt u")
    tip_card = f'<blockquote class="tip"><p>{E(tip)}</p></blockquote>'

    if kind == "travel":   # facts, photo beside the text, a three-step visit, then masseuses
        body = (f'<section class="sec"><div class="wrap">{quick_html}<div class="split"><div class="split-img">{fig}</div>'
                f'<div class="prose"><h2>{intro_h}</h2><p>{E(a)}</p><p>{E(about)}</p></div></div></div></section>'
                f'<section class="sec sec-alt sec-c"><div class="wrap"><h2>{T("From message to massage", "Van bericht tot massage")}</h2>{steps_html}</div></section>'
                f'<section class="sec"><div class="wrap narrow prose"><h2>{E(h_more)}</h2>{tip_card}<p>{E(b)}</p>'
                f'<h2>{price_h}</h2><p>{E(price_line)} {prices_link}</p>'
                f'<h2>{pk_h}</h2><p>{pk_note}</p><ul class="chips">{pk_chips}</ul>{near_p}{outcall}</div></section>'
                f'{girls}{massages_sec}')
    elif kind == "city":   # story first with the photo on the right, packages as cards, price lower down
        body = (f'<section class="sec"><div class="wrap"><div class="split split-r"><div class="prose"><h2>{E(h_more)}</h2><p>{E(about)}</p>{tip_card}</div>'
                f'<div class="split-img">{fig}</div></div></div></section>'
                f'<section class="sec sec-wine sec-c"><div class="wrap"><h2>{pk_h}</h2><p class="intro">{pk_note}</p><ul class="pkgs">{pk_cards}</ul></div></section>'
                f'<section class="sec"><div class="wrap narrow prose">{quick_html}<h2>{intro_h}</h2><p>{E(a)}</p><p>{E(b)}</p>'
                f'<h2>{price_h}</h2><p>{E(price_line)} {prices_link}</p>'
                f'<h2>{arr_h}</h2><p>{E(arr)}</p>{near_p}'
                f'<h2>{book_h}</h2><p>{E(book)} {hours_s} {book_more}</p>{outcall}</div></section>'
                f'{massages_sec}{girls}')
    else:                  # home: text first, masseuses early, photo as a banner
        body = (f'<section class="sec"><div class="wrap narrow prose"><h2>{intro_h}</h2><p>{E(a)}</p><p>{E(b)}</p>{quick_html}</div></section>'
                f'{girls}'
                f'<section class="sec"><div class="wrap narrow prose"><figure class="fig">{fig}</figure><h2>{E(h_more)}</h2><p>{E(about)}</p>{tip_card}'
                f'<h2>{pk_h}</h2><p>{pk_note}</p><ul class="chips">{pk_chips}</ul>'
                f'<h2>{price_h}</h2><p>{E(price_line)} {prices_link}</p>'
                f'<h2>{book_h}</h2><p>{E(book)} {book_more}</p>'
                f'<h2>{arr_h}</h2><p>{E(arr)} {hours_s}</p>{near_p}{outcall}</div></section>'
                f'{massages_sec}')

    # FAQ: five questions per city from a larger pool, with a type-specific one
    if nl:
        pool = [(f"Wat kost een erotische massage in {name}?", price_line),
                (f"Hoe snel kan een masseuse in {name} zijn?", arr),
                (f"Tot hoe laat kan ik boeken in {name}?", HOURS_NL),
                (f"Komen jullie ook naar een hotel in {name}?", f"Ja. Uw masseuse komt naar uw hotelkamer, appartement of huis in {name}."),
                (f"Kan ik zelf een masseuse kiezen voor {name}?", "Ja. Noem haar naam in de chat. Is zij niet beschikbaar, dan stellen wij een andere masseuse voor en beslist u."),
                (f"Moet ik lang van tevoren boeken voor {name}?", "Boeken op dezelfde dag is vaak mogelijk. Heeft u een favoriete masseuse of een vast tijdstip, boek dan eerder."),
                (f"Kan ik in {name} ook twee masseuses boeken?", "Ja, met een 4 hands massage of het pakket Duo Deluxe. Het tarief voor twee masseuses hoort u in de chat."),
                (f"Hoe kan ik betalen in {name}?", PAY_NL)]
        special = {"travel": (f"Kan ik in {name} boeken rond mijn vlucht of werkdag?", "Ja. Geef uw tijden door in de chat, dan plannen wij de massage eromheen."),
                   "city": (f"Kunnen wij in {name} eerst samen uit eten?", "Ja, met het pakket Dinner Date: eerst samen dineren en daarna de massage in uw hotel of thuis."),
                   "home": (f"Komen jullie in {name} ook bij mensen thuis?", f"Ja. Uw masseuse komt in {name} zowel bij mensen thuis als in hotels. Een opgemaakt bed met een handdoek en een douche zijn genoeg.")}[kind]
        ftitle = _v([f"Vragen over erotische massage in {name}", f"Veelgestelde vragen over {name}", f"Goed om te weten voor {name}"], i)
    else:
        pool = [(f"What does an erotic massage in {name} cost?", price_line),
                (f"How quickly can a masseuse be in {name}?", arr),
                (f"Until what time can I book in {name}?", HOURS_EN),
                (f"Do you also come to a hotel in {name}?", f"Yes. Your masseuse comes to your hotel room, apartment or home in {name}."),
                (f"Can I choose my own masseuse for {name}?", "Yes. Mention her name in the chat. If she is not available, we suggest another masseuse and you decide."),
                (f"Do I need to book far ahead for {name}?", "Same day bookings are often possible. If you have a favourite masseuse or a fixed time in mind, book earlier."),
                (f"Can I book two masseuses in {name}?", "Yes, with a 4 hands massage or the Duo Deluxe package. We tell you the rate for two masseuses in the chat."),
                (f"How can I pay in {name}?", PAY_EN)]
        special = {"travel": (f"Can I book in {name} around my flight or working day?", "Yes. Give us your times in the chat and we plan the massage around them."),
                   "city": (f"Can we have dinner together first in {name}?", "Yes, with the Dinner Date package: dinner together first, and then the massage at your hotel or home."),
                   "home": (f"Do you also visit private homes in {name}?", f"Yes. In {name} your masseuse visits private homes as well as hotels. A made bed with a towel and a shower are all you need.")}[kind]
        ftitle = _v([f"Questions about erotic massage in {name}", f"Frequently asked questions about {name}", f"Good to know for {name}"], i)
    faq = [pool[0], special, pool[7]] + [pool[1 + (i + k * 2) % 6] for k in range(2)]
    seen, faq2 = set(), []
    for q in faq:
        if q[0] not in seen:
            seen.add(q[0]); faq2.append(q)
    fh, fs = faq_block(faq2, ftitle)
    more = (f'<section class="sec"><div class="wrap"><h2>{T("More locations", "Meer locaties")}</h2><ul class="chips"><li><a href="{P_("/")}">{T("Erotic massage Amsterdam", "Erotische massage Amsterdam")}</a></li>'
            + "".join(f'<li><a href="{city_url(x)}">{T("Erotic massage", "Erotische massage")} {E(x)}</a></li>' for x in near)
            + f'<li><a href="{P_("/other-cities/")}">{T("All locations", "Alle locaties")}</a></li><li><a href="{P_("/prices/")}">{T("Prices per location", "Prijzen per locatie")}</a></li></ul></div></section>')
    cta_t = _v([f"Boek uw erotische massage in {name} via de chat.", f"Klaar voor een massage in {name}? Stuur ons een bericht.", f"Vertel ons waar u bent in {name}, dan regelen wij de rest."] if nl
               else [f"Book your erotic massage in {name} in the chat.", f"Ready for a massage in {name}? Send us a message.", f"Tell us where you are in {name} and we arrange the rest."], i)
    return body + cta(cta_t) + fh + more, fs, lead
