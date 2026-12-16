from difflib import get_close_matches


SKILL_ALIASES = {
    # Программирование
    "python": "Python",
    "питон": "Python",
    "пайтон": "Python",

    "java": "Java",
    "джава": "Java",
    "ява": "Java",

    "javascript": "JavaScript",
    "java script": "JavaScript",
    "js": "JavaScript",
    "джаваскрипт": "JavaScript",
    "джс": "JavaScript",

    "typescript": "TypeScript",
    "ts": "TypeScript",
    "тайпскрипт": "TypeScript",

    "c": "C",
    "язык си": "C",

    "c++": "C++",
    "cpp": "C++",
    "си++": "C++",
    "си плюс плюс": "C++",

    "c#": "C#",
    "c sharp": "C#",
    "си шарп": "C#",

    "go": "Go",
    "golang": "Go",
    "голанг": "Go",

    "rust": "Rust",
    "раст": "Rust",

    "kotlin": "Kotlin",
    "котлин": "Kotlin",

    "swift": "Swift",
    "свифт": "Swift",

    "php": "PHP",
    "пхп": "PHP",

    "ruby": "Ruby",
    "руби": "Ruby",

    "r": "R",
    "язык r": "R",

    "sql": "SQL",
    "эскьюэль": "SQL",
    "скуль": "SQL",

    "dart": "Dart",
    "дарт": "Dart",

    "matlab": "MATLAB",
    "матлаб": "MATLAB",

    "scratch": "Scratch",
    "скретч": "Scratch",

    "1c:enterprise": "1C:Enterprise",
    "1с": "1C:Enterprise",
    "1c": "1C:Enterprise",
    "1с предприятие": "1C:Enterprise",

    "html": "HTML",
    "хтмл": "HTML",

    "css": "CSS",
    "цсс": "CSS",

    "react": "React",
    "react js": "React",
    "реакт": "React",

    "vue.js": "Vue.js",
    "vue": "Vue.js",
    "vue js": "Vue.js",
    "вью": "Vue.js",

    "angular": "Angular",
    "ангуляр": "Angular",

    "node.js": "Node.js",
    "node": "Node.js",
    "node js": "Node.js",
    "нода": "Node.js",

    "django": "Django",
    "джанго": "Django",

    "flutter": "Flutter",
    "флаттер": "Flutter",

    "unity": "Unity",
    "юнити": "Unity",

    "unreal engine": "Unreal Engine",
    "ue": "Unreal Engine",
    "анрил": "Unreal Engine",

    # IT-инструменты и технологии
    "git": "Git",
    "гит": "Git",

    "linux": "Linux",
    "линукс": "Linux",

    "bash": "Bash",
    "баш": "Bash",

    "docker": "Docker",
    "докер": "Docker",

    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",
    "кубернетес": "Kubernetes",
    "кубер": "Kubernetes",

    "computer networking": "Computer Networking",
    "компьютерные сети": "Computer Networking",

    "cybersecurity basics": "Cybersecurity Basics",
    "кибербезопасность": "Cybersecurity Basics",
    "инфобез": "Cybersecurity Basics",

    "software testing": "Software Testing",
    "тестирование по": "Software Testing",
    "qa": "Software Testing",

    "algorithms and data structures": "Algorithms and Data Structures",
    "алгоритмы": "Algorithms and Data Structures",
    "алгосы": "Algorithms and Data Structures",

    "arduino": "Arduino",
    "ардуино": "Arduino",

    "wordpress": "WordPress",
    "вордпресс": "WordPress",

    "prompt engineering": "Prompt Engineering",
    "промптинг": "Prompt Engineering",
    "промпт-инжиниринг": "Prompt Engineering",

    # Данные и офис
    "data analysis": "Data Analysis",
    "анализ данных": "Data Analysis",
    "аналитика данных": "Data Analysis",

    "machine learning": "Machine Learning",
    "ml": "Machine Learning",
    "машинное обучение": "Machine Learning",

    "data visualization": "Data Visualization",
    "визуализация данных": "Data Visualization",
    "датавиз": "Data Visualization",

    "excel": "Excel",
    "эксель": "Excel",

    "google sheets": "Google Sheets",
    "гугл таблицы": "Google Sheets",

    "power bi": "Power BI",
    "powerbi": "Power BI",
    "пауэр би": "Power BI",

    "tableau": "Tableau",
    "табло": "Tableau",

    "microsoft word": "Microsoft Word",
    "word": "Microsoft Word",
    "ворд": "Microsoft Word",

    "powerpoint": "PowerPoint",
    "повер поинт": "PowerPoint",
    "пауэрпоинт": "PowerPoint",

    "notion": "Notion",
    "ноушен": "Notion",

    # Языки
    "english": "English",
    "английский": "English",
    "английский язык": "English",
    "англ": "English",
    "англ яз": "English",

    "russian": "Russian",
    "русский": "Russian",
    "русский язык": "Russian",
    "рки": "Russian",

    "german": "German",
    "немецкий": "German",
    "немецкий язык": "German",
    "deutsch": "German",

    "french": "French",
    "французский": "French",
    "французский язык": "French",
    "français": "French",

    "spanish": "Spanish",
    "испанский": "Spanish",
    "испанский язык": "Spanish",
    "español": "Spanish",

    "italian": "Italian",
    "итальянский": "Italian",
    "italiano": "Italian",

    "portuguese": "Portuguese",
    "португальский": "Portuguese",
    "português": "Portuguese",

    "dutch": "Dutch",
    "нидерландский": "Dutch",
    "голландский": "Dutch",
    "nederlands": "Dutch",

    "greek": "Greek",
    "греческий": "Greek",
    "греческий язык": "Greek",
    "новогреческий": "Greek",
    "ελληνικά": "Greek",

    "finnish": "Finnish",
    "финский": "Finnish",
    "suomi": "Finnish",

    "swedish": "Swedish",
    "шведский": "Swedish",
    "svenska": "Swedish",

    "norwegian": "Norwegian",
    "норвежский": "Norwegian",
    "norsk": "Norwegian",

    "danish": "Danish",
    "датский": "Danish",
    "dansk": "Danish",

    "icelandic": "Icelandic",
    "исландский": "Icelandic",

    "estonian": "Estonian",
    "эстонский": "Estonian",
    "eesti": "Estonian",

    "latvian": "Latvian",
    "латышский": "Latvian",

    "lithuanian": "Lithuanian",
    "литовский": "Lithuanian",

    "polish": "Polish",
    "польский": "Polish",
    "polski": "Polish",

    "czech": "Czech",
    "чешский": "Czech",
    "čeština": "Czech",

    "slovak": "Slovak",
    "словацкий": "Slovak",

    "hungarian": "Hungarian",
    "венгерский": "Hungarian",
    "magyar": "Hungarian",

    "romanian": "Romanian",
    "румынский": "Romanian",
    "молдавский": "Romanian",
    "română": "Romanian",

    "bulgarian": "Bulgarian",
    "болгарский": "Bulgarian",

    "serbian": "Serbian",
    "сербский": "Serbian",

    "croatian": "Croatian",
    "хорватский": "Croatian",

    "bosnian": "Bosnian",
    "боснийский": "Bosnian",

    "slovenian": "Slovenian",
    "словенский": "Slovenian",

    "macedonian": "Macedonian",
    "македонский": "Macedonian",

    "albanian": "Albanian",
    "албанский": "Albanian",

    "ukrainian": "Ukrainian",
    "украинский": "Ukrainian",

    "belarusian": "Belarusian",
    "белорусский": "Belarusian",

    "georgian": "Georgian",
    "грузинский": "Georgian",

    "armenian": "Armenian",
    "армянский": "Armenian",

    "azerbaijani": "Azerbaijani",
    "азербайджанский": "Azerbaijani",

    "kazakh": "Kazakh",
    "казахский": "Kazakh",

    "uzbek": "Uzbek",
    "узбекский": "Uzbek",

    "kyrgyz": "Kyrgyz",
    "киргизский": "Kyrgyz",
    "кыргызский": "Kyrgyz",

    "tajik": "Tajik",
    "таджикский": "Tajik",

    "turkmen": "Turkmen",
    "туркменский": "Turkmen",

    "tatar": "Tatar",
    "татарский": "Tatar",

    "bashkir": "Bashkir",
    "башкирский": "Bashkir",

    "chechen": "Chechen",
    "чеченский": "Chechen",

    "turkish": "Turkish",
    "турецкий": "Turkish",
    "türkçe": "Turkish",

    "arabic": "Arabic",
    "арабский": "Arabic",

    "hebrew": "Hebrew",
    "иврит": "Hebrew",

    "persian": "Persian",
    "персидский": "Persian",
    "фарси": "Persian",
    "farsi": "Persian",

    "urdu": "Urdu",
    "урду": "Urdu",

    "hindi": "Hindi",
    "хинди": "Hindi",

    "bengali": "Bengali",
    "бенгальский": "Bengali",
    "bangla": "Bengali",

    "punjabi": "Punjabi",
    "панджаби": "Punjabi",
    "пенджабский": "Punjabi",

    "marathi": "Marathi",
    "маратхи": "Marathi",

    "tamil": "Tamil",
    "тамильский": "Tamil",

    "telugu": "Telugu",
    "телугу": "Telugu",

    "nepali": "Nepali",
    "непальский": "Nepali",

    "chinese (mandarin)": "Chinese (Mandarin)",
    "chinese": "Chinese (Mandarin)",
    "mandarin": "Chinese (Mandarin)",
    "китайский": "Chinese (Mandarin)",
    "китайский язык": "Chinese (Mandarin)",
    "мандарин": "Chinese (Mandarin)",
    "путунхуа": "Chinese (Mandarin)",

    "chinese (cantonese)": "Chinese (Cantonese)",
    "cantonese": "Chinese (Cantonese)",
    "кантонский": "Chinese (Cantonese)",

    "japanese": "Japanese",
    "японский": "Japanese",

    "korean": "Korean",
    "корейский": "Korean",

    "mongolian": "Mongolian",
    "монгольский": "Mongolian",

    "vietnamese": "Vietnamese",
    "вьетнамский": "Vietnamese",

    "thai": "Thai",
    "тайский": "Thai",

    "indonesian": "Indonesian",
    "индонезийский": "Indonesian",
    "bahasa indonesia": "Indonesian",

    "malay": "Malay",
    "малайский": "Malay",

    "filipino": "Filipino",
    "филиппинский": "Filipino",
    "тагальский": "Filipino",
    "tagalog": "Filipino",

    "khmer": "Khmer",
    "кхмерский": "Khmer",

    "burmese": "Burmese",
    "бирманский": "Burmese",

    "swahili": "Swahili",
    "суахили": "Swahili",

    "amharic": "Amharic",
    "амхарский": "Amharic",

    "hausa": "Hausa",
    "хауса": "Hausa",

    "afrikaans": "Afrikaans",
    "африкаанс": "Afrikaans",

    "catalan": "Catalan",
    "каталанский": "Catalan",

    "basque": "Basque",
    "баскский": "Basque",

    "irish": "Irish",
    "ирландский": "Irish",
    "gaeilge": "Irish",

    "welsh": "Welsh",
    "валлийский": "Welsh",

    "yiddish": "Yiddish",
    "идиш": "Yiddish",

    "latin": "Latin",
    "латынь": "Latin",
    "латинский": "Latin",

    "ancient greek": "Ancient Greek",
    "древнегреческий": "Ancient Greek",

    "esperanto": "Esperanto",
    "эсперанто": "Esperanto",

    "russian sign language": "Russian Sign Language",
    "ржя": "Russian Sign Language",
    "русский жестовый язык": "Russian Sign Language",

    "american sign language": "American Sign Language",
    "asl": "American Sign Language",
    "американский жестовый язык": "American Sign Language",

    "international sign": "International Sign",
    "международный жестовый язык": "International Sign",

    # Дизайн
    "ux/ui design": "UX/UI Design",
    "ux ui": "UX/UI Design",
    "ui/ux": "UX/UI Design",
    "ux ui design": "UX/UI Design",
    "ux/ui дизайн": "UX/UI Design",
    "дизайн интерфейсов": "UX/UI Design",

    "graphic design": "Graphic Design",
    "графический дизайн": "Graphic Design",
    "графдизайн": "Graphic Design",

    "figma": "Figma",
    "фигма": "Figma",

    "canva": "Canva",
    "канва": "Canva",

    "adobe photoshop": "Adobe Photoshop",
    "photoshop": "Adobe Photoshop",
    "фотошоп": "Adobe Photoshop",

    "adobe illustrator": "Adobe Illustrator",
    "illustrator": "Adobe Illustrator",
    "адоб иллюстратор": "Adobe Illustrator",

    "blender": "Blender",
    "блендер": "Blender",

    "3d modeling": "3D Modeling",
    "3d моделирование": "3D Modeling",
    "трехмерное моделирование": "3D Modeling",
    "трёхмерное моделирование": "3D Modeling",

    "autocad": "AutoCAD",
    "автокад": "AutoCAD",

    "interior design": "Interior Design",
    "дизайн интерьера": "Interior Design",

    "typography": "Typography",
    "типографика": "Typography",

    # Творчество и медиа
    "drawing": "Drawing",
    "рисование": "Drawing",
    "рисунок": "Drawing",

    "watercolor painting": "Watercolor Painting",
    "акварель": "Watercolor Painting",

    "digital painting": "Digital Painting",
    "цифровая живопись": "Digital Painting",
    "диджитал арт": "Digital Painting",

    "illustration": "Illustration",
    "иллюстрация": "Illustration",

    "calligraphy": "Calligraphy",
    "каллиграфия": "Calligraphy",

    "photography": "Photography",
    "фотография": "Photography",

    "photo editing": "Photo Editing",
    "обработка фото": "Photo Editing",
    "ретушь": "Photo Editing",

    "video editing": "Video Editing",
    "видеомонтаж": "Video Editing",
    "монтаж видео": "Video Editing",

    "animation": "Animation",
    "анимация": "Animation",

    "creative writing": "Creative Writing",
    "писательское мастерство": "Creative Writing",

    "acting": "Acting",
    "актерское мастерство": "Acting",
    "актёрское мастерство": "Acting",

    "knitting": "Knitting",
    "вязание": "Knitting",

    "embroidery": "Embroidery",
    "вышивка": "Embroidery",

    "sewing": "Sewing",
    "шитье": "Sewing",
    "шитьё": "Sewing",

    "pottery": "Pottery",
    "гончарное дело": "Pottery",
    "керамика": "Pottery",

    # Музыка
    "singing": "Singing",
    "пение": "Singing",
    "вокал": "Singing",

    "guitar": "Guitar",
    "гитара": "Guitar",

    "bass guitar": "Bass Guitar",
    "бас-гитара": "Bass Guitar",
    "бас": "Bass Guitar",

    "ukulele": "Ukulele",
    "укулеле": "Ukulele",

    "piano": "Piano",
    "пианино": "Piano",
    "фортепиано": "Piano",
    "фоно": "Piano",

    "violin": "Violin",
    "скрипка": "Violin",

    "drums": "Drums",
    "барабаны": "Drums",
    "ударные": "Drums",

    "flute": "Flute",
    "флейта": "Flute",

    "music theory": "Music Theory",
    "теория музыки": "Music Theory",
    "сольфеджио": "Music Theory",

    "songwriting": "Songwriting",
    "написание песен": "Songwriting",

    "music production": "Music Production",
    "создание битов": "Music Production",
    "битмейкинг": "Music Production",

    "djing": "DJing",
    "диджеинг": "DJing",

    # Бизнес
    "marketing": "Marketing",
    "маркетинг": "Marketing",

    "smm": "SMM",
    "смм": "SMM",

    "seo": "SEO",
    "сео": "SEO",

    "targeted advertising": "Targeted Advertising",
    "таргет": "Targeted Advertising",
    "таргетированная реклама": "Targeted Advertising",

    "copywriting": "Copywriting",
    "копирайтинг": "Copywriting",

    "sales": "Sales",
    "продажи": "Sales",

    "project management": "Project Management",
    "управление проектами": "Project Management",

    "accounting basics": "Accounting Basics",
    "бухгалтерия": "Accounting Basics",
    "бухучет": "Accounting Basics",
    "бухучёт": "Accounting Basics",

    "personal budgeting": "Personal Budgeting",
    "личный бюджет": "Personal Budgeting",

    "business planning": "Business Planning",
    "бизнес-планирование": "Business Planning",

    # Коммуникация
    "public speaking": "Public Speaking",
    "публичные выступления": "Public Speaking",
    "ораторское искусство": "Public Speaking",

    "negotiation": "Negotiation",
    "переговоры": "Negotiation",

    "presentation skills": "Presentation Skills",
    "навыки презентации": "Presentation Skills",

    "job interview preparation": "Job Interview Preparation",
    "подготовка к собеседованию": "Job Interview Preparation",

    "resume writing": "Resume Writing",
    "составление резюме": "Resume Writing",

    "academic writing": "Academic Writing",
    "академическое письмо": "Academic Writing",

    "conflict resolution": "Conflict Resolution",
    "разрешение конфликтов": "Conflict Resolution",

    # Школьные и вузовские предметы
    "algebra": "Algebra",
    "алгебра": "Algebra",

    "geometry": "Geometry",
    "геометрия": "Geometry",

    "calculus": "Calculus",
    "матанализ": "Calculus",
    "матан": "Calculus",

    "linear algebra": "Linear Algebra",
    "линейная алгебра": "Linear Algebra",
    "линал": "Linear Algebra",

    "discrete mathematics": "Discrete Mathematics",
    "дискретная математика": "Discrete Mathematics",
    "дискретка": "Discrete Mathematics",

    "probability theory": "Probability Theory",
    "теория вероятностей": "Probability Theory",
    "тервер": "Probability Theory",

    "statistics": "Statistics",
    "статистика": "Statistics",
    "матстат": "Statistics",

    "physics": "Physics",
    "физика": "Physics",

    "chemistry": "Chemistry",
    "химия": "Chemistry",

    "biology": "Biology",
    "биология": "Biology",

    "human anatomy": "Human Anatomy",
    "анатомия": "Human Anatomy",

    "geography": "Geography",
    "география": "Geography",

    "history": "History",
    "история": "History",

    "social studies": "Social Studies",
    "обществознание": "Social Studies",

    "literature": "Literature",
    "литература": "Literature",

    "economics": "Economics",
    "экономика": "Economics",

    "law basics": "Law Basics",
    "основы права": "Law Basics",

    "psychology": "Psychology",
    "психология": "Psychology",

    "philosophy": "Philosophy",
    "философия": "Philosophy",

    "technical drawing": "Technical Drawing",
    "черчение": "Technical Drawing",

    # Практические навыки
    "cooking": "Cooking",
    "готовка": "Cooking",
    "кулинария": "Cooking",

    "baking": "Baking",
    "выпечка": "Baking",

    "barista skills": "Barista Skills",
    "бариста": "Barista Skills",
    "приготовление кофе": "Barista Skills",

    "gardening": "Gardening",
    "садоводство": "Gardening",
    "огородничество": "Gardening",

    "houseplant care": "Houseplant Care",
    "уход за растениями": "Houseplant Care",

    "home repair": "Home Repair",
    "домашний ремонт": "Home Repair",

    "woodworking": "Woodworking",
    "столярное дело": "Woodworking",

    "electronics soldering": "Electronics Soldering",
    "пайка": "Electronics Soldering",

    "bicycle repair": "Bicycle Repair",
    "ремонт велосипедов": "Bicycle Repair",

    "makeup": "Makeup",
    "макияж": "Makeup",

    "hairstyling": "Hairstyling",
    "прически": "Hairstyling",
    "причёски": "Hairstyling",
    "укладка волос": "Hairstyling",

    "manicure": "Manicure",
    "маникюр": "Manicure",

    "first aid": "First Aid",
    "первая помощь": "First Aid",

    "touch typing": "Touch Typing",
    "слепая печать": "Touch Typing",

    "dog training": "Dog Training",
    "дрессировка собак": "Dog Training",

    # Спорт и движение
    "running": "Running",
    "бег": "Running",

    "strength training": "Strength Training",
    "силовые тренировки": "Strength Training",

    "stretching": "Stretching",
    "растяжка": "Stretching",
    "стретчинг": "Stretching",

    "yoga": "Yoga",
    "йога": "Yoga",

    "pilates": "Pilates",
    "пилатес": "Pilates",

    "swimming": "Swimming",
    "плавание": "Swimming",

    "cycling": "Cycling",
    "велоспорт": "Cycling",

    "skiing": "Skiing",
    "лыжи": "Skiing",

    "snowboarding": "Snowboarding",
    "сноуборд": "Snowboarding",

    "ice skating": "Ice Skating",
    "коньки": "Ice Skating",

    "skateboarding": "Skateboarding",
    "скейтбординг": "Skateboarding",
    "скейт": "Skateboarding",

    "football": "Football",
    "футбол": "Football",

    "basketball": "Basketball",
    "баскетбол": "Basketball",

    "volleyball": "Volleyball",
    "волейбол": "Volleyball",

    "tennis": "Tennis",
    "теннис": "Tennis",
    "большой теннис": "Tennis",

    "table tennis": "Table Tennis",
    "настольный теннис": "Table Tennis",
    "пинг-понг": "Table Tennis",

    "badminton": "Badminton",
    "бадминтон": "Badminton",

    "boxing": "Boxing",
    "бокс": "Boxing",

    "chess": "Chess",
    "шахматы": "Chess",

    "dancing": "Dancing",
    "танцы": "Dancing",
}

