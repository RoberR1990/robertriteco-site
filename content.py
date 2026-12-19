"""Alle teksten van robertriteco.nl, per taal. Een project toevoegen = één blok in PROJECTS.

Statussen (fase, van vroeg naar ver): exp | proto | build | test | prod
Per taal optioneel "status_note" (bijv. "zoekt borging"). Zonder "shot" krijgt een project een getekende plaat,
zonder "url" geen live-knop, zonder "code" geen codeknop.
Contactgegevens: vul CONTACT in; zolang ze leeg zijn toont de site een gele 'nog invullen'-regel.
"""

CONTACT = {
    "email": "",      # bijv. "robert@robertriteco.nl"
    "linkedin": "https://www.linkedin.com/in/rriteco/",   # volledige URL van je LinkedIn-profiel
}

SITE = {
    "domain": "https://robertriteco.nl",
    "github": "https://github.com/RoberR1990",
}

# ---------------------------------------------------------------- projecten

PROJECTS = [
    {
        "slug": "raadzoeker",
        "featured": True,
        "status": "prod",
        "url": "https://raadzoeker.nl",
        "shot": "raadzoeker.jpg", "shot_w": 1440, "shot_h": 810,
        "code": "https://github.com/RoberR1990/raadzoeker",
        "nl": {
            "name": "Raadzoeker",
            "shot_alt": "Startpagina van Raadzoeker met een citaat uit de laatste raadsvergadering en zoekbalk",
            "tagline": "Wat de Rotterdamse raad zegt, besluit en belooft, op één plek doorzoekbaar.",
            "card": "Zoek in alles wat de Rotterdamse gemeenteraad, de commissies en de wijkraden sinds 2018 zeiden en schreven.",
            "status_note": "zoekt borging",
            "facts": [
                ("Status", "In productie, op zoek naar borging"),
                ("Domein", "Lokale democratie, open raadsinformatie"),
                ("Data", "iBabs, ondertiteling van de raadsvideo's, Gemeenteblad, CBS, PDOK, RDW, Rekenkamer en Ombudsman"),
                ("Licentie", "EUPL-1.2 (open source)"),
                ("Gebouwd met", "Python, statische site op Cloudflare Pages, AI voor samenvattingen"),
            ],
            "sections": [
                ("Doel", [
                    "Raadsinformatie is openbaar, maar verspreid over vergaderstukken, notulen, video's en losse systemen. Raadzoeker brengt dat samen zodat je kunt zoeken op een onderwerp en meteen ziet wat er gezegd, besloten en beloofd is.",
                    "Je vindt per vergadering een korte en een uitgebreide samenvatting met letterlijke citaten en het videomoment. Per onderwerp, domein en gebied is er een eigen pagina, met open moties en toezeggingen en de plekken in de stad waar het speelt.",
                ]),
                ("Waarom", [
                    "Wie wil weten wat een raadslid ooit over parkeren zei of of een toezegging is nagekomen, moet nu in meerdere systemen zoeken. Dat drempelt voor inwoners, journalisten, ambtenaren en raadsleden zelf. Ik wilde laten zien hoeveel je met open data en AI-hulp in korte tijd kunt bouwen.",
                ]),
                ("Data", [
                    "Alles komt uit openbare bronnen: de iBabs-omgevingen van de gemeenteraad en de wijkraden, de openbare video en ondertiteling van de vergaderingen, officielebekendmakingen.nl, CBS, PDOK, RDW Open Data, Rekenkamer Rotterdam en de Ombudsman Rotterdam-Rijnmond.",
                    "Er zijn geen accounts en geen cookies. Namen van insprekers en bewoners worden niet getoond.",
                ]),
                ("Wat kun je ermee", [
                    "Zoek in debatten en stukken, volg een onderwerp en krijg een melding bij nieuws, bekijk wat er per wijk speelt, controleer of beloftes zijn nagekomen, of maak een briefing over een onderwerp.",
                    "AI-samenvattingen zijn als zodanig gelabeld. Elk citaat wordt mechanisch gecontroleerd op een letterlijke vondst in de bron. Dat vangt verzonnen citaten, maar een te ruime samenvatting van een echt citaat vangt het niet.",
                ]),
                ("Voor andere organisaties", [
                    "De bouwstenen zijn open: ophalen, uitlijnen van ondertiteling op sprekers, citaatcontrole en de opbouw van de dossiers. Voor een andere gemeente is aanpassing nodig, maar het ontwerp is bedoeld om hergebruikt te worden.",
                    "Voor griffies, raadsleden en afdelingen die beleid maken is het ook een voorbeeld van hoe je bestaande openbare informatie toegankelijk maakt zonder nieuwe systemen.",
                ]),
                ("Status en hoe verder", [
                    "De site draait en wordt elke nacht bijgewerkt. Het is een onofficieel hulpmiddel van mij, geen product van de gemeente of de griffie.",
                    "Technisch is het af genoeg om te gebruiken. De vraag is nu borging: wie beheert het, wie betaalt de rekenkracht en wie is aanspreekpunt als er iets misgaat. Zolang dat bij één persoon ligt, is het kwetsbaar.",
                    "Ideeën voor verder: dezelfde aanpak voor andere gemeenten via open raadsinformatie, landelijk debat uit de Tweede Kamer naast het lokale, en regionale besluiten van MRDH en Provinciale Staten.",
                ]),
            ],
            "stats": [("2018", "bestrijkt de periode vanaf"), ("3", "organen: raad, commissies, wijkraden"), ("0", "accounts of cookies nodig")],
        },
        "en": {
            "name": "Raadzoeker",
            "shot_alt": "Raadzoeker home page with a quote from the latest council meeting and a search bar",
            "tagline": "What the Rotterdam city council says, decides and promises, searchable in one place.",
            "card": "Search everything the Rotterdam city council, its committees and the district councils said and wrote since 2018.",
            "status_note": "seeking a permanent home",
            "facts": [
                ("Status", "In production, seeking a permanent home"),
                ("Field", "Local democracy, open council information"),
                ("Data", "iBabs, subtitles of the council videos, the municipal gazette, CBS, PDOK, RDW, the Court of Audit and the Ombudsman"),
                ("License", "EUPL-1.2 (open source)"),
                ("Built with", "Python, static site on Cloudflare Pages, AI for summaries"),
            ],
            "sections": [
                ("Purpose", [
                    "Council information is public, but spread over agendas, minutes, videos and separate systems. Raadzoeker brings it together so you can search a topic and see right away what was said, decided and promised.",
                    "Every meeting has a short and a long summary with verbatim quotes and the video moment. Each topic, domain and area has its own page, with open motions and commitments and the places in the city where it plays out.",
                ]),
                ("Why", [
                    "To find out what a council member once said about parking, or whether a commitment was kept, you currently search several systems. That is a barrier for residents, journalists, civil servants and council members alike. I also wanted to show how much you can build quickly with open data and AI assistance.",
                ]),
                ("Data", [
                    "Everything comes from public sources: the iBabs environments of the city council and the district councils, the public video and subtitles of the meetings, officielebekendmakingen.nl, CBS, PDOK, RDW Open Data, the Rotterdam Court of Audit and the Rotterdam-Rijnmond Ombudsman.",
                    "There are no accounts and no cookies. Names of residents who spoke in public are not shown.",
                ]),
                ("What you can do with it", [
                    "Search debates and documents, follow a topic and get notified, see what is going on per district, check whether promises were kept, or generate a briefing on a topic.",
                    "AI summaries are labelled as such. Every quote is mechanically checked for a verbatim match in the source. That catches invented quotes, but not an overly broad summary of a real quote.",
                ]),
                ("For other organisations", [
                    "The building blocks are open: fetching, aligning subtitles to speakers, quote checking and the build of the topic pages. Another municipality needs some adaptation, but the design is meant to be reused.",
                    "For clerks' offices, council members and policy teams it is also an example of making existing public information accessible without new systems.",
                ]),
                ("Status and next steps", [
                    "The site is running and updated every night. It is my own unofficial tool, not a product of the municipality or the council clerk.",
                    "Technically it is finished enough to use. The open question is a permanent home: who maintains it, who pays for the computing and who answers when something breaks. As long as that rests with one person, it is fragile.",
                    "Ideas for next: the same approach for other municipalities through open council information, national debate from the House of Representatives next to the local one, and regional decisions of MRDH and the provincial council.",
                ]),
            ],
            "stats": [("2018", "covers the period since"), ("3", "bodies: council, committees, district councils"), ("0", "accounts or cookies needed")],
        },
    },
    {
        "slug": "rechtsloods",
        "featured": False,
        "status": "prod",
        "url": "https://rechtsloods.nl",
        "shot": "rechtsloods.jpg", "shot_w": 1440, "shot_h": 810,
        "mark": "§",
        "nl": {
            "name": "Rechtsloods",
            "shot_alt": "Startpagina van Rechtsloods met zoekbalk en de keuze voor een vak",
            "status_note": "zoekt borging",
            "tagline": "Wat de rechter zegt over gemeentelijk werk, in gewoon Nederlands en met de zin uit de uitspraak erbij.",
            "card": "Gepubliceerde uitspraken over parkeren, handhaving, Woo, WOZ en meer, uitgelegd in gewone taal en te volgen per vak.",
            "facts": [
                ("Status", "In productie, op zoek naar borging"),
                ("Domein", "Bestuursrecht in de dagelijkse praktijk van een gemeente"),
                ("Data", "Gepubliceerde uitspraken op rechtspraak.nl en lokale regelgeving"),
                ("Omvang", "18 vakgebieden, bijna 35.000 uitspraken ingedeeld"),
                ("Meten", "Umami op een eigen server, zonder cookies"),
            ],
            "sections": [
                ("Doel", [
                    "Wie bij een gemeente werkt aan parkeren, handhaving, Woo-verzoeken of bezwaar, wil weten wat de rechter er de laatste tijd over zei. Rechtsloods maakt dat vindbaar in gewone taal: per uitspraak wat de rechter schreef, wat het betekent en waar het vandaan komt.",
                    "Elke uitleg staat naast de letterlijke zin uit de uitspraak, met het alineanummer en een link naar rechtspraak.nl. De uitspraak zelf is altijd leidend.",
                ]),
                ("Waarom", [
                    "Jurisprudentie is openbaar, maar niet toegankelijk. Een juridisch adviseur leest uitspraken anders dan een handhaver, een beleidsmedewerker of een parkeerbeheerder, terwijl die laatsten wel de gevolgen dragen. Ik wilde de afstand tussen de rechtszaal en de werkvloer kleiner maken, zonder te doen alsof een samenvatting een advies is.",
                ]),
                ("Data", [
                    "De bron zijn de gepubliceerde uitspraken op rechtspraak.nl. Elke uitspraak is ingedeeld op onderwerp en uitkomst. Waar een volledige uitleg staat, is die met AI gemaakt en gelabeld als AI, met citaten die terug te vinden zijn in de tekst.",
                    "Rechters publiceren maar een klein deel van hun beslissingen, ongeveer 5%. Rechtsloods is dus een snelle ingang, geen volledig beeld. Onderwerpen als sociaal domein en strafzaken komen pas online na akkoord van de domeineigenaar en de privacyfunctionaris.",
                ]),
                ("Wat kun je ermee", [
                    "Zoek in gewone taal, kies je vak en volg een onderwerp via Teams of RSS, zonder account. Bij een uitspraak zie je wat het kan betekenen voor jouw gemeente, als AI-suggestie gemarkeerd. Je kunt ook verordeningen naast die van andere gemeenten leggen.",
                    "Parkeren, omgevingsrecht, aansprakelijkheid openbare ruimte en subsidies zijn volledig uitgewerkt. De andere vakken groeien mee.",
                ]),
                ("Voor andere organisaties", [
                    "Rechtsloods is een open dienst. Elke gemeente kan het gebruiken zoals het is. De aanpak, uitspraken indelen en uitleggen met de bronzin ernaast, werkt ook voor andere overheden en uitvoeringsorganisaties die willen weten wat de rechter van hun werk vindt.",
                ]),
                ("Status en hoe verder", [
                    "De site draait en wordt elke werkdagnacht bijgewerkt. Het begon bij parkeren en beslaat nu 18 vakgebieden.",
                    "De volgende stap is borging: beheer, kosten en eigenaarschap zo beleggen dat het blijft werken als het geen experiment meer is.",
                ]),
            ],
            "stats": [],
        },
        "en": {
            "name": "Rechtsloods",
            "shot_alt": "Rechtsloods home page with a search bar and a choice of field",
            "status_note": "seeking a permanent home",
            "tagline": "What the courts say about municipal work, in plain Dutch and with the sentence from the ruling beside it.",
            "card": "Published rulings on parking, enforcement, freedom of information, property valuation and more, explained in plain language and followable per field.",
            "facts": [
                ("Status", "In production, seeking a permanent home"),
                ("Field", "Administrative law in everyday municipal practice"),
                ("Data", "Published rulings on rechtspraak.nl and local regulations"),
                ("Scale", "18 fields, almost 35,000 rulings classified"),
                ("Analytics", "Umami on its own server, no cookies"),
            ],
            "sections": [
                ("Purpose", [
                    "People in a municipality who work on parking, enforcement, freedom of information requests or objections want to know what the courts recently said about it. Rechtsloods makes that findable in plain language: per ruling what the judge wrote, what it means and where it comes from.",
                    "Every explanation sits next to the verbatim sentence from the ruling, with the paragraph number and a link to rechtspraak.nl. The ruling itself always prevails.",
                ]),
                ("Why", [
                    "Case law is public, but not accessible. A legal adviser reads rulings differently from an enforcement officer, a policy adviser or a parking manager, while the latter carry the consequences. I wanted to bring the courtroom and the work floor closer together, without pretending that a summary is legal advice.",
                ]),
                ("Data", [
                    "The source is the published rulings on rechtspraak.nl. Every ruling is classified by topic and outcome. Where a full explanation exists, it was made with AI and labelled as such, with quotes that can be found in the text.",
                    "Judges publish only a small share of their decisions, about 5%. Rechtsloods is a quick way in, not a complete picture. Topics such as the social domain and criminal cases only go online after approval by the domain owner and the privacy officer.",
                ]),
                ("What you can do with it", [
                    "Search in plain language, pick your field and follow a topic through Teams or RSS, without an account. For a ruling you see what it may mean for your municipality, marked as an AI suggestion. You can also compare bylaws with those of other municipalities.",
                    "Parking, planning law, liability for public space and subsidies are fully worked out. The other fields are growing.",
                ]),
                ("For other organisations", [
                    "Rechtsloods is an open service. Any municipality can use it as it is. The approach, classifying rulings and explaining them with the source sentence beside them, also works for other public bodies that want to know what the courts think of their work.",
                ]),
                ("Status and next steps", [
                    "The site is running and updated every weekday night. It started with parking and now covers 18 fields.",
                    "The next step is a permanent home: arranging maintenance, costs and ownership so it keeps working once it is no longer an experiment.",
                ]),
            ],
            "stats": [],
        },
    },
    {
        "slug": "aanbestedingsatlas",
        "featured": False,
        "status": "test",
        "url": "https://aanbestedingsatlas.nl",
        "shot": "aanbestedingsatlas.jpg", "shot_w": 1440, "shot_h": 810,
        "mark": "✓?",
        "nl": {
            "name": "Aanbestedingsatlas",
            "shot_alt": "Startpagina van de Aanbestedingsatlas met zoekbalk en een voorbeeldvergelijking van eisen",
            "status_note": "met collega’s",
            "tagline": "Zie wat andere gemeenten eisten, vóór je zelf aanbesteedt.",
            "card": "Openbare aanbestedingen van gemeenten uitgeplozen per onderwerp: alle eisen, gunningscriteria en vragen van leveranciers, met de bron erbij.",
            "facts": [
                ("Status", "Test en validatie met enkele collega’s"),
                ("Context", "Experiment bekostigd door afdeling Parkeren, Gemeente Rotterdam"),
                ("Domein", "Inkoop en aanbesteden bij gemeenten"),
                ("Data", "Open data van TenderNed en de openbare aanbestedingsstukken"),
                ("Omvang", "37 onderwerpen, bijna 300 aanbestedingen, ruim 116.000 eisen en 22.000 vragen van leveranciers (december 2026)"),
            ],
            "sections": [
                ("Doel", [
                    "Wie iets gaat aanbesteden, begint vaak bij nul, terwijl andere gemeenten hetzelfde al deden en hun stukken openbaar zijn. Alleen leest niemand duizenden pagina’s. De Aanbestedingsatlas doet dat wel: per onderwerp staan de eisen, gunningscriteria en vragen van leveranciers van meerdere gemeenten naast elkaar, in gewone taal en met de bron erbij.",
                ]),
                ("Waarom", [
                    "Rotterdam heeft veel experts in huis, maar ook hun tijd is kostbaar. Als je kunt zien hoe negen andere gemeenten hetzelfde onderdeel uitvroegen, sta je sterker als opdrachtgever. Voor kleinere gemeenten, met minder inkoopkennis in huis, scheelt dat nog meer.",
                    "Een voorbeeld uit het onderwerp scanauto: Zaanstad eiste 98% gelezen kentekens bij 50 km per uur, Veenendaal 95% bij een stilstaande auto. Dat soort verschillen zie je pas als je de stukken naast elkaar legt.",
                ]),
                ("Data", [
                    "De atlas bouwt op de open data van TenderNed, met duizenden aanbestedingen per jaar. Per onderwerp zijn 3 tot 26 dossiers uitgezocht. AI labelt elke eis per thema, en elke eis is terug te leiden naar het brondocument.",
                ]),
                ("Wat kun je ermee", [
                    "Per onderwerp is er een managementsamenvatting van vier pagina’s, een vergelijking met per rij een thema en per kolom een gemeente, een doorzoekbare lijst van alle eisen en vragen vanuit jouw vak, en een werkmap om eisen te kiezen voor je eigen bestek.",
                    "De kansenkalender schat wanneer contracten van gemeenten aflopen, zodat je gemeenten vindt die tegelijk met jou aanbesteden. Mis je een onderwerp, dan kun je het aanvragen.",
                ]),
                ("Voor andere organisaties", [
                    "Wat voor de scanauto werkte, is een blauwdruk. De onderwerpen lopen nu van handhaving en verkeerslichten tot leerlingenvervoer, afvalinzameling en de raadzaal. Elke gemeente, en elke inkoper bij een andere overheid, kan er direct mee aan de slag.",
                ]),
                ("Status en hoe verder", [
                    "De atlas zit in de test- en validatiefase. Enkele collega’s gebruiken hem bij echte aanbestedingen en vertellen wat klopt, wat ontbreekt en wat ze niet nodig hebben.",
                    "Het is uitdrukkelijk een experiment: we verkennen of dit echt een behoefte dekt. Als het antwoord nee is, is dat ook een uitkomst.",
                ]),
            ],
            "stats": [],
        },
        "en": {
            "name": "Aanbestedingsatlas",
            "shot_alt": "Aanbestedingsatlas home page with a search bar and an example comparison of requirements",
            "status_note": "with colleagues",
            "tagline": "See what other municipalities required, before you go to tender yourself.",
            "card": "Public tenders of Dutch municipalities analysed per topic: all requirements, award criteria and supplier questions, with the source alongside.",
            "facts": [
                ("Status", "Testing and validation with a few colleagues"),
                ("Context", "Experiment funded by the Parking department, city of Rotterdam"),
                ("Field", "Municipal procurement and tendering"),
                ("Data", "TenderNed open data and the public tender documents"),
                ("Scale", "37 topics, almost 300 tenders, over 116,000 requirements and 22,000 supplier questions (December 2026)"),
            ],
            "sections": [
                ("Purpose", [
                    "Whoever prepares a tender often starts from scratch, while other municipalities already did the same and their documents are public. Nobody reads thousands of pages, though. The Aanbestedingsatlas does: per topic it puts the requirements, award criteria and supplier questions of several municipalities side by side, in plain language and with the source.",
                ]),
                ("Why", [
                    "Rotterdam has many experts in house, but their time is valuable too. If you can see how nine other municipalities specified the same item, you are a stronger client. For smaller municipalities, with less procurement expertise, the gain is even bigger.",
                    "An example from the scan car topic: Zaanstad required 98% of number plates read at 50 km per hour, Veenendaal 95% with the car standing still. You only see differences like that when you put the documents side by side.",
                ]),
                ("Data", [
                    "The atlas builds on TenderNed open data, with thousands of tenders a year. Per topic 3 to 26 files were analysed. AI labels every requirement by theme, and every requirement can be traced back to the source document.",
                ]),
                ("What you can do with it", [
                    "Every topic has a four-page management summary, a comparison with a theme per row and a municipality per column, a searchable list of all requirements and questions from your own discipline, and a workbook for picking requirements for your own tender.",
                    "The opportunity calendar estimates when municipal contracts expire, so you can find municipalities tendering at the same time as you. Missing a topic? You can request it.",
                ]),
                ("For other organisations", [
                    "What worked for the scan car is a blueprint. The topics now range from enforcement and traffic lights to school transport, waste collection and the council chamber. Any municipality, and any buyer at another public body, can use it straight away.",
                ]),
                ("Status and next steps", [
                    "The atlas is in its testing and validation phase. A few colleagues use it on real tenders and tell us what is right, what is missing and what they do not need.",
                    "It is explicitly an experiment: we are exploring whether it meets a real need. If the answer is no, that is an outcome too.",
                ]),
            ],
            "stats": [],
        },
    },
    {
        "slug": "doorzicht",
        "featured": False,
        "status": "exp",
        "url": "https://roberr1990.github.io/doorzicht/",
        "shot": "doorzicht.jpg", "shot_w": 820, "shot_h": 640,
        "code": "https://github.com/RoberR1990/doorzicht",
        "nl": {
            "name": "Doorzicht",
            "shot_alt": "3D-model van een fictieve parkeergarage met lagen, auto’s en meldingen",
            "tagline": "Zie wat verstopt zit: versnipperde informatie over een parkeergarage op één visuele plek, in 3D.",
            "card": "Een 3D-model van een fictieve parkeergarage waar droge, verspreide informatie samenkomt en bespreekbaar wordt.",
            "status_note": "geen vervolg",
            "facts": [
                ("Status", "Experiment, afgerond zonder vervolg"),
                ("Domein", "Assetbeheer, datagedreven werken"),
                ("Data", "Fictieve data en open data. De garage ‘Toppert’ en alle cijfers zijn verzonnen"),
                ("Gebouwd met", "Three.js, één statische pagina"),
            ],
            "sections": [
                ("Doel", [
                    "Informatie over een parkeergarage zit in tabellen, rapporten en systemen van verschillende afdelingen. Doorzicht zet die samen in een 3D-model, zodat je kunt rondkijken en een gesprek kunt voeren over wat je ziet in plaats van over losse cijfers.",
                ]),
                ("Waarom", [
                    "Veel waardevolle vragen vallen tussen de systemen: wat zegt de bezetting, wat zegt het onderhoud, wat zeggen de klachten, en hoe hangt dat samen? Een gezamenlijk beeld maakt het gesprek tussen rollen makkelijker. Het is een manier om te ontdekken welke vragen echt de moeite waard zijn voordat je iets groots bouwt.",
                ]),
                ("Data", [
                    "Alles is fictief of open data. Er is geen echte garage en er zijn geen echte gegevens van burgers of bedrijven gebruikt.",
                ]),
                ("Wat kun je ermee", [
                    "Je kunt een rondleiding volgen per rol en zien welke informatie voor jouw functie telt. De demo is bedoeld voor sessies waarin collega’s samen kijken en zeggen wat ze missen of juist niet nodig hebben.",
                ]),
                ("Voor andere organisaties", [
                    "Elke organisatie met verspreide informatie over een fysieke plek, zoals een gebouw, een kade of een wijk, kan hetzelfde idee gebruiken. De roadmap beschrijft hoe je van een experiment naar een gewogen besluit komt.",
                ]),
                ("Status en hoe verder", [
                    "Dit was een uitprobeersel en het krijgt geen vervolg. Dat is ook een uitkomst: de demo deed wat hij moest doen, namelijk laten zien hoe een gedeeld beeld het gesprek tussen rollen op gang brengt.",
                    "Wat blijft is de werkwijze. De roadmap beschrijft een trechter in plaats van een rechte lijn: eerst een demo, dan use cases ophalen en scoren, per use case een databron-check en een korte privacy- en beveiligingsscreening, en pas daarna een architectuurtoets, een businesscase en een go/no-go. Die trechter gebruik ik nu ook voor andere ideeën.",
                ]),
            ],
            "stats": [],
        },
        "en": {
            "name": "Doorzicht",
            "shot_alt": "3D model of a fictional parking garage with levels, cars and alerts",
            "tagline": "See what is hidden: scattered information about a parking garage in one visual place, in 3D.",
            "card": "A 3D model of a fictional parking garage where dry, scattered information comes together and becomes something to talk about.",
            "status_note": "no follow-up",
            "facts": [
                ("Status", "Experiment, closed without follow-up"),
                ("Field", "Asset management, data-driven work"),
                ("Data", "Fictional and open data. The garage ‘Toppert’ and all figures are made up"),
                ("Built with", "Three.js, a single static page"),
            ],
            "sections": [
                ("Purpose", [
                    "Information about a parking garage sits in tables, reports and systems of different departments. Doorzicht puts it together in a 3D model, so you can look around and talk about what you see instead of about separate numbers.",
                ]),
                ("Why", [
                    "Many valuable questions fall between systems: what does occupancy say, what does maintenance say, what do complaints say, and how do they connect? A shared picture makes the conversation between roles easier. It is a way to discover which questions are worth pursuing before building anything big.",
                ]),
                ("Data", [
                    "Everything is fictional or open data. There is no real garage and no real data on citizens or companies was used.",
                ]),
                ("What you can do with it", [
                    "You can follow a tour per role and see which information matters for your job. The demo is meant for sessions where colleagues look together and say what they miss or do not need.",
                ]),
                ("For other organisations", [
                    "Any organisation with scattered information about a physical place, such as a building, a quay or a district, can use the same idea. The roadmap describes how to get from an experiment to a considered decision.",
                ]),
                ("Status and next steps", [
                    "This was a try-out and it will not get a follow-up. That is an outcome too: the demo did what it had to do, which was to show how a shared picture gets the conversation between roles going.",
                    "What remains is the way of working. The roadmap describes a funnel rather than a straight line: first a demo, then collecting and scoring use cases, a data source check and a short privacy and security screening per use case, and only then an architecture review, a business case and a go/no-go. I now use that funnel for other ideas as well.",
                ]),
            ],
            "stats": [],
        },
    },
    {
        "slug": "bordenschouw",
        "featured": False,
        "status": "proto",
        "url": "https://roberr1990.github.io/bordenschouw/",
        "shot": "bordenschouw.jpg", "shot_w": 1440, "shot_h": 810,
        "code": "https://github.com/RoberR1990/bordenschouw",
        "nl": {
            "name": "Bordenschouw",
            "shot_alt": "Kaart van Rotterdam met voorbeeldborden als gekleurde punten",
            "tagline": "Alle verkeersborden in kaart: foto maken, AI laat het bord lezen, jij controleert.",
            "card": "Een prototype om verkeersborden vast te leggen vanaf een foto of tijdens een wandeling, met kaart, dashboard en export.",
            "facts": [
                ("Status", "Prototype, alleen met testfoto’s"),
                ("Domein", "Beheer openbare ruimte, verkeersborden"),
                ("Data", "172 RVV-bordtekeningen als referentie. De 70 borden in de demo zijn voorbeelden"),
                ("Gebouwd met", "Eén statische pagina, Google Gemini met eigen sleutel voor herkenning"),
            ],
            "sections": [
                ("Doel", [
                    "Een bord schouwen betekent: welk bord staat waar, in welke staat en met welke tekst. Bordenschouw maakt dat vastleggen snel. Je maakt een foto, snijdt het bord uit, de AI stelt bordsoort, staat, tekst, tarief en tijden voor, en jij bevestigt.",
                    "Plek en richting komen uit live GPS en kompas tijdens een ronde, of uit de foto zelf. Er is ook een loopmodus waarin de app zelf foto’s maakt terwijl je loopt.",
                ]),
                ("Waarom", [
                    "Een actueel overzicht van borden is lastig te krijgen en kost veel handwerk. Ik wilde onderzoeken hoever je komt met een telefoon, een foto en AI-herkenning, en waar een mens nog nodig blijft.",
                ]),
                ("Data", [
                    "De app kent 172 RVV-bordtekeningen als referentie. De borden op de kaart en het dashboard zijn voorbeelddata. Foto’s blijven op je toestel. Alleen de uitsnede van het bord gaat naar de AI, en de app waarschuwt als er mensen of kentekens in beeld lijken te staan.",
                ]),
                ("Wat kun je ermee", [
                    "Borden vastleggen, ze op een kaart zien, een dashboard met de staat per bordsoort en per gebied, en een export als CSV of GeoJSON. Signalen, zoals een bord dat beplakt of verbleekt is, vallen meteen op.",
                ]),
                ("Voor andere organisaties", [
                    "Dezelfde aanpak past bij elke organisatie die dingen in de openbare ruimte moet inventariseren of controleren, zoals borden, meubilair of markeringen. De export maakt het mogelijk om het resultaat in bestaande systemen te laden.",
                ]),
                ("Status en hoe verder", [
                    "Dit is een prototype. Gebruik het voorlopig alleen met testfoto’s. De gebieden op de kaart zijn schematisch, niet officieel.",
                    "Voor verder gebruik zijn nodig: een toets op privacy en beveiliging, een keuze voor een AI-dienst die past bij de afspraken van de organisatie, en een koppeling met de bestaande bordenregistratie.",
                ]),
            ],
            "stats": [],
        },
        "en": {
            "name": "Bordenschouw",
            "shot_alt": "Map of Rotterdam with example signs as coloured points",
            "tagline": "Map every traffic sign: take a photo, AI reads the sign, you check it.",
            "card": "A prototype for capturing traffic signs from a photo or during a walk, with map, dashboard and export.",
            "facts": [
                ("Status", "Prototype, test photos only"),
                ("Field", "Public space management, traffic signs"),
                ("Data", "172 Dutch traffic sign drawings as reference. The 70 signs in the demo are examples"),
                ("Built with", "A single static page, Google Gemini with your own key for recognition"),
            ],
            "sections": [
                ("Purpose", [
                    "Inspecting a sign means recording which sign is where, in what condition and with what text. Bordenschouw makes that quick. You take a photo, crop the sign, the AI proposes the sign type, condition, text, rate and hours, and you confirm.",
                    "Location and direction come from live GPS and compass during a round, or from the photo itself. There is also a walking mode in which the app takes photos by itself while you walk.",
                ]),
                ("Why", [
                    "An up-to-date overview of signs is hard to get and takes a lot of manual work. I wanted to find out how far you get with a phone, a photo and AI recognition, and where a human is still needed.",
                ]),
                ("Data", [
                    "The app knows 172 Dutch traffic sign drawings as reference. The signs on the map and dashboard are example data. Photos stay on your device. Only the crop of the sign goes to the AI, and the app warns when people or number plates seem to be in view.",
                ]),
                ("What you can do with it", [
                    "Capture signs, see them on a map, view a dashboard with condition per sign type and per area, and export as CSV or GeoJSON. Signals, such as a sign that is plastered over or faded, stand out right away.",
                ]),
                ("For other organisations", [
                    "The same approach suits any organisation that has to inventory or inspect things in public space, such as signs, street furniture or markings. The export makes it possible to load the result into existing systems.",
                ]),
                ("Status and next steps", [
                    "This is a prototype. For now use it only with test photos. The areas on the map are schematic, not official.",
                    "Further use needs a privacy and security review, a choice of AI service that fits the organisation’s rules, and a link with the existing sign register.",
                ]),
            ],
            "stats": [],
        },
    },
]


