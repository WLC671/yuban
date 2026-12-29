# -*- coding: utf-8 -*-
"""百语匣翻译 · 内置专有名词精确对照表（地名 / 人名 / 机构名 / 国名）。

背景：离线词典只覆盖课程语料；用户输入「Sarajevo」这类专有名词时，
未命中词典会落到联网机翻，机翻可能给出逐音节劣质音译（如「塞拉耶佛」）。
这里内置一批高频专有名词的权威中文译名，翻译页在词典查找之后、
联网翻译之前优先精确匹配（大小写不敏感、忽略首尾标点）。

结构：键 = 归一化原文（小写、去重音符号可选），值 = {各语言译名}，
其中 zh 为权威中文译名（以新华社译名室 / 权威工具书为准）。
"""

# 归一化：小写 + 去掉常见变音符号，便于 "Sarajevo" / "sarajevo" / "Saràjevo" 都能命中
def _norm(s):
    out = s.lower()
    for a, b in (("à", "a"), ("á", "a"), ("â", "a"), ("ã", "a"), ("ä", "a"),
                 ("å", "a"), ("é", "e"), ("è", "e"), ("ê", "e"), ("ë", "e"),
                 ("í", "i"), ("ì", "i"), ("î", "i"), ("ï", "i"), ("ó", "o"),
                 ("ò", "o"), ("ô", "o"), ("ö", "o"), ("ú", "u"), ("ù", "u"),
                 ("û", "u"), ("ü", "u"), ("ç", "c"), ("ñ", "n"), ("ß", "ss"),
                 ("ø", "o"), ("æ", "ae"), ("ł", "l"), ("ž", "z"), ("š", "s"),
                 ("č", "c"), ("ć", "c"), ("đ", "d"), ("ā", "a"), ("ē", "e"),
                 ("ī", "i"), ("ō", "o"), ("ū", "u"), ("ý", "y")):
        out = out.replace(a, b)
    return out