SKILL_LABELS = {
    # Программирование
    "Python": "Python",
    "Java": "Java",
    "JavaScript": "JavaScript",
    "TypeScript": "TypeScript",
    "C": "C",
    "C++": "C++",
    "C#": "C#",
    "Go": "Go",
    "Rust": "Rust",
    "Kotlin": "Kotlin",
    "Swift": "Swift",
    "PHP": "PHP",
    "Ruby": "Ruby",
    "R": "R",
    "SQL": "SQL",
    "Dart": "Dart",
    "MATLAB": "MATLAB",
    "Scratch": "Scratch",
    "1C:Enterprise": "1С:Предприятие",
    "HTML": "HTML",
    "CSS": "CSS",
    "React": "React",
    "Vue.js": "Vue.js",
    "Angular": "Angular",
    "Node.js": "Node.js",
    "Django": "Django",
    "Flutter": "Flutter",
    "Unity": "Unity",
    "Unreal Engine": "Unreal Engine",

    # IT-инструменты и технологии
    "Git": "Git",
    "Linux": "Linux",
    "Bash": "Bash",
    "Docker": "Docker",
    "Kubernetes": "Kubernetes",
    "Computer Networking": "Компьютерные сети",
    "Cybersecurity Basics": "Основы кибербезопасности",
    "Software Testing": "Тестирование ПО",
    "Algorithms and Data Structures": "Алгоритмы и структуры данных",
    "Arduino": "Arduino",
    "WordPress": "WordPress",
    "Prompt Engineering": "Промпт-инжиниринг",

    # Данные и офис
    "Data Analysis": "Анализ данных",
    "Machine Learning": "Машинное обучение",
    "Data Visualization": "Визуализация данных",
    "Excel": "Excel",
    "Google Sheets": "Google Таблицы",
    "Power BI": "Power BI",
    "Tableau": "Tableau",
    "Microsoft Word": "Microsoft Word",
    "PowerPoint": "PowerPoint",
    "Notion": "Notion",

    # Языки
    "English": "Английский язык",
    "Russian": "Русский язык",
    "German": "Немецкий язык",
    "French": "Французский язык",
    "Spanish": "Испанский язык",
    "Italian": "Итальянский язык",
    "Portuguese": "Португальский язык",
    "Dutch": "Нидерландский язык",
    "Greek": "Греческий язык",
    "Finnish": "Финский язык",
    "Swedish": "Шведский язык",
    "Norwegian": "Норвежский язык",
    "Danish": "Датский язык",
    "Icelandic": "Исландский язык",
    "Estonian": "Эстонский язык",
    "Latvian": "Латышский язык",
    "Lithuanian": "Литовский язык",
    "Polish": "Польский язык",
    "Czech": "Чешский язык",
    "Slovak": "Словацкий язык",
    "Hungarian": "Венгерский язык",
    "Romanian": "Румынский язык",
    "Bulgarian": "Болгарский язык",
    "Serbian": "Сербский язык",
    "Croatian": "Хорватский язык",
    "Bosnian": "Боснийский язык",
    "Slovenian": "Словенский язык",
    "Macedonian": "Македонский язык",
    "Albanian": "Албанский язык",
    "Ukrainian": "Украинский язык",
    "Belarusian": "Белорусский язык",
    "Georgian": "Грузинский язык",
    "Armenian": "Армянский язык",
    "Azerbaijani": "Азербайджанский язык",
    "Kazakh": "Казахский язык",
    "Uzbek": "Узбекский язык",
    "Kyrgyz": "Киргизский язык",
    "Tajik": "Таджикский язык",
    "Turkmen": "Туркменский язык",
    "Tatar": "Татарский язык",
    "Bashkir": "Башкирский язык",
    "Chechen": "Чеченский язык",
    "Turkish": "Турецкий язык",
    "Arabic": "Арабский язык",
    "Hebrew": "Иврит",
    "Persian": "Персидский язык (фарси)",
    "Urdu": "Урду",
    "Hindi": "Хинди",
    "Bengali": "Бенгальский язык",
    "Punjabi": "Панджаби",
    "Marathi": "Маратхи",
    "Tamil": "Тамильский язык",
    "Telugu": "Телугу",
    "Nepali": "Непальский язык",
    "Chinese (Mandarin)": "Китайский язык (мандарин)",
    "Chinese (Cantonese)": "Китайский язык (кантонский)",
    "Japanese": "Японский язык",
    "Korean": "Корейский язык",
    "Mongolian": "Монгольский язык",
    "Vietnamese": "Вьетнамский язык",
    "Thai": "Тайский язык",
    "Indonesian": "Индонезийский язык",
    "Malay": "Малайский язык",
    "Filipino": "Филиппинский язык",
    "Khmer": "Кхмерский язык",
    "Burmese": "Бирманский язык",
    "Swahili": "Суахили",
    "Amharic": "Амхарский язык",
    "Hausa": "Хауса",
    "Afrikaans": "Африкаанс",
    "Catalan": "Каталанский язык",
    "Basque": "Баскский язык",
    "Irish": "Ирландский язык",
    "Welsh": "Валлийский язык",
    "Yiddish": "Идиш",
    "Latin": "Латинский язык",
    "Ancient Greek": "Древнегреческий язык",
    "Esperanto": "Эсперанто",
    "Russian Sign Language": "Русский жестовый язык",
    "American Sign Language": "Американский жестовый язык",
    "International Sign": "Международный жестовый язык",

    # Дизайн
    "UX/UI Design": "UX/UI-дизайн",
    "Graphic Design": "Графический дизайн",
    "Figma": "Figma",
    "Canva": "Canva",
    "Adobe Photoshop": "Adobe Photoshop",
    "Adobe Illustrator": "Adobe Illustrator",
    "Blender": "Blender",
    "3D Modeling": "3D-моделирование",
    "AutoCAD": "AutoCAD",
    "Interior Design": "Дизайн интерьера",
    "Typography": "Типографика",

    # Творчество и медиа
    "Drawing": "Рисование",
    "Watercolor Painting": "Акварельная живопись",
    "Digital Painting": "Цифровая живопись",
    "Illustration": "Иллюстрация",
    "Calligraphy": "Каллиграфия",
    "Photography": "Фотография",
    "Photo Editing": "Обработка фото",
    "Video Editing": "Видеомонтаж",
    "Animation": "Анимация",
    "Creative Writing": "Писательское мастерство",
    "Acting": "Актёрское мастерство",
    "Knitting": "Вязание",
    "Embroidery": "Вышивка",
    "Sewing": "Шитьё",
    "Pottery": "Гончарное дело",

    # Музыка
    "Singing": "Пение",
    "Guitar": "Гитара",
    "Bass Guitar": "Бас-гитара",
    "Ukulele": "Укулеле",
    "Piano": "Фортепиано",
    "Violin": "Скрипка",
    "Drums": "Ударные",
    "Flute": "Флейта",
    "Music Theory": "Теория музыки",
    "Songwriting": "Написание песен",
    "Music Production": "Создание музыки (битмейкинг)",
    "DJing": "Диджеинг",

    # Бизнес
    "Marketing": "Маркетинг",
    "SMM": "SMM",
    "SEO": "SEO",
    "Targeted Advertising": "Таргетированная реклама",
    "Copywriting": "Копирайтинг",
    "Sales": "Продажи",
    "Project Management": "Управление проектами",
    "Accounting Basics": "Основы бухгалтерии",
    "Personal Budgeting": "Личный бюджет",
    "Business Planning": "Бизнес-планирование",

    # Коммуникация
    "Public Speaking": "Публичные выступления",
    "Negotiation": "Переговоры",
    "Presentation Skills": "Навыки презентации",
    "Job Interview Preparation": "Подготовка к собеседованию",
    "Resume Writing": "Составление резюме",
    "Academic Writing": "Академическое письмо",
    "Conflict Resolution": "Разрешение конфликтов",

    # Школьные и вузовские предметы
    "Algebra": "Алгебра",
    "Geometry": "Геометрия",
    "Calculus": "Математический анализ",
    "Linear Algebra": "Линейная алгебра",
    "Discrete Mathematics": "Дискретная математика",
    "Probability Theory": "Теория вероятностей",
    "Statistics": "Статистика",
    "Physics": "Физика",
    "Chemistry": "Химия",
    "Biology": "Биология",
    "Human Anatomy": "Анатомия человека",
    "Geography": "География",
    "History": "История",
    "Social Studies": "Обществознание",
    "Literature": "Литература",
    "Economics": "Экономика",
    "Law Basics": "Основы права",
    "Psychology": "Психология",
    "Philosophy": "Философия",
    "Technical Drawing": "Черчение",

    # Практические навыки
    "Cooking": "Кулинария",
    "Baking": "Выпечка",
    "Barista Skills": "Приготовление кофе (бариста)",
    "Gardening": "Садоводство",
    "Houseplant Care": "Уход за комнатными растениями",
    "Home Repair": "Домашний ремонт",
    "Woodworking": "Столярное дело",
    "Electronics Soldering": "Пайка электроники",
    "Bicycle Repair": "Ремонт велосипедов",
    "Makeup": "Макияж",
    "Hairstyling": "Укладка волос и причёски",
    "Manicure": "Маникюр",
    "First Aid": "Первая помощь",
    "Touch Typing": "Слепая печать",
    "Dog Training": "Дрессировка собак",

    # Спорт и движение
    "Running": "Бег",
    "Strength Training": "Силовые тренировки",
    "Stretching": "Растяжка",
    "Yoga": "Йога",
    "Pilates": "Пилатес",
    "Swimming": "Плавание",
    "Cycling": "Велоспорт",
    "Skiing": "Лыжи",
    "Snowboarding": "Сноуборд",
    "Ice Skating": "Катание на коньках",
    "Skateboarding": "Скейтбординг",
    "Football": "Футбол",
    "Basketball": "Баскетбол",
    "Volleyball": "Волейбол",
    "Tennis": "Большой теннис",
    "Table Tennis": "Настольный теннис",
    "Badminton": "Бадминтон",
    "Boxing": "Бокс",
    "Chess": "Шахматы",
    "Dancing": "Танцы",
}

def get_skill_label(skill_name: str) -> str:
    return SKILL_LABELS.get(skill_name, skill_name)

def normalize_skill_name(value: str) -> str | None:
    normalized_value = " ".join(value.casefold().replace(".", " ").split())
    return SKILL_ALIASES.get(normalized_value)

def suggest_skill_name(value: str) -> str | None:
    normalized_value = " ".join(
        value.casefold().replace(".", " ").split()
    )

    normalized_aliases = {
        " ".join(alias.casefold().replace(".", " ").split()): skill_name
        for alias, skill_name in SKILL_ALIASES.items()
    }

    matches = get_close_matches(
        normalized_value,
        normalized_aliases,
        n=1,
        cutoff=0.72,
    )

    if not matches:
        return None

    return normalized_aliases[matches[0]]