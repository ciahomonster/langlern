import json

# Read English words
with open('english_1000_words.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    english_words = data['english_1000_words']

# Create comprehensive dictionary with Polish translations
translations = {
    # Pronouns
    "I": "ja", "you": "ty", "he": "on", "she": "ona", "it": "to", 
    "we": "my", "they": "oni", "me": "mnie", "him": "go", "her": "ją",
    "us": "nas", "them": "ich", "my": "mój", "your": "twój", "his": "jego",
    "her": "jej", "its": "jego", "our": "nasz", "their": "ich",
    "this": "ten", "that": "tamten", "these": "ci", "those": "tamci",
    "what": "co", "which": "który", "who": "kto", "whom": "kogo",
    
    # Be verb and common verbs
    "be": "być", "am": "jestem", "is": "jest", "are": "jesteście",
    "was": "byłem", "were": "byliśmy", "been": "był", "being": "będąc",
    "have": "mieć", "has": "ma", "had": "miał", "having": "mając",
    "do": "robić", "does": "robi", "did": "robił", "doing": "robiąc",
    "go": "iść", "goes": "idzie", "went": "poszłem", "going": "idąc",
    "make": "robić", "makes": "robi", "made": "zrobił", "making": "robiąc",
    "get": "dostać", "gets": "dostaje", "got": "dostał", "getting": "otrzymując",
    "say": "powiedzieć", "says": "mówi", "said": "powiedział", "saying": "mówiąc",
    "come": "przychodzić", "comes": "przychodzi", "came": "przyszedł", "coming": "przychodzący",
    "see": "widzieć", "sees": "widzi", "saw": "widział", "seeing": "widząc",
    "know": "znać", "knows": "zna", "knew": "znał", "knowing": "znając",
    "think": "myśleć", "thinks": "myśli", "thought": "myślał", "thinking": "myśląc",
    "take": "brać", "takes": "bierze", "took": "wziął", "taking": "biorąc",
    "want": "chcieć", "wants": "chce", "wanted": "chciał", "wanting": "chcący",
    "give": "dać", "gives": "daje", "gave": "dał", "giving": "dając",
    "use": "używać", "uses": "używa", "used": "używał", "using": "używając",
    "find": "znaleźć", "finds": "znajduje", "found": "znalazł", "finding": "znajdujący",
    "tell": "mówić", "tells": "mówi", "told": "powiedział", "telling": "mówiąc",
    "ask": "pytać", "asks": "pyta", "asked": "pytał", "asking": "pytając",
    "work": "pracować", "works": "pracuje", "worked": "pracował", "working": "pracujący",
    "call": "wołać", "calls": "woła", "called": "wołał", "calling": "wołający",
    "try": "próbować", "tries": "próbuje", "tried": "próbował", "trying": "próbujący",
    "feel": "czuć", "feels": "czuje", "felt": "czuł", "feeling": "czucie",
    "become": "stawać się", "becomes": "staje się", "became": "stał się", "becoming": "stając się",
    "leave": "opuszczać", "leaves": "opuszcza", "left": "opuścił", "leaving": "opuszczający",
    "put": "położyć", "puts": "kładzie", "putting": "kładąc",
    "mean": "oznaczać", "means": "oznacza", "meant": "oznaczał", "meaning": "znaczenie",
    "keep": "trzymać", "keeps": "trzyma", "kept": "trzymał", "keeping": "trzymający",
    "let": "pozwolić", "lets": "pozwala", "letting": "pozwalający",
    "begin": "zacząć", "begins": "zaczyna", "began": "zaczął", "beginning": "początek",
    "seem": "wydawać się", "seems": "wydaje się", "seemed": "wydawało się", "seeming": "pozornie",
    "help": "pomagać", "helps": "pomaga", "helped": "pomagał", "helping": "pomagający",
    "talk": "rozmawiać", "talks": "rozmawia", "talked": "rozmawiał", "talking": "rozmawiający",
    "turn": "obracać", "turns": "obraca", "turned": "obrócił", "turning": "obracający",
    "start": "zaczynać", "starts": "zaczyna", "started": "zaczął", "starting": "zaczynający",
    "show": "pokazywać", "shows": "pokazuje", "showed": "pokazał", "showing": "pokazujący",
    "hear": "słyszeć", "hears": "słyszy", "heard": "słyszał", "hearing": "słuch",
    "play": "grać", "plays": "gra", "played": "grał", "playing": "grający",
    "run": "biegać", "runs": "biega", "ran": "biegł", "running": "biegający",
    "move": "poruszać", "moves": "porusza", "moved": "poruszył", "moving": "poruszający",
    "like": "lubić", "likes": "lubi", "liked": "lubił", "liking": "lubienie",
    "live": "żyć", "lives": "żyje", "lived": "żył", "living": "żyjący",
    "believe": "wierzyć", "believes": "wierzy", "believed": "wierzył", "believing": "wierzący",
    "hold": "trzymać", "holds": "trzyma", "held": "trzymał", "holding": "trzymający",
    "bring": "przynieść", "brings": "przynosi", "brought": "przyniósł", "bringing": "przynoszący",
    "happen": "zdarzyć się", "happens": "zdarza się", "happened": "zdarzyło się", "happening": "zdarzenie",
    "write": "pisać", "writes": "pisze", "wrote": "pisał", "writing": "pisanie",
    "provide": "dostarczać", "provides": "dostarcza", "provided": "dostarczył", "providing": "dostarczający",
    "sit": "siedzieć", "sits": "siedzi", "sat": "siedział", "sitting": "siedzący",
    "stand": "stać", "stands": "stoi", "stood": "stał", "standing": "stojący",
    "lose": "stracić", "loses": "traci", "lost": "stracił", "losing": "tracący",
    "pay": "płacić", "pays": "płaci", "paid": "płacił", "paying": "płacący",
    "meet": "spotkać", "meets": "spotyka", "met": "spotkał", "meeting": "spotkanie",
    "include": "zawierać", "includes": "zawiera", "included": "zawierał", "including": "zawierający",
    "continue": "kontynuować", "continues": "kontynuuje", "continued": "kontynuował", "continuing": "kontynuujący",
    "set": "ustawiać", "sets": "ustawia", "setting": "ustawianie",
    "learn": "uczyć się", "learns": "uczy się", "learned": "uczył się", "learning": "nauka",
    "change": "zmieniać", "changes": "zmienia", "changed": "zmienił", "changing": "zmieniający",
    "lead": "prowadzić", "leads": "prowadzi", "led": "prowadził", "leading": "prowadzący",
    "understand": "rozumieć", "understands": "rozumie", "understood": "rozumiał", "understanding": "zrozumienie",
    "watch": "obserwować", "watches": "obserwuje", "watched": "obserwował", "watching": "obserwujący",
    "follow": "podążać", "follows": "podąża", "followed": "podążał", "following": "podążający",
    "stop": "zatrzymać", "stops": "zatrzymuje", "stopped": "zatrzymał", "stopping": "zatrzymujący",
    "create": "tworzyć", "creates": "tworzy", "created": "tworzył", "creating": "tworzący",
    "speak": "mówić", "speaks": "mówi", "spoke": "mówił", "speaking": "mówiący",
    "read": "czytać", "reads": "czyta", "reading": "czytanie",
    "allow": "pozwalać", "allows": "pozwala", "allowed": "pozwalał", "allowing": "pozwalający",
    "add": "dodać", "adds": "dodaje", "added": "dodał", "adding": "dodający",
    "spend": "wydawać", "spends": "wydaje", "spent": "wydawał", "spending": "wydawanie",
    "grow": "rosnąć", "grows": "rośnie", "grew": "rósł", "growing": "rosnący",
    "open": "otwierać", "opens": "otwiera", "opened": "otworzył", "opening": "otwarcie",
    "walk": "chodzić", "walks": "chodzi", "walked": "chodził", "walking": "chodzący",
    "win": "wygrać", "wins": "wygrywa", "won": "wygrał", "winning": "wygrywający",
    "offer": "oferować", "offers": "oferuje", "offered": "oferował", "offering": "oferujący",
    "remember": "pamiętać", "remembers": "pamięta", "remembered": "pamiętał", "remembering": "pamiętanie",
    "love": "kochać", "loves": "kocha", "loved": "kochał", "loving": "kochający",
    "consider": "rozważ", "considers": "rozważa", "considered": "rozważał", "considering": "rozważający",
    "appear": "pojawiać się", "appears": "pojawia się", "appeared": "pojawił się", "appearing": "pojawiający",
    "buy": "kupować", "buys": "kupuje", "bought": "kupował", "buying": "kupujący",
    "wait": "czekać", "waits": "czeka", "waited": "czekał", "waiting": "czekający",
    "must": "musi", "could": "mogła", "would": "byłby", "should": "powinien",
    "can": "może", "will": "będzie", "may": "może", "might": "mogłoby",
    
    # People
    "man": "mężczyzna", "woman": "kobieta", "person": "osoba", "people": "ludzie",
    "child": "dziecko", "children": "dzieci", "baby": "niemowlę", "boy": "chłopiec",
    "girl": "dziewczyna", "family": "rodzina", "mother": "matka", "father": "ojciec",
    "parent": "rodzic", "son": "syn", "daughter": "córka", "brother": "brat",
    "sister": "siostra", "husband": "mąż", "wife": "żona", "friend": "przyjaciel",
    "teacher": "nauczyciel", "student": "student", "doctor": "lekarz", "nurse": "pielęgniarka",
    "worker": "pracownik", "merchant": "kupiec", "soldier": "żołnierz", "sailor": "marynarz",
    "pilot": "pilot", "driver": "kierowca", "captain": "kapitan", "chief": "szef",
    "king": "król", "queen": "królowa", "prince": "książę", "princess": "księżniczka",
    
    # Body parts
    "hand": "ręka", "head": "głowa", "eye": "oko", "ear": "ucho", "nose": "nos",
    "mouth": "usta", "face": "twarz", "body": "ciało", "heart": "serce", "mind": "umysł",
    "foot": "stopa", "leg": "noga", "arm": "ramię", "finger": "palec",
    "toe": "palec u nogi", "hair": "włosy", "skin": "skóra", "bone": "kość",
    "blood": "krew", "tooth": "ząb", "tongue": "język", "teeth": "zęby",
    
    # Time
    "day": "dzień", "night": "noc", "morning": "rano", "afternoon": "popołudnie",
    "evening": "wieczór", "week": "tydzień", "month": "miesiąc", "year": "rok",
    "time": "czas", "hour": "godzina", "minute": "minuta", "second": "sekunda",
    "moment": "moment", "today": "dzisiaj", "tomorrow": "jutro", "yesterday": "wczoraj",
    "spring": "wiosna", "summer": "lato", "autumn": "jesień", "winter": "zima",
    
    # Places
    "house": "dom", "home": "dom", "room": "pokój", "door": "drzwi", "window": "okno",
    "wall": "ściana", "floor": "podłoga", "roof": "dach", "street": "ulica",
    "road": "droga", "city": "miasto", "country": "kraj", "world": "świat",
    "land": "ląd", "sea": "morze", "river": "rzeka", "mountain": "góra",
    "forest": "las", "garden": "ogród", "park": "park", "school": "szkoła",
    "church": "kościół", "hospital": "szpital", "office": "biuro", "company": "firma",
    "business": "biznes", "shop": "sklep", "market": "targ", "restaurant": "restauracja",
    "hotel": "hotel", "station": "dworzec", "airport": "lotnisko", "harbor": "port",
    "farm": "farma", "field": "pole", "village": "wioska",
    
    # Transportation
    "car": "samochód", "bus": "autobus", "train": "pociąg", "plane": "samolot",
    "ship": "statek", "boat": "łódź", "bicycle": "rower", "motorcycle": "motocykl",
    "truck": "ciężarówka", "taxi": "taksówka",
    
    # Objects & Furniture
    "table": "stół", "chair": "krzesło", "bed": "łóżko", "desk": "biurko",
    "book": "książka", "paper": "papier", "pen": "pióro", "pencil": "ołówek",
    "letter": "list", "word": "słowo", "number": "liczba", "language": "język",
    "picture": "obraz", "painting": "malarstwo", "drawing": "rysunek",
    
    # Food and drink
    "food": "jedzenie", "water": "woda", "bread": "chleb", "milk": "mleko",
    "meat": "mięso", "fruit": "owoc", "vegetable": "warzywo", "fish": "ryba",
    "apple": "jabłko", "orange": "pomarańcza", "potato": "ziemniak", "salt": "sól",
    "sugar": "cukier", "oil": "olej", "butter": "masło", "cheese": "ser",
    "egg": "jajko", "rice": "ryż", "chicken": "kurczak", "beef": "wołowina",
    "pork": "wieprzowina", "soup": "zupa", "salad": "sałata", "plate": "talerz",
    "cup": "filiżanka", "glass": "szklanka", "bottle": "butelka", "spoon": "łyżka",
    "knife": "nóż", "fork": "widelec", "pot": "garnek", "pan": "patelnia",
    "tea": "herbata", "coffee": "kawa", "beer": "piwo", "wine": "wino",
    
    # Money
    "money": "pieniądze", "price": "cena", "cost": "koszt", "dollar": "dolar",
    "cent": "cent", "coin": "moneta", "bank": "bank", "payment": "płatność",
    
    # Work and Education
    "job": "praca", "work": "praca", "education": "edukacja", "knowledge": "wiedza",
    "thought": "myśl", "idea": "pomysł", "plan": "plan", "project": "projekt",
    
    # Adjectives - Basic
    "good": "dobry", "bad": "zły", "big": "duży", "small": "mały",
    "large": "duży", "little": "mały", "long": "długi", "short": "krótki",
    "high": "wysoki", "low": "niski", "tall": "wysoki", "deep": "głęboki",
    "wide": "szeroki", "narrow": "wąski", "thick": "gruby", "thin": "cienki",
    "heavy": "ciężki", "light": "lekki", "strong": "silny", "weak": "słaby",
    "fast": "szybki", "slow": "wolny", "quick": "szybki", "new": "nowy",
    "old": "stary", "young": "młody", "ancient": "starożytny", "modern": "nowoczesny",
    "clean": "czysty", "dirty": "brudny", "fresh": "świeży", "stale": "przedawniony",
    "hot": "gorący", "cold": "zimny", "warm": "ciepły", "cool": "chłodny",
    "wet": "mokry", "dry": "suchy", "bright": "jasny", "dark": "ciemny",
    "full": "pełny", "empty": "pusty", "rich": "bogaty", "poor": "biedny",
    
    # Adjectives - Emotional
    "happy": "szczęśliwy", "sad": "smutny", "glad": "rad", "sorry": "przepraszam",
    "angry": "gniewny", "calm": "spokojny", "afraid": "przerażony", "brave": "odważny",
    "kind": "miły", "cruel": "okrutny", "gentle": "delikatny", "rough": "surowy",
    "soft": "miękki", "hard": "twardy", "smooth": "gładki",
    
    # Adjectives - Appearance
    "beautiful": "piękny", "ugly": "brzydki", "pretty": "ładny", "handsome": "przystojny",
    "lovely": "miły", "terrible": "okropny", "wonderful": "wspaniały", "awful": "straszny",
    "fantastic": "fantastyczny", "horrible": "przerażający", "nice": "sympatyczny",
    "pleasant": "przyjemny", "rude": "niegrzeczny", "polite": "grzeczny",
    
    # Adjectives - Truth/Reality
    "honest": "szczery", "false": "fałszywy", "true": "prawdziwy", "real": "rzeczywisty",
    "fake": "podrobiony", "correct": "poprawny", "wrong": "zły", "right": "prawy",
    "left": "lewy", "smart": "mądry", "stupid": "głupi", "wise": "mądry", "foolish": "głupi",
    
    # Colors
    "red": "czerwony", "blue": "niebieski", "green": "zielony", "yellow": "żółty",
    "black": "czarny", "white": "biały", "gray": "szary", "brown": "brązowy",
    "pink": "różowy", "purple": "fioletowy", "orange": "pomarańczowy",
    
    # Sounds & Senses
    "loud": "głośny", "quiet": "cichy", "silent": "milczący", "noisy": "hałaśliwy",
    "sound": "dźwięk", "noise": "hałas", "voice": "głos", "music": "muzyka",
    
    # States
    "busy": "zajęty", "free": "wolny", "possible": "możliwy", "impossible": "niemożliwy",
    "lucky": "szczęśliwy", "unlucky": "pechowy", "safe": "bezpieczny", "dangerous": "niebezpieczny",
    "active": "aktywny", "lazy": "leniwy", "proud": "dumny", "humble": "pokorny",
    "serious": "poważny", "funny": "śmieszny", "silly": "głupi", "strange": "dziwny",
    "familiar": "znany", "weird": "dziwny", "normal": "normalny", "unusual": "niezwykły",
    "common": "pospolity", "rare": "rzadki", "famous": "sławny", "unknown": "nieznany",
    
    # Condition
    "broken": "zepsuty", "fixed": "naprawiony", "whole": "cały", "complete": "kompletny",
    "finished": "skończony", "ready": "gotowy", "prepared": "przygotowany",
    "easy": "łatwy", "difficult": "trudny", "hard": "trudny", "simple": "prosty",
    
    # Proximity/Position
    "near": "blisko", "far": "daleko", "close": "blisko", "distant": "odległy",
    "next": "następny", "last": "ostatni", "first": "pierwszy", "other": "inny",
    "same": "taki sam", "different": "inny", "equal": "równy", "opposite": "przeciwny",
    "similar": "podobny", "contrary": "sprzeczny",
    
    # Taste/Flavor
    "sweet": "słodki", "sour": "kwaśny", "bitter": "gorzki", "salty": "słony",
    "spicy": "ostry", "mild": "łagodny", "sharp": "ostry", "dull": "tępy",
    
    # Shape
    "round": "okrągły", "square": "kwadratowy", "flat": "płaski", "curved": "zakrzywiony",
    "straight": "prosty", "bent": "wygięty", "twisted": "skręcony",
    
    # Adverbs
    "very": "bardzo", "not": "nie", "so": "tak", "just": "właśnie", "only": "tylko",
    "also": "też", "too": "też", "as": "jako", "well": "dobrze", "better": "lepiej",
    "best": "najlepiej", "badly": "źle", "worse": "gorzej", "worst": "najgorzej",
    "slowly": "powoli", "quickly": "szybko", "fast": "szybko", "carefully": "ostrożnie",
    "quietly": "cicho", "loudly": "głośno", "softly": "miękko", "gently": "delikatnie",
    "easily": "łatwo", "hardly": "ledwie", "apparently": "najwyraźniej", "certainly": "na pewno",
    "definitely": "na pewno", "probably": "prawdopodobnie", "possibly": "możliwe", "maybe": "może",
    "perhaps": "być może", "surely": "wyraźnie", "truly": "prawdziwie", "really": "naprawdę",
    "actually": "właściwie", "indeed": "rzeczywiście", "practically": "praktycznie",
    "basically": "zasadniczo", "generally": "ogólnie", "usually": "zwykle", "often": "często",
    "sometimes": "czasami", "rarely": "rzadko", "seldom": "rzadko", "never": "nigdy",
    "always": "zawsze", "forever": "na zawsze", "constantly": "stale",
    "continually": "bez przerwy", "continuously": "bez przerwy", "regularly": "regularnie",
    "frequently": "często", "occasionally": "okazyjnie", "now": "teraz", "then": "wtedy",
    "here": "tutaj", "there": "tam", "everywhere": "wszędzie", "nowhere": "nigdzie",
    "backward": "do tyłu", "forward": "do przodu", "upward": "w górę", "downward": "w dół",
    "inside": "wewnątrz", "outside": "na zewnątrz", "above": "powyżej", "below": "poniżej",
    "over": "nad", "under": "pod", "together": "razem", "apart": "osobno",
    "alone": "sam", "along": "wzdłuż", "through": "poprzez", "across": "poprzez",
    "around": "dookoła", "about": "około", "among": "między", "between": "między",
    "beside": "obok", "behind": "za", "before": "przed", "after": "po",
    "during": "podczas", "while": "podczas", "when": "kiedy", "where": "gdzie",
    "why": "dlaczego", "how": "jak", "enough": "dość", "less": "mniej",
    "more": "więcej", "most": "większość", "least": "najmniej", "many": "wiele",
    "much": "dużo", "some": "kilka", "any": "jakikolwiek", "several": "kilka",
    "both": "obaj", "all": "wszyscy", "each": "każdy", "every": "każdy",
    "either": "każdy", "neither": "żaden", "quite": "dość", "rather": "raczej",
    "fairly": "dość", "pretty": "ładnie", "almost": "prawie", "nearly": "prawie",
    "exactly": "dokładnie", "precisely": "precyzyjnie", "roughly": "w przybliżeniu",
    "approximately": "w przybliżeniu", "especially": "szczególnie", "particularly": "szczególnie",
    "specifically": "konkretnie", "mainly": "głównie", "mostly": "głównie",
    "largely": "w dużym stopniu", "partly": "częściowo", "somewhat": "nieco",
    "somehow": "jakoś", "somewhere": "gdzieś", "barely": "ledwie", "scarcely": "ledwie",
    
    # Prepositions
    "in": "w", "on": "na", "at": "przy", "to": "do", "from": "z",
    "of": "z", "for": "dla", "with": "z", "by": "przez", "into": "do",
    "through": "poprzez", "before": "przed", "after": "po", "above": "ponad",
    "below": "poniżej", "between": "między", "under": "pod", "over": "nad",
    "off": "z", "out": "z", "up": "w górę", "down": "w dół",
    "around": "wokół", "across": "poprzez", "along": "wzdłuż", "behind": "za",
    "beside": "obok", "near": "blisko", "toward": "w kierunku", "away": "z dala",
    "inside": "wewnątrz", "outside": "na zewnątrz", "during": "podczas", "despite": "mimo",
    "except": "oprócz", "because": "ponieważ", "beyond": "poza", "within": "w ciągu",
    "throughout": "poprzez", "without": "bez", "plus": "plus", "minus": "minus",
    "like": "podobnie", "unlike": "inaczej", "since": "od", "until": "do",
    "till": "do", "than": "niż", "opposite": "przeciwnie", "contrary": "przeciwnie",
    "following": "następujący", "including": "włącznie", "excluding": "wyłącznie",
    
    # Conjunctions
    "and": "i", "but": "ale", "or": "lub", "nor": "ani", "since": "ponieważ",
    "while": "podczas", "if": "jeśli", "unless": "jeśli nie", "though": "chociaż",
    "although": "chociaż", "whereas": "natomiast", "otherwise": "inaczej",
    "however": "jednak", "therefore": "dlatego", "thus": "zatem", "hence": "stąd",
    "meanwhile": "tymczasem", "yet": "jednak", "so": "więc", "still": "jednak",
    "that": "że", "which": "który", "what": "co", "whenever": "kiedykolwiek",
    "wherever": "gdziekolwiek", "whoever": "ktokolwiek", "whatever": "cokolwiek",
    "then": "wtedy", "now": "teraz", "else": "inaczej", "provided": "pod warunkiem",
    
    # Communication
    "yes": "tak", "no": "nie", "maybe": "może", "please": "proszę",
    "thank": "dziękować", "sorry": "przepraszam", "hello": "cześć", "goodbye": "do widzenia",
    "hi": "cześć", "bye": "do widzenia", "okay": "w porządku", "alright": "w porządku",
    "sure": "oczywiście", "right": "dobrze", "understand": "rozumiem", "see": "widzę",
    "think": "myślę", "feel": "czuję", "want": "chcę", "need": "potrzebuję",
    "hope": "mam nadzieję", "wish": "życzę", "miss": "tęsknię", "forget": "zapominam",
    "recall": "przypomina", "remind": "przypominać", "listen": "słuchać",
    "call": "wołać", "shout": "krzyczę", "whisper": "szeptem", "sound": "dźwięk",
    "voice": "głos", "phrase": "fraza", "sentence": "zdanie", "question": "pytanie",
    "answer": "odpowiedź", "truth": "prawda", "lie": "kłamstwo", "name": "imię",
    "telephone": "telefon", "phone": "telefon", "message": "wiadomość",
    "draw": "rysować", "paint": "malować", "sign": "podpisuj", "count": "liczyć",
    "measure": "mierzyć", "weigh": "ważyć", "size": "rozmiar", "shape": "kształt",
    "form": "forma", "pattern": "wzór", "design": "projekt", "style": "styl",
    
    # Nature
    "air": "powietrze", "fire": "ogień", "earth": "ziemia", "animal": "zwierzę",
    "bird": "ptak", "insect": "insekt", "tree": "drzewo", "flower": "kwiat",
    "grass": "trawa", "plant": "roślina", "seed": "nasienie", "root": "korzeń",
    "stem": "łodyga", "branch": "gałąź", "leaf": "liść", "fruit": "owoc",
    "grain": "ziarno", "crop": "uprawy", "harvest": "żniwa", "farmer": "rolnik",
    "soil": "gleba", "ground": "ziemia", "dust": "kurz", "powder": "proszek",
    "sand": "piasek", "stone": "kamień", "rock": "skała", "mineral": "minerał",
    "metal": "metal", "steel": "stal", "coal": "węgiel",
    
    # Weather & Nature
    "weather": "pogoda", "rain": "deszcz", "snow": "śnieg", "wind": "wiatr",
    "storm": "burza", "thunder": "grzmot", "lightning": "błyskawica", "cloud": "chmura",
    "sun": "słońce", "moon": "księżyc", "star": "gwiazda", "sky": "niebo",
    
    # Abstract
    "thing": "rzecz", "something": "coś", "nothing": "nic", "everything": "wszystko",
    "anything": "cokolwiek", "matter": "sprawa", "subject": "temat", "reason": "powód",
    "cause": "przyczyna", "effect": "skutek", "result": "wynik", "problem": "problem",
    "solution": "rozwiązanie", "power": "moc", "strength": "siła", "weakness": "słabość",
    "health": "zdrowie", "illness": "choroba", "disease": "choroba", "medicine": "lekarka",
    "pain": "ból", "wound": "rana", "success": "sukces", "failure": "porażka",
    "victory": "zwycięstwo", "defeat": "porażka", "luck": "szczęście", "accident": "wypadek",
    "chance": "szansa", "fate": "los", "destiny": "przeznaczenie", "dream": "sen",
    "imagination": "wyobraźnia", "hope": "nadzieja", "fear": "strach", "love": "miłość",
    "hate": "nienawiść", "joy": "radość", "sadness": "smutek", "anger": "gniew",
    "peace": "pokój", "war": "wojna", "death": "śmierć", "life": "życie",
    "liberty": "wolność", "freedom": "wolność", "justice": "sprawiedliwość",
}

# Count missing words
missing_count = 0
for word in english_words:
    if word not in translations:
        missing_count += 1

print(f"Total English words: {len(english_words)}")
print(f"Words with translations: {len(english_words) - missing_count}")
print(f"Words without translations: {missing_count}")
print(f"Unique translations in dictionary: {len(translations)}")

# Create list of translation pairs
translation_pairs = []
for english_word in english_words:
    polish = translations.get(english_word, "[Brak tłumaczenia]")
    translation_pairs.append({
        "english": english_word,
        "polish": polish
    })

# Save to file
data = {"english_polish_1000": translation_pairs}
with open('english_polish_1000_words.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\nFile created successfully: english_polish_1000_words.json")
print(f"\nFirst 20 pairs:")
for pair in translation_pairs[:20]:
    print(f"'{pair['english']}' -> '{pair['polish']}'")