# 原文（供不同语言输入都能命中）→ 中文权威译名 + 英文标准名
# 这里以「英语输入 → 中文输出」为主，同时收录原文对应的多语言译名，
# 使「法语 Sarajevo → 中文」等方向也能命中。
PROPER_NOUNS = {
    # —— 国名 / 首都 ——
    "sarajevo": {"zh": "萨拉热窝", "en": "Sarajevo"},
    "belgrade": {"zh": "贝尔格莱德", "en": "Belgrade"},
    "zagreb": {"zh": "萨格勒布", "en": "Zagreb"},
    "ljubljana": {"zh": "卢布尔雅那", "en": "Ljubljana"},
    "skopje": {"zh": "斯科普里", "en": "Skopje"},
    "podgorica": {"zh": "波德戈里察", "en": "Podgorica"},
    "tirana": {"zh": "地拉那", "en": "Tirana"},
    "pristina": {"zh": "普里什蒂纳", "en": "Pristina"},
    "kiev": {"zh": "基辅", "en": "Kyiv"},
    "kyiv": {"zh": "基辅", "en": "Kyiv"},
    "minsk": {"zh": "明斯克", "en": "Minsk"},
    "vilnius": {"zh": "维尔纽斯", "en": "Vilnius"},
    "riga": {"zh": "里加", "en": "Riga"},
    "tallinn": {"zh": "塔林", "en": "Tallinn"},
    "helsinki": {"zh": "赫尔辛基", "en": "Helsinki"},
    "reykjavik": {"zh": "雷克雅未克", "en": "Reykjavík"},
    "oslo": {"zh": "奥斯陆", "en": "Oslo"},
    "stockholm": {"zh": "斯德哥尔摩", "en": "Stockholm"},
    "copenhagen": {"zh": "哥本哈根", "en": "Copenhagen"},
    "amsterdam": {"zh": "阿姆斯特丹", "en": "Amsterdam"},
    "brussels": {"zh": "布鲁塞尔", "en": "Brussels"},
    "vienna": {"zh": "维也纳", "en": "Vienna"},
    "bern": {"zh": "伯尔尼", "en": "Bern"},
    "lisbon": {"zh": "里斯本", "en": "Lisbon"},
    "madrid": {"zh": "马德里", "en": "Madrid"},
    "barcelona": {"zh": "巴塞罗那", "en": "Barcelona"},
    "paris": {"zh": "巴黎", "en": "Paris"},
    "london": {"zh": "伦敦", "en": "London"},
    "dublin": {"zh": "都柏林", "en": "Dublin"},
    "edinburgh": {"zh": "爱丁堡", "en": "Edinburgh"},
    "berlin": {"zh": "柏林", "en": "Berlin"},
    "munich": {"zh": "慕尼黑", "en": "Munich"},
    "rome": {"zh": "罗马", "en": "Rome"},
    "milan": {"zh": "米兰", "en": "Milan"},
    "venice": {"zh": "威尼斯", "en": "Venice"},
    "florence": {"zh": "佛罗伦萨", "en": "Florence"},
    "naples": {"zh": "那不勒斯", "en": "Naples"},
    "athens": {"zh": "雅典", "en": "Athens"},
    "istanbul": {"zh": "伊斯坦布尔", "en": "Istanbul"},
    "moscow": {"zh": "莫斯科", "en": "Moscow"},
    "st petersburg": {"zh": "圣彼得堡", "en": "Saint Petersburg"},
    "warsaw": {"zh": "华沙", "en": "Warsaw"},
    "prague": {"zh": "布拉格", "en": "Prague"},
    "budapest": {"zh": "布达佩斯", "en": "Budapest"},
    "bucharest": {"zh": "布加勒斯特", "en": "Bucharest"},
    "sofia": {"zh": "索非亚", "en": "Sofia"},
    "tokyo": {"zh": "东京", "en": "Tokyo"},
    "osaka": {"zh": "大阪", "en": "Osaka"},
    "seoul": {"zh": "首尔", "en": "Seoul"},
    "beijing": {"zh": "北京", "en": "Beijing"},
    "shanghai": {"zh": "上海", "en": "Shanghai"},
    "bangkok": {"zh": "曼谷", "en": "Bangkok"},
    "hanoi": {"zh": "河内", "en": "Hanoi"},
    "new delhi": {"zh": "新德里", "en": "New Delhi"},
    "mumbai": {"zh": "孟买", "en": "Mumbai"},
    "islamabad": {"zh": "伊斯兰堡", "en": "Islamabad"},
    "kabul": {"zh": "喀布尔", "en": "Kabul"},
    "tehran": {"zh": "德黑兰", "en": "Tehran"},
    "baghdad": {"zh": "巴格达", "en": "Baghdad"},
    "damascus": {"zh": "大马士革", "en": "Damascus"},
    "jerusalem": {"zh": "耶路撒冷", "en": "Jerusalem"},
    "cairo": {"zh": "开罗", "en": "Cairo"},
    "washington": {"zh": "华盛顿", "en": "Washington"},
    "new york": {"zh": "纽约", "en": "New York"},
    "los angeles": {"zh": "洛杉矶", "en": "Los Angeles"},
    "san francisco": {"zh": "旧金山", "en": "San Francisco"},
    "toronto": {"zh": "多伦多", "en": "Toronto"},
    "sydney": {"zh": "悉尼", "en": "Sydney"},
    "melbourne": {"zh": "墨尔本", "en": "Melbourne"},
    "auckland": {"zh": "奥克兰", "en": "Auckland"},
    "wellington": {"zh": "惠灵顿", "en": "Wellington"},
    "buenos aires": {"zh": "布宜诺斯艾利斯", "en": "Buenos Aires"},
    "rio de janeiro": {"zh": "里约热内卢", "en": "Rio de Janeiro"},
    "sao paulo": {"zh": "圣保罗", "en": "São Paulo"},
    "mexico city": {"zh": "墨西哥城", "en": "Mexico City"},
    # —— 著名城市 / 地名 ——
    "geneva": {"zh": "日内瓦", "en": "Geneva"},
    "zurich": {"zh": "苏黎世", "en": "Zurich"},
    "monaco": {"zh": "摩纳哥", "en": "Monaco"},
    "luxembourg": {"zh": "卢森堡", "en": "Luxembourg"},
    "kiev oblast": {"zh": "基辅州", "en": "Kyiv Oblast"},
    # —— 人名 ——
    "shakespeare": {"zh": "莎士比亚", "en": "Shakespeare"},
    "einstein": {"zh": "爱因斯坦", "en": "Einstein"},
    "newton": {"zh": "牛顿", "en": "Newton"},
    "darwin": {"zh": "达尔文", "en": "Darwin"},
    "napoleon": {"zh": "拿破仑", "en": "Napoleon"},
    "beethoven": {"zh": "贝多芬", "en": "Beethoven"},
    "mozart": {"zh": "莫扎特", "en": "Mozart"},
    "da vinci": {"zh": "达·芬奇", "en": "da Vinci"},
    "picasso": {"zh": "毕加索", "en": "Picasso"},
    "tesla": {"zh": "特斯拉", "en": "Tesla"},
    "curie": {"zh": "居里", "en": "Curie"},
    "marx": {"zh": "马克思", "en": "Marx"},
    "freud": {"zh": "弗洛伊德", "en": "Freud"},
    # —— 机构 / 组织 ——
    "united nations": {"zh": "联合国", "en": "United Nations"},
    "european union": {"zh": "欧洲联盟", "en": "European Union"},
    "nato": {"zh": "北大西洋公约组织", "en": "NATO"},
    "unesco": {"zh": "联合国教科文组织", "en": "UNESCO"},
    "who": {"zh": "世界卫生组织", "en": "World Health Organization"},
    "world bank": {"zh": "世界银行", "en": "World Bank"},
    "red cross": {"zh": "红十字会", "en": "Red Cross"},
    "olympics": {"zh": "奥林匹克运动会", "en": "Olympic Games"},
    "world cup": {"zh": "世界杯", "en": "World Cup"},
    # —— 著名景点 / 建筑 ——
    "eiffel tower": {"zh": "埃菲尔铁塔", "en": "Eiffel Tower"},
    "statue of liberty": {"zh": "自由女神像", "en": "Statue of Liberty"},
    "great wall": {"zh": "长城", "en": "Great Wall"},
    "colosseum": {"zh": "罗马斗兽场", "en": "Colosseum"},
    "taj mahal": {"zh": "泰姬陵", "en": "Taj Mahal"},
    "pyramids": {"zh": "金字塔", "en": "Pyramids"},
    "niagara falls": {"zh": "尼亚加拉瀑布", "en": "Niagara Falls"},
    # —— 河海山川 ——
    "amazon river": {"zh": "亚马孙河", "en": "Amazon River"},
    "nile": {"zh": "尼罗河", "en": "Nile"},
    "mississippi": {"zh": "密西西比河", "en": "Mississippi"},
    "danube": {"zh": "多瑙河", "en": "Danube"},
    "rhine": {"zh": "莱茵河", "en": "Rhine"},
    "everest": {"zh": "珠穆朗玛峰", "en": "Mount Everest"},
    "mt everest": {"zh": "珠穆朗玛峰", "en": "Mount Everest"},
    "alps": {"zh": "阿尔卑斯山", "en": "Alps"},
    "himalayas": {"zh": "喜马拉雅山", "en": "Himalayas"},
    "andes": {"zh": "安第斯山脉", "en": "Andes"},
    "sahara": {"zh": "撒哈拉沙漠", "en": "Sahara"},
}

# 归一化后的键（前端也做同样的归一化后查表）
NORM_PROPER = {_norm(k): v for k, v in PROPER_NOUNS.items()}


def lookup(text):
    """按归一化原文查专有名词，命中返回 {zh, en}，否则 None。"""
    return NORM_PROPER.get(_norm(text.strip()))


if __name__ == "__main__":
    print("专有名词条目数：", len(NORM_PROPER))
    for q in ["Sarajevo", "sarajevo", "Einstein", "Eiffel Tower", "New York"]:
        r = lookup(q)
        print(q, "->", r["zh"] if r else "未命中")