# ---------------------------------------------------------------- gedachten

ARTICLES = [
    {
        "slug": "ai-laten-controleren",
        "date": "2026-10-17",
        "nl": {
            "title": "AI laten controleren door AI werkt niet. Een script wel.",
            "date_label": "17 oktober 2026",
            "summary": "Wat er misging toen AI-samenvattingen in Raadzoeker door een tweede model werden gecontroleerd, en wat wel werkte.",
            "body": [
                ("h", "Wat ik bouwde"),
                ("p", "Raadzoeker maakt samenvattingen van wat de Rotterdamse gemeenteraad bespreekt. Die samenvattingen schrijft een AI, op basis van de uitgeschreven debatten. Dat is precies het werk waar AI goed in lijkt: veel tekst lezen en er iets leesbaars van maken. Het is ook werk waar fouten ernstig zijn. Een samenvatting die een raadslid iets laat zeggen wat niet is gezegd, doet schade."),
                ("h", "Wat er misging"),
                ("p", "Mijn eerste versie liet een lichter model samenvattingen maken zonder dat het iets hoefde te bewijzen. Daarin stonden namen die uit voorbeeldbestanden waren overgenomen en partijclichés die nergens uit het debat kwamen. Bij een ander thema schreef het model uitspraken van een wethouder toe aan een fractie."),
                ("p", "Mijn tweede idee was logisch: laat een tweede model het werk nakijken. Dat bleek niet te werken. De controleur keurde vrijwel alles goed, ook samenvattingen met deels verzonnen citaten. Een model dat de tekst plausibel vindt, vindt de controle ook plausibel."),
                ("h", "Wat wel werkte"),
                ("p", "Elke bewering in een samenvatting moet nu vergezeld gaan van een letterlijk citaat uit de bron. Een script controleert vervolgens woord voor woord of dat citaat echt in het debat staat. Staat het er niet, dan verdwijnt de bewering uit de samenvatting. Bij uitspraken die aan een fractie worden toegeschreven, controleert het script ook of het citaat uit een fragment van die fractie komt."),
                ("p", "Het script heeft geen mening en laat zich niet overtuigen. Daardoor is het het enige stuk in de keten dat ik echt kan vertrouwen."),
                ("h", "Wat het niet vangt"),
                ("p", "De controle vangt verzonnen citaten. Ze vangt niet een samenvatting die een echt citaat te ruim uitlegt. Ook de automatische ondertiteling kan een verkeerde spreker noemen, en daar ziet het script niets van. Daarom staat elke samenvatting als AI gelabeld op de site en is de bron altijd één klik verder."),
                ("h", "Wat ik hieruit meeneem"),
                ("ul", [
                    "Vraag een AI niet om een oordeel, maar om bewijs in een vorm die een machine kan toetsen, zoals een letterlijk citaat of een bronverwijzing.",
                    "Laat een eenvoudig script dat bewijs controleren in plaats van een tweede model.",
                    "Zeg er eerlijk bij wat er niet gecontroleerd is. Dat vergroot het vertrouwen eerder dan dat het het afbreekt.",
                ]),
                ("p", "Dit geldt ver buiten raadsdebatten. Overal waar een organisatie AI inzet om samen te vatten, te classificeren of te beantwoorden, is de vraag niet of het model goed genoeg is. De vraag is hoe je aantoont dat het resultaat klopt."),
            ],
        },
        "en": {
            "title": "Having AI check AI does not work. A script does.",
            "date_label": "17 October 2026",
            "summary": "What went wrong when AI summaries in Raadzoeker were checked by a second model, and what worked instead.",
            "body": [
                ("h", "What I built"),
                ("p", "Raadzoeker writes summaries of what the Rotterdam city council discusses. An AI writes them, based on the transcribed debates. That is exactly the kind of work AI seems good at: reading a lot of text and turning it into something readable. It is also work where mistakes are serious. A summary that has a council member say something that was not said does harm."),
                ("h", "What went wrong"),
                ("p", "My first version let a lighter model write summaries without having to prove anything. They contained names carried over from example files and party clichés that came from nowhere in the debate. For another topic, the model attributed statements by an alderman to a party group."),
                ("p", "My second idea seemed logical: have a second model check the work. That did not work. The checker approved almost everything, including summaries with partly invented quotes. A model that finds the text plausible also finds the check plausible."),
                ("h", "What worked"),
                ("p", "Every claim in a summary now has to come with a verbatim quote from the source. A script then checks word for word whether that quote really appears in the debate. If it does not, the claim is removed from the summary. For statements attributed to a party group, the script also checks that the quote comes from a fragment by that group."),
                ("p", "The script has no opinion and cannot be talked round. That makes it the one part of the chain I can really trust."),
                ("h", "What it does not catch"),
                ("p", "The check catches invented quotes. It does not catch a summary that stretches a real quote too far. Automatic subtitles can also name the wrong speaker, and the script sees nothing of that. That is why every summary is labelled as AI on the site and the source is always one click away."),
                ("h", "What I take from this"),
                ("ul", [
                    "Do not ask an AI for a judgement, ask it for evidence in a form a machine can test, such as a verbatim quote or a source reference.",
                    "Let a simple script check that evidence instead of a second model.",
                    "Say honestly what has not been checked. That builds trust rather than breaking it.",
                ]),
                ("p", "This applies far beyond council debates. Wherever an organisation uses AI to summarise, classify or answer, the question is not whether the model is good enough. The question is how you show that the result is right."),
            ],
        },
    },
]

