import json

# Read the current file
with open('english_polish_1000_words.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    pairs = data['english_polish_1000']

# Create comprehensive dictionaries for German, Italian, and Spanish translations
german_translations = {
    # Pronouns
    "I": "ich", "you": "du", "he": "er", "she": "sie", "it": "es", 
    "we": "wir", "they": "sie", "me": "mich", "him": "ihn", "her": "sie",
    "us": "uns", "them": "sie", "my": "mein", "your": "dein", "his": "sein",
    "her": "ihr", "its": "sein", "our": "unser", "their": "ihr",
    "this": "dieser", "that": "jener", "these": "diese", "those": "jene",
    "what": "was", "which": "welcher", "who": "wer", "whom": "wen",
    
    # Be verb
    "be": "sein", "am": "bin", "is": "ist", "are": "seid",
    "was": "war", "were": "wart", "been": "gewesen", "being": "seiend",
    "have": "haben", "has": "hat", "had": "hatte", "having": "habend",
    "do": "tun", "does": "tut", "did": "tat", "doing": "tuend",
    "go": "gehen", "goes": "geht", "went": "ging", "going": "gehend",
    "make": "machen", "makes": "macht", "made": "machte", "making": "machend",
    "get": "bekommen", "gets": "bekommt", "got": "bekam", "getting": "bekommend",
    "say": "sagen", "says": "sagt", "said": "sagte", "saying": "sagend",
    "come": "kommen", "comes": "kommt", "came": "kam", "coming": "kommend",
    "see": "sehen", "sees": "sieht", "saw": "sah", "seeing": "sehend",
    "know": "kennen", "knows": "kennt", "knew": "kannte", "knowing": "kennend",
    "think": "denken", "thinks": "denkt", "thought": "dachte", "thinking": "denkend",
    "take": "nehmen", "takes": "nimmt", "took": "nahm", "taking": "nehmend",
    "want": "wollen", "wants": "will", "wanted": "wollte", "wanting": "wollend",
    "give": "geben", "gives": "gibt", "gave": "gab", "giving": "gebend",
    "use": "benutzen", "uses": "benutzt", "used": "benutzte", "using": "benutzend",
    "find": "finden", "finds": "findet", "found": "fand", "finding": "findend",
    "tell": "sagen", "tells": "sagt", "told": "sagte", "telling": "sagend",
    "ask": "fragen", "asks": "fragt", "asked": "fragte", "asking": "fragend",
    "work": "arbeiten", "works": "arbeitet", "worked": "arbeitete", "working": "arbeitend",
    "call": "rufen", "calls": "ruft", "called": "rief", "calling": "rufend",
    "try": "versuchen", "tries": "versucht", "tried": "versuchte", "trying": "versuchend",
    "feel": "fühlen", "feels": "fühlt", "felt": "fühlte", "feeling": "fühlend",
    "become": "werden", "becomes": "wird", "became": "wurde", "becoming": "werdend",
    "leave": "verlassen", "leaves": "verlässt", "left": "verließ", "leaving": "verlassend",
    "put": "legen", "puts": "legt", "putting": "legend",
    "mean": "bedeuten", "means": "bedeutet", "meant": "bedeutete", "meaning": "bedeutend",
    "keep": "behalten", "keeps": "behält", "kept": "behielt", "keeping": "behaltend",
    "let": "lassen", "lets": "lässt", "letting": "lassend",
    "begin": "beginnen", "begins": "beginnt", "began": "begann", "beginning": "beginnend",
    "seem": "scheinen", "seems": "scheint", "seemed": "schien", "seeming": "scheinend",
    "help": "helfen", "helps": "hilft", "helped": "half", "helping": "helfend",
    "talk": "sprechen", "talks": "spricht", "talked": "sprach", "talking": "sprechend",
    "turn": "drehen", "turns": "dreht", "turned": "drehte", "turning": "drehend",
    "start": "starten", "starts": "startet", "started": "startete", "starting": "startend",
    "show": "zeigen", "shows": "zeigt", "showed": "zeigte", "showing": "zeigend",
    "hear": "hören", "hears": "hört", "heard": "hörte", "hearing": "hörend",
    "play": "spielen", "plays": "spielt", "played": "spielte", "playing": "spielend",
    "run": "laufen", "runs": "läuft", "ran": "lief", "running": "laufend",
    "move": "bewegen", "moves": "bewegt", "moved": "bewegte", "moving": "bewegend",
    "like": "mögen", "likes": "mag", "liked": "mochte", "liking": "magend",
    "live": "leben", "lives": "lebt", "lived": "lebte", "living": "lebend",
    "believe": "glauben", "believes": "glaubt", "believed": "glaubte", "believing": "glaubend",
    "hold": "halten", "holds": "hält", "held": "hielt", "holding": "haltend",
    "bring": "bringen", "brings": "bringt", "brought": "brachte", "bringing": "bringend",
    "happen": "passieren", "happens": "passiert", "happened": "passierte", "happening": "passierend",
    "write": "schreiben", "writes": "schreibt", "wrote": "schrieb", "writing": "schreibend",
    "provide": "liefern", "provides": "liefert", "provided": "lieferte", "providing": "liefernd",
    "sit": "sitzen", "sits": "sitzt", "sat": "saß", "sitting": "sitzend",
    "stand": "stehen", "stands": "steht", "stood": "stand", "standing": "stehend",
    "lose": "verlieren", "loses": "verliert", "lost": "verlor", "losing": "verlierend",
    "pay": "zahlen", "pays": "zahlt", "paid": "zahlte", "paying": "zahlend",
    "meet": "treffen", "meets": "trifft", "met": "traf", "meeting": "treffend",
    "include": "einschließen", "includes": "schließt ein", "included": "eingeschlossen", "including": "einschließend",
    "continue": "fortsetzen", "continues": "setzt fort", "continued": "setzte fort", "continuing": "fortsetzend",
    "set": "setzen", "sets": "setzt", "setting": "setzend",
    "learn": "lernen", "learns": "lernt", "learned": "lernte", "learning": "lernend",
    "change": "ändern", "changes": "ändert", "changed": "änderte", "changing": "ändernd",
    "lead": "führen", "leads": "führt", "led": "führte", "leading": "führend",
    "understand": "verstehen", "understands": "versteht", "understood": "verstand", "understanding": "verstehend",
    "watch": "beobachten", "watches": "beobachtet", "watched": "beobachtete", "watching": "beobachtend",
    "follow": "folgen", "follows": "folgt", "followed": "folgte", "following": "folgend",
    "stop": "stoppen", "stops": "stoppt", "stopped": "stoppte", "stopping": "stoppend",
    "create": "schaffen", "creates": "schafft", "created": "schuf", "creating": "schaffend",
    "speak": "sprechen", "speaks": "spricht", "spoke": "sprach", "speaking": "sprechend",
    "read": "lesen", "reads": "liest", "reading": "lesend",
    "allow": "erlauben", "allows": "erlaubt", "allowed": "erlaubte", "allowing": "erlaubend",
    "add": "hinzufügen", "adds": "fügt hinzu", "added": "fügte hinzu", "adding": "hinzufügend",
    "spend": "ausgeben", "spends": "gibt aus", "spent": "gab aus", "spending": "ausgebend",
    "grow": "wachsen", "grows": "wächst", "grew": "wuchs", "growing": "wachsend",
    "open": "öffnen", "opens": "öffnet", "opened": "öffnete", "opening": "öffnend",
    "walk": "gehen", "walks": "geht", "walked": "ging", "walking": "gehend",
    "win": "gewinnen", "wins": "gewinnt", "won": "gewann", "winning": "gewinnend",
    "offer": "anbieten", "offers": "bietet an", "offered": "bot an", "offering": "anbietend",
    "remember": "erinnern", "remembers": "erinnert", "remembered": "erinnerte", "remembering": "erinnernd",
    "love": "lieben", "loves": "liebt", "loved": "liebte", "loving": "liebend",
    "consider": "betrachten", "considers": "betrachtet", "considered": "betrachtete", "considering": "betrachtend",
    "appear": "erscheinen", "appears": "erscheint", "appeared": "erschien", "appearing": "erscheinend",
    "buy": "kaufen", "buys": "kauft", "bought": "kaufte", "buying": "kaufend",
    "wait": "warten", "waits": "wartet", "waited": "wartete", "waiting": "wartend",
    
    # People
    "man": "Mann", "woman": "Frau", "person": "Person", "people": "Menschen",
    "child": "Kind", "children": "Kinder", "baby": "Baby", "boy": "Junge",
    "girl": "Mädchen", "family": "Familie", "mother": "Mutter", "father": "Vater",
    "parent": "Elternteil", "son": "Sohn", "daughter": "Tochter", "brother": "Bruder",
    "sister": "Schwester", "husband": "Ehemann", "wife": "Ehefrau", "friend": "Freund",
    "teacher": "Lehrer", "student": "Schüler", "doctor": "Arzt", "nurse": "Krankenschwester",
    "worker": "Arbeiter",
    
    # Body parts
    "hand": "Hand", "head": "Kopf", "eye": "Auge", "ear": "Ohr", "nose": "Nase",
    "mouth": "Mund", "face": "Gesicht", "body": "Körper", "heart": "Herz", "mind": "Geist",
    
    # Time
    "day": "Tag", "night": "Nacht", "morning": "Morgen", "afternoon": "Nachmittag",
    "evening": "Abend", "week": "Woche", "month": "Monat", "year": "Jahr",
    "time": "Zeit", "hour": "Stunde", "minute": "Minute", "second": "Sekunde", "moment": "Moment",
    
    # Places
    "house": "Haus", "home": "Zuhause", "room": "Zimmer", "door": "Tür", "window": "Fenster",
    "wall": "Wand", "floor": "Boden", "roof": "Dach", "street": "Straße",
    "road": "Straße", "city": "Stadt", "country": "Land", "world": "Welt",
    "land": "Land", "sea": "Meer", "river": "Fluss", "mountain": "Berg",
    "forest": "Wald", "garden": "Garten", "park": "Park", "school": "Schule",
    "church": "Kirche", "hospital": "Krankenhaus", "office": "Büro", "company": "Unternehmen",
    "business": "Geschäft", "shop": "Geschäft", "market": "Markt", "restaurant": "Restaurant",
    "hotel": "Hotel",
    
    # Transportation
    "car": "Auto", "bus": "Bus", "train": "Zug", "plane": "Flugzeug",
    "ship": "Schiff", "boat": "Boot",
    
    # Objects
    "table": "Tisch", "chair": "Stuhl", "bed": "Bett", "desk": "Schreibtisch",
    "book": "Buch", "paper": "Papier", "pen": "Stift", "pencil": "Bleistift",
    "letter": "Brief", "word": "Wort", "number": "Nummer", "language": "Sprache",
    
    # Food
    "food": "Essen", "water": "Wasser", "bread": "Brot", "milk": "Milch",
    "meat": "Fleisch", "fruit": "Obst", "vegetable": "Gemüse", "fish": "Fisch",
    "apple": "Apfel", "orange": "Orange", "potato": "Kartoffel", "salt": "Salz",
    "sugar": "Zucker", "oil": "Öl", "butter": "Butter", "cheese": "Käse",
    "egg": "Ei", "rice": "Reis", "chicken": "Huhn", "beef": "Rind",
    "pork": "Schweinefleisch", "soup": "Suppe", "salad": "Salat", "plate": "Teller",
    "cup": "Tasse", "glass": "Glas", "bottle": "Flasche", "spoon": "Löffel",
    "knife": "Messer", "fork": "Gabel",
    
    # Money
    "money": "Geld", "price": "Preis", "cost": "Kosten", "dollar": "Dollar",
    "cent": "Cent", "coin": "Münze", "bank": "Bank",
    
    # Adjectives
    "good": "gut", "bad": "schlecht", "big": "groß", "small": "klein",
    "large": "groß", "little": "klein", "long": "lang", "short": "kurz",
    "high": "hoch", "low": "niedrig", "tall": "groß", "deep": "tief",
    "wide": "breit", "narrow": "eng", "thick": "dick", "thin": "dünn",
    "heavy": "schwer", "light": "leicht", "strong": "stark", "weak": "schwach",
    "fast": "schnell", "slow": "langsam", "quick": "schnell", "new": "neu",
    "old": "alt", "young": "jung", "ancient": "antik", "modern": "modern",
    "clean": "sauber", "dirty": "schmutzig", "fresh": "frisch", "stale": "abgestanden",
    "hot": "heiß", "cold": "kalt", "warm": "warm", "cool": "kühl",
    "wet": "nass", "dry": "trocken", "bright": "hell", "dark": "dunkel",
    "full": "voll", "empty": "leer", "rich": "reich", "poor": "arm",
    "happy": "glücklich", "sad": "traurig", "glad": "froh", "sorry": "tut mir leid",
    "angry": "wütend", "calm": "ruhig", "smart": "intelligent", "stupid": "dumm",
    "wise": "weise", "foolish": "töricht", "kind": "freundlich", "cruel": "grausam",
    "gentle": "sanft", "rough": "rau", "soft": "weich", "hard": "hart",
    "smooth": "glatt", "beautiful": "schön", "ugly": "hässlich", "pretty": "hübsch",
    "handsome": "gutaussehend", "lovely": "lieblich", "terrible": "furchtbar",
    "wonderful": "wunderbar", "awful": "furchtbar", "fantastic": "fantastisch",
    "horrible": "schrecklich", "nice": "nett", "pleasant": "angenehm",
    "rude": "unhöflich", "polite": "höflich", "honest": "ehrlich", "false": "falsch",
    "true": "wahr", "real": "echt", "fake": "gefälscht", "correct": "korrekt",
    "wrong": "falsch", "right": "rechts", "left": "links",
    
    # Colors
    "red": "rot", "blue": "blau", "green": "grün", "yellow": "gelb",
    "black": "schwarz", "white": "weiß", "gray": "grau", "brown": "braun",
    "pink": "rosa", "purple": "violett", "orange": "orange",
    
    # Adverbs
    "very": "sehr", "not": "nicht", "so": "so", "just": "gerade", "only": "nur",
    "also": "auch", "too": "auch", "as": "wie", "well": "gut", "better": "besser",
    "best": "am besten", "badly": "schlecht", "worse": "schlechter", "worst": "am schlechtesten",
    "slowly": "langsam", "quickly": "schnell", "carefully": "sorgfältig", "quietly": "leise",
    "loudly": "laut", "softly": "sanft", "gently": "sanft", "easily": "leicht",
    "hardly": "kaum", "apparently": "anscheinend", "certainly": "sicher",
    "definitely": "definitiv", "probably": "wahrscheinlich", "possibly": "möglich",
    "maybe": "vielleicht", "perhaps": "vielleicht", "surely": "sicher",
    "truly": "wirklich", "really": "wirklich", "actually": "tatsächlich",
    "indeed": "in der Tat", "practically": "praktisch", "generally": "allgemein",
    "usually": "normalerweise", "often": "oft", "sometimes": "manchmal",
    "rarely": "selten", "seldom": "selten", "never": "nie", "always": "immer",
    "forever": "für immer", "constantly": "ständig", "frequently": "häufig",
    "now": "jetzt", "then": "dann", "here": "hier", "there": "dort",
    "everywhere": "überall", "nowhere": "nirgendwo", "above": "oben",
    "below": "unten", "between": "zwischen", "inside": "innen", "outside": "außen",
    
    # Prepositions
    "in": "in", "on": "auf", "at": "bei", "to": "zu", "from": "von",
    "of": "von", "for": "für", "with": "mit", "by": "von", "into": "in",
    "through": "durch", "before": "vor", "after": "nach", "above": "über",
    "below": "unter", "between": "zwischen", "under": "unter", "over": "über",
    "off": "ab", "out": "aus", "up": "auf", "down": "ab",
    "around": "um", "across": "über", "along": "entlang", "behind": "hinter",
    "beside": "neben", "near": "in der Nähe", "toward": "gegen", "away": "weg",
    "during": "während", "since": "seit", "until": "bis", "till": "bis",
    "without": "ohne",
    
    # Conjunctions and common words
    "and": "und", "but": "aber", "or": "oder", "yes": "ja", "no": "nein",
    "hello": "hallo", "goodbye": "auf Wiedersehen", "please": "bitte",
    "thank": "danken", "understand": "verstehen", "know": "wissen",
    "think": "denken", "feel": "fühlen", "want": "wollen", "need": "brauchen",
    "like": "mögen", "love": "lieben", "hate": "hassen",
}

italian_translations = {
    # Pronouns
    "I": "io", "you": "tu", "he": "lui", "she": "lei", "it": "esso", 
    "we": "noi", "they": "loro", "me": "mi", "him": "lui", "her": "lei",
    "us": "ci", "them": "li", "my": "mio", "your": "tuo", "his": "suo",
    "her": "suo", "its": "suo", "our": "nostro", "their": "loro",
    "this": "questo", "that": "quello", "these": "questi", "those": "quelli",
    "what": "cosa", "which": "quale", "who": "chi", "whom": "chi",
    
    # Be verb
    "be": "essere", "am": "sono", "is": "è", "are": "siete",
    "was": "ero", "were": "eravate", "been": "stato", "being": "essendo",
    "have": "avere", "has": "ha", "had": "aveva", "having": "avendo",
    "do": "fare", "does": "fa", "did": "fece", "doing": "facendo",
    "go": "andare", "goes": "va", "went": "andò", "going": "andando",
    "make": "fare", "makes": "fa", "made": "fece", "making": "facendo",
    "get": "ottenere", "gets": "ottiene", "got": "ottenne", "getting": "ottenendo",
    "say": "dire", "says": "dice", "said": "disse", "saying": "dicendo",
    "come": "venire", "comes": "viene", "came": "venne", "coming": "venendo",
    "see": "vedere", "sees": "vede", "saw": "vide", "seeing": "vedendo",
    "know": "conoscere", "knows": "conosce", "knew": "conobbe", "knowing": "conoscendo",
    "think": "pensare", "thinks": "pensa", "thought": "pensò", "thinking": "pensando",
    "take": "prendere", "takes": "prende", "took": "prese", "taking": "prendendo",
    "want": "volere", "wants": "vuole", "wanted": "voleva", "wanting": "volendo",
    "give": "dare", "gives": "dà", "gave": "diede", "giving": "dando",
    "use": "usare", "uses": "usa", "used": "usava", "using": "usando",
    "find": "trovare", "finds": "trova", "found": "trovò", "finding": "trovando",
    "tell": "dire", "tells": "dice", "told": "disse", "telling": "dicendo",
    "ask": "chiedere", "asks": "chiede", "asked": "chiese", "asking": "chiedendo",
    "work": "lavorare", "works": "lavora", "worked": "lavorò", "working": "lavorando",
    "call": "chiamare", "calls": "chiama", "called": "chiamò", "calling": "chiamando",
    "try": "provare", "tries": "prova", "tried": "provò", "trying": "provando",
    "feel": "sentire", "feels": "sente", "felt": "sentì", "feeling": "sentendo",
    "become": "diventare", "becomes": "diventa", "became": "divenne", "becoming": "diventando",
    "leave": "lasciare", "leaves": "lascia", "left": "lasciò", "leaving": "lasciando",
    "put": "mettere", "puts": "mette", "putting": "mettendo",
    "mean": "significare", "means": "significa", "meant": "significava", "meaning": "significando",
    "keep": "tenere", "keeps": "tiene", "kept": "tenne", "keeping": "tenendo",
    "let": "lasciare", "lets": "lascia", "letting": "lasciando",
    "begin": "iniziare", "begins": "inizia", "began": "iniziò", "beginning": "iniziando",
    "seem": "sembrare", "seems": "sembra", "seemed": "sembrava", "seeming": "sembrando",
    "help": "aiutare", "helps": "aiuta", "helped": "aiutò", "helping": "aiutando",
    "talk": "parlare", "talks": "parla", "talked": "parlò", "talking": "parlando",
    "turn": "girare", "turns": "gira", "turned": "girò", "turning": "girando",
    "start": "iniziare", "starts": "inizia", "started": "iniziò", "starting": "iniziando",
    "show": "mostrare", "shows": "mostra", "showed": "mostrò", "showing": "mostrando",
    "hear": "udire", "hears": "ode", "heard": "udì", "hearing": "udendo",
    "play": "giocare", "plays": "gioca", "played": "giocò", "playing": "giocando",
    "run": "correre", "runs": "corre", "ran": "corse", "running": "correndo",
    "move": "muovere", "moves": "muove", "moved": "mosse", "moving": "muovendo",
    "like": "piacere", "likes": "piace", "liked": "piacque", "liking": "piacendo",
    "live": "vivere", "lives": "vive", "lived": "visse", "living": "vivendo",
    "believe": "credere", "believes": "crede", "believed": "credette", "believing": "credendo",
    "hold": "tenere", "holds": "tiene", "held": "tenne", "holding": "tenendo",
    "bring": "portare", "brings": "porta", "brought": "portò", "bringing": "portando",
    "happen": "accadere", "happens": "accade", "happened": "accadde", "happening": "accadendo",
    "write": "scrivere", "writes": "scrive", "wrote": "scrisse", "writing": "scrivendo",
    "provide": "fornire", "provides": "fornisce", "provided": "fornì", "providing": "fornendo",
    "sit": "sedere", "sits": "siede", "sat": "sedette", "sitting": "sedendo",
    "stand": "stare", "stands": "sta", "stood": "stette", "standing": "stando",
    "lose": "perdere", "loses": "perde", "lost": "perse", "losing": "perdendo",
    "pay": "pagare", "pays": "paga", "paid": "pagò", "paying": "pagando",
    "meet": "incontrare", "meets": "incontra", "met": "incontrò", "meeting": "incontrando",
    "include": "includere", "includes": "include", "included": "incluso", "including": "includendo",
    "continue": "continuare", "continues": "continua", "continued": "continuò", "continuing": "continuando",
    "set": "impostare", "sets": "imposta", "setting": "impostando",
    "learn": "imparare", "learns": "impara", "learned": "imparò", "learning": "imparando",
    "change": "cambiare", "changes": "cambia", "changed": "cambiò", "changing": "cambiando",
    "lead": "guidare", "leads": "guida", "led": "guidò", "leading": "guidando",
    "understand": "capire", "understands": "capisce", "understood": "capì", "understanding": "capendo",
    "watch": "guardare", "watches": "guarda", "watched": "guardò", "watching": "guardando",
    "follow": "seguire", "follows": "segue", "followed": "seguì", "following": "seguendo",
    "stop": "fermare", "stops": "ferma", "stopped": "fermò", "stopping": "fermando",
    "create": "creare", "creates": "crea", "created": "creò", "creating": "creando",
    "speak": "parlare", "speaks": "parla", "spoke": "parlò", "speaking": "parlando",
    "read": "leggere", "reads": "legge", "reading": "leggendo",
    "allow": "permettere", "allows": "permette", "allowed": "permise", "allowing": "permettendo",
    "add": "aggiungere", "adds": "aggiunge", "added": "aggiunse", "adding": "aggiungendo",
    "spend": "spendere", "spends": "spende", "spent": "spese", "spending": "spendendo",
    "grow": "crescere", "grows": "cresce", "grew": "crebbe", "growing": "crescendo",
    "open": "aprire", "opens": "apre", "opened": "aprì", "opening": "aprendo",
    "walk": "camminare", "walks": "cammina", "walked": "camminò", "walking": "camminando",
    "win": "vincere", "wins": "vince", "won": "vinse", "winning": "vincendo",
    "offer": "offrire", "offers": "offre", "offered": "offrì", "offering": "offrendo",
    "remember": "ricordare", "remembers": "ricorda", "remembered": "ricordò", "remembering": "ricordando",
    "love": "amare", "loves": "ama", "loved": "amò", "loving": "amando",
    "consider": "considerare", "considers": "considera", "considered": "considerò", "considering": "considerando",
    "appear": "apparire", "appears": "appare", "appeared": "apparve", "appearing": "apparendo",
    "buy": "comprare", "buys": "compra", "bought": "comprò", "buying": "comprando",
    "wait": "aspettare", "waits": "aspetta", "waited": "aspettò", "waiting": "aspettando",
    
    # People
    "man": "uomo", "woman": "donna", "person": "persona", "people": "persone",
    "child": "bambino", "children": "bambini", "baby": "neonato", "boy": "ragazzo",
    "girl": "ragazza", "family": "famiglia", "mother": "madre", "father": "padre",
    "parent": "genitore", "son": "figlio", "daughter": "figlia", "brother": "fratello",
    "sister": "sorella", "husband": "marito", "wife": "moglie", "friend": "amico",
    "teacher": "insegnante", "student": "studente", "doctor": "medico", "nurse": "infermiera",
    "worker": "lavoratore",
    
    # Body parts
    "hand": "mano", "head": "testa", "eye": "occhio", "ear": "orecchio", "nose": "naso",
    "mouth": "bocca", "face": "viso", "body": "corpo", "heart": "cuore", "mind": "mente",
    
    # Time
    "day": "giorno", "night": "notte", "morning": "mattina", "afternoon": "pomeriggio",
    "evening": "sera", "week": "settimana", "month": "mese", "year": "anno",
    "time": "tempo", "hour": "ora", "minute": "minuto", "second": "secondo", "moment": "momento",
    
    # Places
    "house": "casa", "home": "casa", "room": "stanza", "door": "porta", "window": "finestra",
    "wall": "muro", "floor": "pavimento", "roof": "tetto", "street": "strada",
    "road": "strada", "city": "città", "country": "paese", "world": "mondo",
    "land": "terra", "sea": "mare", "river": "fiume", "mountain": "montagna",
    "forest": "foresta", "garden": "giardino", "park": "parco", "school": "scuola",
    "church": "chiesa", "hospital": "ospedale", "office": "ufficio", "company": "azienda",
    "business": "commercio", "shop": "negozio", "market": "mercato", "restaurant": "ristorante",
    "hotel": "albergo",
    
    # Transportation
    "car": "auto", "bus": "autobus", "train": "treno", "plane": "aereo",
    "ship": "nave", "boat": "barca",
    
    # Objects
    "table": "tavolo", "chair": "sedia", "bed": "letto", "desk": "scrittoio",
    "book": "libro", "paper": "carta", "pen": "penna", "pencil": "matita",
    "letter": "lettera", "word": "parola", "number": "numero", "language": "lingua",
    
    # Food
    "food": "cibo", "water": "acqua", "bread": "pane", "milk": "latte",
    "meat": "carne", "fruit": "frutta", "vegetable": "verdura", "fish": "pesce",
    "apple": "mela", "orange": "arancia", "potato": "patata", "salt": "sale",
    "sugar": "zucchero", "oil": "olio", "butter": "burro", "cheese": "formaggio",
    "egg": "uovo", "rice": "riso", "chicken": "pollo", "beef": "manzo",
    "pork": "maiale", "soup": "zuppa", "salad": "insalata", "plate": "piatto",
    "cup": "tazza", "glass": "bicchiere", "bottle": "bottiglia", "spoon": "cucchiaio",
    "knife": "coltello", "fork": "forchetta",
    
    # Money
    "money": "soldi", "price": "prezzo", "cost": "costo", "dollar": "dollaro",
    "cent": "centesimi", "coin": "moneta", "bank": "banca",
    
    # Adjectives
    "good": "buono", "bad": "cattivo", "big": "grande", "small": "piccolo",
    "large": "grande", "little": "piccolo", "long": "lungo", "short": "corto",
    "high": "alto", "low": "basso", "tall": "alto", "deep": "profondo",
    "wide": "largo", "narrow": "stretto", "thick": "spesso", "thin": "sottile",
    "heavy": "pesante", "light": "leggero", "strong": "forte", "weak": "debole",
    "fast": "veloce", "slow": "lento", "quick": "veloce", "new": "nuovo",
    "old": "vecchio", "young": "giovane", "ancient": "antico", "modern": "moderno",
    "clean": "pulito", "dirty": "sporco", "fresh": "fresco", "stale": "stantio",
    "hot": "caldo", "cold": "freddo", "warm": "tiepido", "cool": "fresco",
    "wet": "bagnato", "dry": "asciutto", "bright": "luminoso", "dark": "scuro",
    "full": "pieno", "empty": "vuoto", "rich": "ricco", "poor": "povero",
    "happy": "felice", "sad": "triste", "glad": "contento", "sorry": "dispiaciuto",
    "angry": "arrabbiato", "calm": "calmo", "smart": "intelligente", "stupid": "stupido",
    "wise": "saggio", "foolish": "sciocco", "kind": "gentile", "cruel": "crudele",
    "gentle": "dolce", "rough": "ruvido", "soft": "morbido", "hard": "duro",
    "smooth": "liscio", "beautiful": "bellissimo", "ugly": "brutto", "pretty": "carino",
    "handsome": "bello", "lovely": "affascinante", "terrible": "terribile",
    "wonderful": "meraviglioso", "awful": "terribile", "fantastic": "fantastico",
    "horrible": "orribile", "nice": "simpatico", "pleasant": "piacevole",
    "rude": "scortese", "polite": "educato", "honest": "onesto", "false": "falso",
    "true": "vero", "real": "reale", "fake": "fasullo", "correct": "corretto",
    "wrong": "sbagliato", "right": "destra", "left": "sinistra",
    
    # Colors
    "red": "rosso", "blue": "blu", "green": "verde", "yellow": "giallo",
    "black": "nero", "white": "bianco", "gray": "grigio", "brown": "marrone",
    "pink": "rosa", "purple": "viola", "orange": "arancione",
    
    # Adverbs
    "very": "molto", "not": "non", "so": "così", "just": "appena", "only": "solo",
    "also": "anche", "too": "anche", "as": "come", "well": "bene", "better": "meglio",
    "best": "il meglio", "badly": "male", "worse": "peggio", "worst": "il peggio",
    "slowly": "lentamente", "quickly": "velocemente", "carefully": "attentamente",
    "quietly": "tranquillamente", "loudly": "forte", "softly": "dolcemente",
    "gently": "dolcemente", "easily": "facilmente", "hardly": "appena",
    "apparently": "apparentemente", "certainly": "certamente", "definitely": "definitivamente",
    "probably": "probabilmente", "possibly": "possibilmente", "maybe": "forse",
    "perhaps": "forse", "surely": "sicuramente", "truly": "veramente",
    "really": "davvero", "actually": "in realtà", "indeed": "infatti",
    "practically": "praticamente", "generally": "generalmente", "usually": "di solito",
    "often": "spesso", "sometimes": "a volte", "rarely": "raramente",
    "seldom": "raramente", "never": "mai", "always": "sempre",
    "forever": "per sempre", "constantly": "costantemente", "frequently": "frequentemente",
    "now": "adesso", "then": "allora", "here": "qui", "there": "lì",
    "everywhere": "ovunque", "nowhere": "da nessuna parte", "above": "sopra",
    "below": "sotto", "between": "tra", "inside": "dentro", "outside": "fuori",
    
    # Prepositions
    "in": "in", "on": "su", "at": "a", "to": "a", "from": "da",
    "of": "di", "for": "per", "with": "con", "by": "da", "into": "in",
    "through": "attraverso", "before": "prima", "after": "dopo", "above": "sopra",
    "below": "sotto", "between": "tra", "under": "sotto", "over": "sopra",
    "off": "giù", "out": "fuori", "up": "su", "down": "giù",
    "around": "intorno", "across": "attraverso", "along": "lungo", "behind": "dietro",
    "beside": "accanto", "near": "vicino", "toward": "verso", "away": "lontano",
    "during": "durante", "since": "da", "until": "fino", "till": "fino",
    "without": "senza",
    
    # Conjunctions and common words
    "and": "e", "but": "ma", "or": "o", "yes": "sì", "no": "no",
    "hello": "ciao", "goodbye": "arrivederci", "please": "per favore",
    "thank": "ringraziare", "understand": "capire", "know": "sapere",
    "think": "pensare", "feel": "sentire", "want": "volere", "need": "avere bisogno",
    "like": "piacere", "love": "amare", "hate": "odiare",
}

spanish_translations = {
    # Pronouns
    "I": "yo", "you": "tú", "he": "él", "she": "ella", "it": "ello", 
    "we": "nosotros", "they": "ellos", "me": "me", "him": "lo", "her": "la",
    "us": "nos", "them": "los", "my": "mi", "your": "tu", "his": "su",
    "her": "su", "its": "su", "our": "nuestro", "their": "su",
    "this": "este", "that": "ese", "these": "estos", "those": "esos",
    "what": "qué", "which": "cuál", "who": "quién", "whom": "quién",
    
    # Be verb
    "be": "ser", "am": "soy", "is": "es", "are": "sois",
    "was": "era", "were": "erais", "been": "sido", "being": "siendo",
    "have": "haber", "has": "ha", "had": "había", "having": "habiendo",
    "do": "hacer", "does": "hace", "did": "hizo", "doing": "haciendo",
    "go": "ir", "goes": "va", "went": "fue", "going": "yendo",
    "make": "hacer", "makes": "hace", "made": "hizo", "making": "haciendo",
    "get": "obtener", "gets": "obtiene", "got": "obtuvo", "getting": "obteniendo",
    "say": "decir", "says": "dice", "said": "dijo", "saying": "diciendo",
    "come": "venir", "comes": "viene", "came": "vino", "coming": "viniendo",
    "see": "ver", "sees": "ve", "saw": "vio", "seeing": "viendo",
    "know": "conocer", "knows": "conoce", "knew": "conoció", "knowing": "conociendo",
    "think": "pensar", "thinks": "piensa", "thought": "pensó", "thinking": "pensando",
    "take": "tomar", "takes": "toma", "took": "tomó", "taking": "tomando",
    "want": "querer", "wants": "quiere", "wanted": "quería", "wanting": "queriendo",
    "give": "dar", "gives": "da", "gave": "dio", "giving": "dando",
    "use": "usar", "uses": "usa", "used": "usaba", "using": "usando",
    "find": "encontrar", "finds": "encuentra", "found": "encontró", "finding": "encontrando",
    "tell": "decir", "tells": "dice", "told": "dijo", "telling": "diciendo",
    "ask": "preguntar", "asks": "pregunta", "asked": "preguntó", "asking": "preguntando",
    "work": "trabajar", "works": "trabaja", "worked": "trabajó", "working": "trabajando",
    "call": "llamar", "calls": "llama", "called": "llamó", "calling": "llamando",
    "try": "intentar", "tries": "intenta", "tried": "intentó", "trying": "intentando",
    "feel": "sentir", "feels": "siente", "felt": "sintió", "feeling": "sintiendo",
    "become": "convertirse", "becomes": "se convierte", "became": "se convirtió", "becoming": "convirtiéndose",
    "leave": "dejar", "leaves": "deja", "left": "dejó", "leaving": "dejando",
    "put": "poner", "puts": "pone", "putting": "poniendo",
    "mean": "significar", "means": "significa", "meant": "significaba", "meaning": "significando",
    "keep": "guardar", "keeps": "guarda", "kept": "guardó", "keeping": "guardando",
    "let": "dejar", "lets": "deja", "letting": "dejando",
    "begin": "comenzar", "begins": "comienza", "began": "comenzó", "beginning": "comenzando",
    "seem": "parecer", "seems": "parece", "seemed": "parecía", "seeming": "pareciendo",
    "help": "ayudar", "helps": "ayuda", "helped": "ayudó", "helping": "ayudando",
    "talk": "hablar", "talks": "habla", "talked": "habló", "talking": "hablando",
    "turn": "girar", "turns": "gira", "turned": "giró", "turning": "girando",
    "start": "empezar", "starts": "empieza", "started": "empezó", "starting": "empezando",
    "show": "mostrar", "shows": "muestra", "showed": "mostró", "showing": "mostrando",
    "hear": "oír", "hears": "oye", "heard": "oyó", "hearing": "oyendo",
    "play": "jugar", "plays": "juega", "played": "jugó", "playing": "jugando",
    "run": "correr", "runs": "corre", "ran": "corrió", "running": "corriendo",
    "move": "mover", "moves": "mueve", "moved": "movió", "moving": "moviendo",
    "like": "gustar", "likes": "gusta", "liked": "gustaba", "liking": "gustando",
    "live": "vivir", "lives": "vive", "lived": "vivió", "living": "viviendo",
    "believe": "creer", "believes": "cree", "believed": "creyó", "believing": "creyendo",
    "hold": "sostener", "holds": "sostiene", "held": "sostuvo", "holding": "sosteniendo",
    "bring": "traer", "brings": "trae", "brought": "trajo", "bringing": "trayendo",
    "happen": "suceder", "happens": "sucede", "happened": "sucedió", "happening": "sucediendo",
    "write": "escribir", "writes": "escribe", "wrote": "escribió", "writing": "escribiendo",
    "provide": "proporcionar", "provides": "proporciona", "provided": "proporcionó", "providing": "proporcionando",
    "sit": "sentarse", "sits": "se sienta", "sat": "se sentó", "sitting": "sentándose",
    "stand": "estar de pie", "stands": "está de pie", "stood": "estuvo de pie", "standing": "estando de pie",
    "lose": "perder", "loses": "pierde", "lost": "perdió", "losing": "perdiendo",
    "pay": "pagar", "pays": "paga", "paid": "pagó", "paying": "pagando",
    "meet": "conocer", "meets": "conoce", "met": "conoció", "meeting": "conociendo",
    "include": "incluir", "includes": "incluye", "included": "incluyó", "including": "incluyendo",
    "continue": "continuar", "continues": "continúa", "continued": "continuó", "continuing": "continuando",
    "set": "establecer", "sets": "establece", "setting": "estableciendo",
    "learn": "aprender", "learns": "aprende", "learned": "aprendió", "learning": "aprendiendo",
    "change": "cambiar", "changes": "cambia", "changed": "cambió", "changing": "cambiando",
    "lead": "liderar", "leads": "lidera", "led": "lideró", "leading": "liderando",
    "understand": "entender", "understands": "entiende", "understood": "entendió", "understanding": "entendiendo",
    "watch": "mirar", "watches": "mira", "watched": "miró", "watching": "mirando",
    "follow": "seguir", "follows": "sigue", "followed": "siguió", "following": "siguiendo",
    "stop": "parar", "stops": "para", "stopped": "paró", "stopping": "parando",
    "create": "crear", "creates": "crea", "created": "creó", "creating": "creando",
    "speak": "hablar", "speaks": "habla", "spoke": "habló", "speaking": "hablando",
    "read": "leer", "reads": "lee", "reading": "leyendo",
    "allow": "permitir", "allows": "permite", "allowed": "permitió", "allowing": "permitiendo",
    "add": "añadir", "adds": "añade", "added": "añadió", "adding": "añadiendo",
    "spend": "gastar", "spends": "gasta", "spent": "gastó", "spending": "gastando",
    "grow": "crecer", "grows": "crece", "grew": "creció", "growing": "creciendo",
    "open": "abrir", "opens": "abre", "opened": "abrió", "opening": "abriendo",
    "walk": "caminar", "walks": "camina", "walked": "caminó", "walking": "caminando",
    "win": "ganar", "wins": "gana", "won": "ganó", "winning": "ganando",
    "offer": "ofrecer", "offers": "ofrece", "offered": "ofreció", "offering": "ofreciendo",
    "remember": "recordar", "remembers": "recuerda", "remembered": "recordó", "remembering": "recordando",
    "love": "amar", "loves": "ama", "loved": "amó", "loving": "amando",
    "consider": "considerar", "considers": "considera", "considered": "consideró", "considering": "considerando",
    "appear": "aparecer", "appears": "aparece", "appeared": "apareció", "appearing": "apareciendo",
    "buy": "comprar", "buys": "compra", "bought": "compró", "buying": "comprando",
    "wait": "esperar", "waits": "espera", "waited": "esperó", "waiting": "esperando",
    
    # People
    "man": "hombre", "woman": "mujer", "person": "persona", "people": "gente",
    "child": "niño", "children": "niños", "baby": "bebé", "boy": "niño",
    "girl": "niña", "family": "familia", "mother": "madre", "father": "padre",
    "parent": "padre", "son": "hijo", "daughter": "hija", "brother": "hermano",
    "sister": "hermana", "husband": "marido", "wife": "esposa", "friend": "amigo",
    "teacher": "profesor", "student": "estudiante", "doctor": "doctor", "nurse": "enfermera",
    "worker": "trabajador",
    
    # Body parts
    "hand": "mano", "head": "cabeza", "eye": "ojo", "ear": "oreja", "nose": "nariz",
    "mouth": "boca", "face": "cara", "body": "cuerpo", "heart": "corazón", "mind": "mente",
    
    # Time
    "day": "día", "night": "noche", "morning": "mañana", "afternoon": "tarde",
    "evening": "noche", "week": "semana", "month": "mes", "year": "año",
    "time": "tiempo", "hour": "hora", "minute": "minuto", "second": "segundo", "moment": "momento",
    
    # Places
    "house": "casa", "home": "hogar", "room": "habitación", "door": "puerta", "window": "ventana",
    "wall": "pared", "floor": "piso", "roof": "techo", "street": "calle",
    "road": "carretera", "city": "ciudad", "country": "país", "world": "mundo",
    "land": "tierra", "sea": "mar", "river": "río", "mountain": "montaña",
    "forest": "bosque", "garden": "jardín", "park": "parque", "school": "escuela",
    "church": "iglesia", "hospital": "hospital", "office": "oficina", "company": "empresa",
    "business": "negocio", "shop": "tienda", "market": "mercado", "restaurant": "restaurante",
    "hotel": "hotel",
    
    # Transportation
    "car": "coche", "bus": "autobús", "train": "tren", "plane": "avión",
    "ship": "barco", "boat": "bote",
    
    # Objects
    "table": "mesa", "chair": "silla", "bed": "cama", "desk": "escritorio",
    "book": "libro", "paper": "papel", "pen": "pluma", "pencil": "lápiz",
    "letter": "carta", "word": "palabra", "number": "número", "language": "idioma",
    
    # Food
    "food": "comida", "water": "agua", "bread": "pan", "milk": "leche",
    "meat": "carne", "fruit": "fruta", "vegetable": "verdura", "fish": "pez",
    "apple": "manzana", "orange": "naranja", "potato": "papa", "salt": "sal",
    "sugar": "azúcar", "oil": "aceite", "butter": "mantequilla", "cheese": "queso",
    "egg": "huevo", "rice": "arroz", "chicken": "pollo", "beef": "res",
    "pork": "cerdo", "soup": "sopa", "salad": "ensalada", "plate": "plato",
    "cup": "taza", "glass": "vaso", "bottle": "botella", "spoon": "cuchara",
    "knife": "cuchillo", "fork": "tenedor",
    
    # Money
    "money": "dinero", "price": "precio", "cost": "costo", "dollar": "dólar",
    "cent": "centavo", "coin": "moneda", "bank": "banco",
    
    # Adjectives
    "good": "bueno", "bad": "malo", "big": "grande", "small": "pequeño",
    "large": "grande", "little": "pequeño", "long": "largo", "short": "corto",
    "high": "alto", "low": "bajo", "tall": "alto", "deep": "profundo",
    "wide": "ancho", "narrow": "estrecho", "thick": "grueso", "thin": "delgado",
    "heavy": "pesado", "light": "ligero", "strong": "fuerte", "weak": "débil",
    "fast": "rápido", "slow": "lento", "quick": "rápido", "new": "nuevo",
    "old": "viejo", "young": "joven", "ancient": "antiguo", "modern": "moderno",
    "clean": "limpio", "dirty": "sucio", "fresh": "fresco", "stale": "rancio",
    "hot": "caliente", "cold": "frío", "warm": "tibio", "cool": "fresco",
    "wet": "mojado", "dry": "seco", "bright": "brillante", "dark": "oscuro",
    "full": "lleno", "empty": "vacío", "rich": "rico", "poor": "pobre",
    "happy": "feliz", "sad": "triste", "glad": "contento", "sorry": "arrepentido",
    "angry": "enojado", "calm": "tranquilo", "smart": "inteligente", "stupid": "estúpido",
    "wise": "sabio", "foolish": "tonto", "kind": "amable", "cruel": "cruel",
    "gentle": "suave", "rough": "áspero", "soft": "suave", "hard": "duro",
    "smooth": "liso", "beautiful": "hermoso", "ugly": "feo", "pretty": "bonito",
    "handsome": "guapo", "lovely": "encantador", "terrible": "terrible",
    "wonderful": "maravilloso", "awful": "terrible", "fantastic": "fantástico",
    "horrible": "horrible", "nice": "simpático", "pleasant": "agradable",
    "rude": "grosero", "polite": "educado", "honest": "honesto", "false": "falso",
    "true": "verdadero", "real": "real", "fake": "falso", "correct": "correcto",
    "wrong": "incorrecto", "right": "derecha", "left": "izquierda",
    
    # Colors
    "red": "rojo", "blue": "azul", "green": "verde", "yellow": "amarillo",
    "black": "negro", "white": "blanco", "gray": "gris", "brown": "marrón",
    "pink": "rosa", "purple": "púrpura", "orange": "naranja",
    
    # Adverbs
    "very": "muy", "not": "no", "so": "así", "just": "justo", "only": "solo",
    "also": "también", "too": "también", "as": "como", "well": "bien", "better": "mejor",
    "best": "mejor", "badly": "mal", "worse": "peor", "worst": "peor",
    "slowly": "lentamente", "quickly": "rápidamente", "carefully": "cuidadosamente",
    "quietly": "tranquilamente", "loudly": "en voz alta", "softly": "suavemente",
    "gently": "suavemente", "easily": "fácilmente", "hardly": "apenas",
    "apparently": "aparentemente", "certainly": "ciertamente", "definitely": "definitivamente",
    "probably": "probablemente", "possibly": "posiblemente", "maybe": "quizás",
    "perhaps": "tal vez", "surely": "seguramente", "truly": "verdaderamente",
    "really": "realmente", "actually": "en realidad", "indeed": "de hecho",
    "practically": "prácticamente", "generally": "generalmente", "usually": "usualmente",
    "often": "frecuentemente", "sometimes": "a veces", "rarely": "raramente",
    "seldom": "raramente", "never": "nunca", "always": "siempre",
    "forever": "para siempre", "constantly": "constantemente", "frequently": "frecuentemente",
    "now": "ahora", "then": "entonces", "here": "aquí", "there": "allá",
    "everywhere": "en todas partes", "nowhere": "en ningún lugar", "above": "arriba",
    "below": "abajo", "between": "entre", "inside": "adentro", "outside": "afuera",
    
    # Prepositions
    "in": "en", "on": "en", "at": "en", "to": "a", "from": "de",
    "of": "de", "for": "para", "with": "con", "by": "por", "into": "en",
    "through": "a través de", "before": "antes", "after": "después", "above": "arriba de",
    "below": "debajo de", "between": "entre", "under": "debajo", "over": "sobre",
    "off": "apagado", "out": "afuera", "up": "arriba", "down": "abajo",
    "around": "alrededor", "across": "al otro lado", "along": "a lo largo", "behind": "atrás",
    "beside": "al lado", "near": "cerca", "toward": "hacia", "away": "lejos",
    "during": "durante", "since": "desde", "until": "hasta", "till": "hasta",
    "without": "sin",
    
    # Conjunctions and common words
    "and": "y", "but": "pero", "or": "o", "yes": "sí", "no": "no",
    "hello": "hola", "goodbye": "adiós", "please": "por favor",
    "thank": "gracias", "understand": "entender", "know": "saber",
    "think": "pensar", "feel": "sentir", "want": "querer", "need": "necesitar",
    "like": "gustar", "love": "amar", "hate": "odiar",
}

# Update all pairs with new languages
for pair in pairs:
    english_word = pair['english']
    pair['german'] = german_translations.get(english_word, "[No translation]")
    pair['italian'] = italian_translations.get(english_word, "[No translation]")
    pair['spanish'] = spanish_translations.get(english_word, "[No translation]")

# Count translations
missing_de = sum(1 for pair in pairs if pair['german'] == "[No translation]")
missing_it = sum(1 for pair in pairs if pair['italian'] == "[No translation]")
missing_es = sum(1 for pair in pairs if pair['spanish'] == "[No translation]")

print(f"Total words: {len(pairs)}")
print(f"German translations: {len(pairs) - missing_de}/1000 ({missing_de} missing)")
print(f"Italian translations: {len(pairs) - missing_it}/1000 ({missing_it} missing)")
print(f"Spanish translations: {len(pairs) - missing_es}/1000 ({missing_es} missing)")

# Save to new file
data = {"english_multilingual_1000": pairs}
with open('english_multilingual_1000_words.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\nFile created: english_multilingual_1000_words.json")

# Show samples
print("\nSample translations (words 1-10):")
for pair in pairs[:10]:
    print(f"\n{pair['english']}:")
    print(f"  Polish: {pair['polish']}")
    print(f"  German: {pair['german']}")
    print(f"  Italian: {pair['italian']}")
    print(f"  Spanish: {pair['spanish']}")
