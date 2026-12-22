# بيانات محطات مترو القاهرة (الخطوط 1، 2، 3 بالتفريعتين) مع إحداثيات تقريبية للـ Heuristic

LINES = {
    "الخط الأول": [
        "حلوان", "عين حلوان", "جامعة حلوان", "وادي حوف", "حدائق حلوان",
        "المعصرة", "طرة الأسمنت", "كوتسيكا", "طرة البلد", "ثكنات المعادي",
        "المعادي", "حدائق المعادي", "دار السلام", "الزهراء", "مار جرجس",
        "الملك الصالح", "السيدة زينب", "سعد زغلول", "السادات", "جمال عبدالناصر",
        "أحمد عرابي", "الشهداء", "غمرة", "الدمرداش", "منشية الصدر",
        "كوبري القبة", "حمامات القبة", "سراي القبة", "حدائق الزيتون", "حلمية الزيتون",
        "المطرية", "عين شمس", "عزبة النخل", "المرج", "المرج الجديدة"
    ],
    "الخط الثاني": [
        "شبرا الخيمة", "كلية الزراعة", "المظلات", "الخلفاوي", "سانت تريزا",
        "روض الفرج", "مسرة", "الشهداء", "العتبة", "محمد نجيب",
        "السادات", "الأوبرا", "الدقي", "البحوث", "جامعة القاهرة",
        "فيصل", "الجيزة", "أم المصريين", "ساقية مكي", "المنيب"
    ],
    "الخط الثالث": [
        "عدلي منصور", "الهايكستب", "عمر بن الخطاب", "قباء", "هشام بركات",
        "النزهة", "نادي الشمس", "ألف مسكن", "ميدان هليوبوليس", "هارون",
        "الأهرام", "كلية البنات", "الاستاد", "أرض المعارض", "العباسية",
        "عبده باشا", "الجيش", "باب الشعرية", "العتبة", "جمال عبدالناصر",
        "ماسبيرو", "صفاء حجازي", "الكيت كات"
    ],
    # تفريعة الخط الثالث (محور روض الفرج)
    "الخط الثالث - روض الفرج": [
        "الكيت كات", "السودان", "إمبابة", "البوهي",
        "القومية العربية", "الطريق الدائري", "محور روض الفرج"
    ],
    # تفريعة الخط الثالث (جامعة القاهرة)
    "الخط الثالث - جامعة القاهرة": [
        "الكيت كات", "التوفيقية", "وادي النيل", "جامعة الدول العربية",
        "بولاق الدكرور", "جامعة القاهرة"
    ]
}

# إحداثيات تقريبية (x, y) لحساب المسافة الإقليدية (Heuristic)
COORDINATES = {}
for i, st in enumerate(LINES["الخط الأول"]):
    COORDINATES[st] = (0, i)

for i, st in enumerate(LINES["الخط الثاني"]):
    if st not in COORDINATES:
        COORDINATES[st] = (i - 8, 18)

for i, st in enumerate(LINES["الخط الثالث"]):
    if st not in COORDINATES:
        COORDINATES[st] = (18 - i, 20)

for i, st in enumerate(LINES["الخط الثالث - روض الفرج"]):
    if st not in COORDINATES:
        COORDINATES[st] = (-4, 21 + i)

for i, st in enumerate(LINES["الخط الثالث - جامعة القاهرة"]):
    if st not in COORDINATES:
        COORDINATES[st] = (-4, 20 - i)

# ضبط إحداثيات المحطات التبادلية بدقة نسبية
COORDINATES["السادات"] = (0, 18)
COORDINATES["جمال عبدالناصر"] = (0, 19)
COORDINATES["الشهداء"] = (0, 21)
COORDINATES["العتبة"] = (1, 19.5)
COORDINATES["الكيت كات"] = (-4, 20)
COORDINATES["جامعة القاهرة"] = (-4, 15)


def build_graph():
    """بناء الـ Graph بحيث كل عقدة تكون (اسم المحطة، اسم الخط) لحساب وقت التبديل بدقة"""
    graph = {}
    station_to_lines = {}

    for line_name, stations in LINES.items():
        for i, station in enumerate(stations):
            node = (station, line_name)
            graph.setdefault(node, [])
            station_to_lines.setdefault(station, []).append(line_name)

            # توصيل المحطة بالمحطة السابقة والتالية على نفس الخط (متوسط 2 دقيقة)
            if i > 0:
                prev_node = (stations[i - 1], line_name)
                graph[node].append((prev_node, 2))
            if i < len(stations) - 1:
                next_node = (stations[i + 1], line_name)
                graph[node].append((next_node, 2))

    # توصيل المحطات التبادلية بين الخطوط المختلفة (متوسط 5 دقائق للتبديل)
    for station, lines in station_to_lines.items():
        if len(lines) > 1:
            for l1 in lines:
                for l2 in lines:
                    if l1 != l2:
                        graph[(station, l1)].append(((station, l2), 5))

    return graph, station_to_lines


def get_all_stations():
    all_st = set()
    for stations in LINES.values():
        all_st.update(stations)
    return sorted(list(all_st))