# ---------------------------------------------------------------- pagina's

UI = {
    "nl": {
        "lang": "nl",
        "title_home": "Robert Riteco",
        "desc_home": "Robert Riteco bouwt met AI tools voor de publieke zaak, deelt wat werkt en zoekt mensen om mee samen te werken.",
        "nav": {"projects": "Projecten", "collab": "Samenwerken", "thoughts": "Gedachten"},
        "paths": {"projects": "/projecten/", "collab": "/samenwerken/", "thoughts": "/gedachten/", "home": "/"},
        "other_lang": "EN",
        "hero_h1": "Data en AI, samengebracht in slimme tools die werken.",
        "hero_lead": "Ik ben Robert Riteco en werk op de kruising van data en AI. Ik bouw tools die echt bruikbaar zijn, zoals Raadzoeker, en deel wat ik daarvan leer. Wil je iets uitproberen, hergebruiken of samen bouwen? Laat het me weten.",
        "hero_btn1": "Bekijk de projecten",
        "hero_btn2": "Samenwerken",
        "vibe_note": "Ik bouw met AI-hulp (vibecoding): software maken door in gewone taal samen te werken met een AI.",
        "venn_alt": "Twee elkaar overlappende cirkels: data en AI. Waar ze overlappen staan tools.",
        "venn_data": "Data", "venn_ai": "AI", "venn_tools": "Tools",
        "featured": "Uitgelicht",
        "view_project": "Bekijk het project",
        "open_live": "Open Raadzoeker",
        "more_projects": "Meer projecten",
        "all_projects": "Alle projecten",
        "about_h": "Over mij",
        "about": [
            "Ik ben productmanager data bij de gemeente Rotterdam. Mijn werk en mijn eigen projecten draaien om dezelfde vraag: hoe maak je data en AI praktisch bruikbaar? Ik bouw zelf, probeer uit met echte open data en deel wat wel en niet werkt.",
            "Wat ik hier deel is mijn eigen werk en mijn eigen kijk. Niets hiervan is een standpunt of product van mijn werkgever, tenzij dat er uitdrukkelijk bij staat.",
        ],
        "collab_h": "Samenwerken",
        "collab_teaser": "Ik zoek geen opdrachten maar mensen om mee te bouwen, te leren en te delen. Een idee uitproberen, een project van mij hergebruiken of gewoon ervaringen uitwisselen over AI in het werk.",
        "collab_link": "Hoe ik graag samenwerk",
        "thoughts_h": "Gedachten",
        "thoughts_teaser": "Korte stukken over hoe AI werk en samenleving verandert, vanuit wat ik zelf bouw en meemaak.",
        "thoughts_link": "Lees verder",
        "projects_h": "Projecten",
        "projects_intro": "Van uitprobeersel tot dienst in productie. Elk project heeft dezelfde opbouw: doel, waarom, data, wat je ermee kunt, wat het voor andere organisaties kan betekenen en waar het staat.",
        "status": "Status",
        "exp": "Experiment", "proto": "Prototype", "build": "In opbouw", "test": "Test en validatie", "prod": "In productie",
        "phase_h": "Waar staat elk project?",
        "phases": [("exp", "Experiment", "Uitproberen of een idee iets oplevert. Mag stoppen."),
                   ("build", "Opbouw", "Het idee houdt stand, er wordt aan gebouwd."),
                   ("test", "Test", "Collega’s gebruiken het en valideren het."),
                   ("prod", "Productie", "Het draait en wordt gebruikt. Daarna: borging.")],
        "open_site": "Open het project",
        "open_code": "Bekijk de code",
        "back": "Alle projecten",
        "facts_h": "In het kort",
        "collab_page_h": "Samenwerken",
        "collab_page_lead": "Ik ben op zoek naar mensen om dingen mee te bouwen, uit te proberen en van te leren. Het hoeft niet betaald te zijn en het hoeft niet groot.",
        "collab_list_h": "Waar ik zin in heb",
        "collab_items": [
            ("Een idee samen uitproberen.", "Heb je een probleem of een idee in je werk waar open data of AI mogelijk iets mee kan? Dan bouwen we in een paar dagen een eerste versie en kijken we wat er echt in zit."),
            ("Een project van mij hergebruiken.", "Raadzoeker is open source. Wil je dezelfde aanpak voor een andere gemeente, griffie of organisatie proberen? Ik denk graag mee en help je op weg."),
            ("Ervaringen uitwisselen.", "Werk je met AI in een gemeente of andere overheidsorganisatie en loop je tegen vragen aan over privacy, inkoop of beheer? Ik leer graag van jouw ervaring en deel de mijne."),
            ("Feedback op mijn werk.", "Zie je iets wat niet klopt of beter kan in een van mijn projecten? Dat helpt me meer dan een compliment."),
        ],
        "collab_how_h": "Hoe neem je contact op",
        "collab_how": "Stuur een kort bericht met drie zinnen: wie je bent, waar je mee bezig bent en wat je denkt dat we samen kunnen doen. Ik reageer meestal binnen een paar dagen.",
        "contact_email": "E-mail",
        "contact_linkedin": "LinkedIn",
        "contact_todo": "Contactgegevens nog invullen in content.py",
        "thoughts_page_h": "Gedachten",
        "thoughts_page_lead": "Hier komen korte stukken over hoe AI het werk en de samenleving verandert, vanuit wat ik zelf bouw en meemaak.",
        "thoughts_empty": "Het eerste stuk is in de maak. Wil je een melding als het er staat? Volg me op LinkedIn.",
        "read_more": "Lees het stuk", "back_thoughts": "Alle gedachten", "thoughts_more_h": "Waar ik nog over wil schrijven",
        "thoughts_topics_h": "Waar ik over wil schrijven",
        "thoughts_topics": [
            "Wat vibecoding betekent voor wie nooit programmeur was",
            "Wat overheden kunnen leren van wat één persoon in een paar weken bouwt",
            "Hoe je open data echt bruikbaar maakt",
        ],
        "footer_made": "Gemaakt door Robert Riteco, met hulp van AI.",
        "footer_unofficial": "Eigen werk en eigen mening, geen standpunt van mijn werkgever.",
        "footer_code": "Broncode van deze site",
        "skip": "Naar de inhoud",
    },
    "en": {
        "lang": "en",
        "title_home": "Robert Riteco",
        "desc_home": "Robert Riteco builds tools for the public good with AI, shares what works and looks for people to collaborate with.",
        "nav": {"projects": "Projects", "collab": "Collaborate", "thoughts": "Thoughts"},
        "paths": {"projects": "/en/projects/", "collab": "/en/collaborate/", "thoughts": "/en/thoughts/", "home": "/en/"},
        "other_lang": "NL",
        "hero_h1": "Data and AI, brought together in smart tools that work.",
        "hero_lead": "I am Robert Riteco and I work at the crossing of data and AI. I build tools that are genuinely useful, like Raadzoeker, and share what I learn. Want to try something out, reuse it or build it together? Get in touch.",
        "hero_btn1": "See the projects",
        "hero_btn2": "Collaborate",
        "vibe_note": "I build with AI assistance (vibe coding): making software by working with an AI in plain language.",
        "venn_alt": "Two overlapping circles: data and AI. Where they overlap are tools.",
        "venn_data": "Data", "venn_ai": "AI", "venn_tools": "Tools",
        "featured": "Featured",
        "view_project": "View the project",
        "open_live": "Open Raadzoeker",
        "more_projects": "More projects",
        "all_projects": "All projects",
        "about_h": "About me",
        "about": [
            "I am a data product manager at the city of Rotterdam. My work and my own projects revolve around the same question: how do you make data and AI practically useful? I build myself, try things out with real open data and share what does and does not work.",
            "What I share here is my own work and my own view. None of it is a position or product of my employer unless it explicitly says so.",
        ],
        "collab_h": "Collaborate",
        "collab_teaser": "I am not looking for assignments but for people to build, learn and share with. Trying out an idea, reusing one of my projects or just exchanging experiences with AI at work.",
        "collab_link": "How I like to collaborate",
        "thoughts_h": "Thoughts",
        "thoughts_teaser": "Short pieces on how AI changes work and society, based on what I build and experience myself.",
        "thoughts_link": "Read more",
        "projects_h": "Projects",
        "projects_intro": "From try-out to service in production. Every project has the same structure: purpose, why, data, what you can do with it, what it can mean for other organisations and where it stands.",
        "status": "Status",
        "exp": "Experiment", "proto": "Prototype", "build": "In development", "test": "Testing", "prod": "In production",
        "phase_h": "Where is each project?",
        "phases": [("exp", "Experiment", "Trying whether an idea delivers anything. Allowed to stop."),
                   ("build", "Build", "The idea holds up and is being built."),
                   ("test", "Test", "Colleagues use it and validate it."),
                   ("prod", "Production", "It runs and is used. Next: a permanent home.")],
        "open_site": "Open the project",
        "open_code": "View the code",
        "back": "All projects",
        "facts_h": "At a glance",
        "collab_page_h": "Collaborate",
        "collab_page_lead": "I am looking for people to build things with, try things with and learn from. It does not have to be paid and it does not have to be big.",
        "collab_list_h": "What I would enjoy",
        "collab_items": [
            ("Trying out an idea together.", "Do you have a problem or an idea at work where open data or AI might help? We build a first version in a few days and see what is really in it."),
            ("Reusing one of my projects.", "Raadzoeker is open source. Want to try the same approach for another municipality, clerk's office or organisation? I am happy to think along and help you get started."),
            ("Exchanging experiences.", "Do you work with AI in a municipality or another public organisation and run into questions about privacy, procurement or maintenance? I like to learn from your experience and share mine."),
            ("Feedback on my work.", "Do you see something wrong or something that could be better in one of my projects? That helps me more than a compliment."),
        ],
        "collab_how_h": "How to get in touch",
        "collab_how": "Send a short message of three sentences: who you are, what you are working on and what you think we could do together. I usually reply within a few days.",
        "contact_email": "Email",
        "contact_linkedin": "LinkedIn",
        "contact_todo": "Fill in contact details in content.py",
        "thoughts_page_h": "Thoughts",
        "thoughts_page_lead": "Short pieces on how AI changes work and society, based on what I build and experience myself.",
        "thoughts_empty": "The first piece is in the making. Want a heads-up when it is out? Follow me on LinkedIn.",
        "read_more": "Read the piece", "back_thoughts": "All thoughts", "thoughts_more_h": "What I still want to write about",
        "thoughts_topics_h": "What I want to write about",
        "thoughts_topics": [
            "What vibe coding means for people who were never programmers",
            "What governments can learn from what one person builds in a few weeks",
            "How to make open data truly usable",
        ],
        "footer_made": "Made by Robert Riteco, with the help of AI.",
        "footer_unofficial": "My own work and opinion, not a position of my employer.",
        "footer_code": "Source code of this site",
        "skip": "Skip to content",
    },
}
