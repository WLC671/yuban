# -*- coding: utf-8 -*-
"""语法阶梯：每门语言 12 级，从语序一路走到复合句。

为什么要"阶梯"而不是每个单元写一段说明：
  1. 语法点会复用（否定、疑问在几十个单元里都要反复提），写一次能省几百条文案；
  2. 学习者看到的顺序是稳定的——每 2~3 个单元上一个台阶，而不是东一句西一句；
  3. 说明只用中文和英文两句，其余界面语言回退英文，不会出现"某语言缺文案"的空洞。

用法：ladder(lang) 返回 [(zh说明, en说明), ...]，_grammar_card() 按单元号取一级。
"""

LADDER = {}

# 12 级的话题顺序（所有语言一致）：语序 → 名词修饰 → 否定 → 疑问 →
# 现在/进行 → 代词与格 → 方位介词 → 过去 → 形容词副词 → 情态 → 比较 → 复合句
LADDER["en"] = [
    ("英语基本语序是「主语＋动词＋宾语」，和中文一致：I eat bread.",
     "English word order is subject + verb + object, the same as Chinese: I eat bread."),
    ("可数名词单数前要加 a/an，特指用 the；复数一般加 -s：a book, the book, two books.",
     "Singular countable nouns take a/an, specific ones take the; plurals usually add -s."),
    ("否定用 don't / doesn't + 动词原形：I don't eat meat.",
     "Negate with don't / doesn't + base verb: I don't eat meat."),
    ("一般疑问句把助动词提到句首：Do you eat rice? 特殊疑问词放最前：Where do you live?",
     "Yes-no questions move the auxiliary to the front; question words come first."),
    ("现在进行时 be + 动词-ing，表示此刻正在做：I am eating.",
     "Present continuous: be + -ing for something happening now."),
    ("人称代词有主格和宾格：I/me, he/him；动词只有第三人称单数加 -s。",
     "Pronouns have subject and object forms; verbs only change in the 3rd person singular."),
    ("介词决定方位：in the room, on the table, at home, next to the door.",
     "Prepositions carry location: in, on, at, next to."),
    ("过去时一般加 -ed，不规则动词要单独记：I worked / I ate.",
     "Past tense usually adds -ed; irregular verbs must be memorized."),
    ("形容词放在名词前，副词修饰动词通常放后面：a red apple / eat slowly.",
     "Adjectives go before nouns; adverbs usually follow the verb."),
    ("情态动词 can / must / should 后面跟动词原形：I can swim.",
     "Modals (can, must, should) take the base verb."),
    ("比较级加 -er 或用 more，最高级加 -est 或 most：bigger than, the biggest.",
     "Comparatives with -er/more, superlatives with -est/most."),
    ("用 and / but / because / when 把两个句子连起来，就成了复合句。",
     "Link clauses with and, but, because, when to build longer sentences."),
]

LADDER["zh"] = [
    ("中文语序是「主语＋动词＋宾语」，时间词放在动词前：我明天去北京。",
     "Chinese order is subject + verb + object; time words go before the verb."),
    ("名词没有复数变化，数量靠「数词＋量词」：三本书、两个人。",
     "Nouns don't inflect for plural; use number + measure word."),
    ("否定用「不」（现在、习惯）和「没」（过去、完成）：我不吃辣。",
     "Negate with 不 for present or habit, 没 for past or completion."),
    ("疑问最简单是句尾加「吗」，或用「什么 / 哪儿 / 谁」提问，语序不变。",
     "Add 吗 at the end, or use 什么 / 哪儿 / 谁 — word order stays the same."),
    ("「在 / 正在 + 动词」表示正在进行：我在吃饭。",
     "在 / 正在 + verb marks an action in progress."),
    ("人称代词不分格；所属关系用「的」：我的书。",
     "Pronouns don't change form; 的 marks possession."),
    ("方位用「在……里 / 上 / 下」：书在桌子上。",
     "Location with 在……里 / 上 / 下."),
    ("「了」表示完成，「过」表示经历过：我吃了 / 我去过。",
     "了 marks completion, 过 marks past experience."),
    ("形容词直接放名词前，加「的」更自然；程度用「很」：红色的苹果。",
     "Adjectives go before nouns, often with 的; 很 marks degree."),
    ("能愿动词「能 / 会 / 想 / 要」放在主要动词前：我会游泳。",
     "Modal verbs (能 / 会 / 想 / 要) precede the main verb."),
    ("比较用「比」：他比我高；最高级用「最」。",
     "Compare with 比; superlative with 最."),
    ("用「因为……所以……」「虽然……但是……」把分句连起来。",
     "Link clauses with 因为……所以, 虽然……但是."),
]

LADDER["ja"] = [
    ("日语是「主语＋宾语＋动词」，动词永远放在句尾。",
     "Japanese is subject–object–verb: the verb always comes last."),
    ("名词后用助词表示身份：これは本です；数量用「数词＋量词」，如二冊、三人。",
     "Nouns take です; quantity uses number + counter, e.g. 二冊, 三人."),
    ("否定：动词用「〜ません」，名词用「〜じゃない」。",
     "Negation: ません for verbs, じゃない for nouns."),
    ("疑问只在句尾加「か」，语序一点都不变。",
     "Add か at the end; word order does not change."),
    ("「〜ています」表示正在做或持续的状态：食べています。",
     "〜ています marks an ongoing action or state."),
    ("助词是骨架：は（主题）、が（主语）、を（宾语）、に（方向、时间）。",
     "Particles are the skeleton: は topic, が subject, を object, に direction."),
    ("方位用「に」表存在、「で」表动作发生地：部屋にいる / 駅で会う。",
     "に for existence, で for where an action happens."),
    ("过去时：动词「〜ました」，形容词「〜かった」。",
     "Past: ました for verbs, かった for adjectives."),
    ("形容词分两类：い形容词直接接名词，な形容词要加「な」。",
     "Two adjective types: い直接修饰名词, な needs な."),
    ("「〜たい」表示想，「〜ことができる」表示能，都接在动词后。",
     "〜たい for wanting, 〜ことができる for ability."),
    ("比较用「A は B より…」：日本の夏はタイより涼しい。",
     "Compare with A は B より…"),
    ("用「〜から」「〜けど」「〜とき」把两个句子接起来。",
     "Connect clauses with から, けど, とき."),
]

LADDER["ko"] = [
    ("韩语语序是「主语＋宾语＋动词」，动词在句尾。",
     "Korean is subject–object–verb: the verb ends the sentence."),
    ("名词后加助词：은/는（主题）、이/가（主语）、을/를（宾语）。",
     "Particles: 은/는 topic, 이/가 subject, 을/를 object."),
    ("否定在动词前加「안」，或句尾用「지 않다」：안 먹어요.",
     "Negate with 안 before the verb, or 지 않다 at the end."),
    ("疑问句语序不变，句尾语调上扬或加「까 / 요」。",
     "Questions keep word order; rising intonation or 까 / 요."),
    ("现在进行用「고 있다」：먹고 있다（正在吃）。",
     "Progressive with 고 있다."),
    ("敬语：动词加「시」，正式场合句尾用「습니다 / ㅂ니다」。",
     "Honorific 시; formal endings 습니다 / ㅂ니다."),
    ("方位用「에」（存在、方向）和「에서」（动作发生地）：집에 / 학교에서.",
     "에 for existence or destination, 에서 for where an action happens."),
    ("过去时在词干后加「았 / 었」：먹었어요.",
     "Past with 았 / 었 after the stem."),
    ("形容词也能直接修饰名词：큰 집（大房子）。",
     "Adjectives modify nouns directly."),
    ("「고 싶다」表示想，「수 있다」表示能。",
     "고 싶다 for wanting, 수 있다 for ability."),
    ("比较用「보다」：A가 B보다 크다.",
     "Compare with 보다."),
    ("用「그래서」「지만」「때」把句子接起来。",
     "Link clauses with 그래서, 지만, 때."),
]

LADDER["es"] = [
    ("语序是「主语＋动词＋宾语」，形容词一般放在名词后面：casa blanca。",
     "Subject + verb + object; adjectives usually follow the noun."),
    ("名词分阴阳性，冠词要跟着变：el libro / la casa / los libros.",
     "Nouns are masculine or feminine; articles agree."),
    ("否定在动词前加 no：No como carne.",
     "Negation: no before the verb."),
    ("疑问句用 ¿…? 包起来，语序常常不用变：¿Hablas español?",
     "Questions use ¿…? and often keep the same word order."),
    ("现在进行 estar + 副动词：Estoy comiendo.",
     "Progressive: estar + -ndo."),
    ("主语代词常常省略，动词变位已经说明人称：hablo（我说）。",
     "Subject pronouns are usually dropped; verb endings show the person."),
    ("方位用 en / sobre / debajo de / al lado de：en la mesa.",
     "Location with en, sobre, debajo de, al lado de."),
    ("过去时有两套：完成时 he comido（今天做的）和简单过去 comí（过去的）。",
     "Two pasts: perfect he comido and preterite comí."),
    ("形容词要与名词的性、数一致：casas blancas.",
     "Adjectives agree in gender and number."),
    ("情态用 poder / querer + 不定式：Puedo nadar.",
     "poder / querer + infinitive."),
    ("比较：más … que；最高级 el más …。",
     "Comparisons: más … que; superlative el más …."),
    ("用 y / pero / porque / cuando 连接从句。",
     "Link clauses with y, pero, porque, cuando."),
]

LADDER["de"] = [
    ("主句动词固定在第二位，简单句看起来是「主＋动＋宾」。",
     "In main clauses the verb sits in second position."),
    ("名词都有性别和格，冠词跟着变：der / die / das，复数 die。",
     "Nouns have gender and case; articles agree: der / die / das."),
    ("否定用 nicht（否定动作、形容词）和 kein（否定名词）。",
     "Negate with nicht for verbs/adjectives, kein for nouns."),
    ("一般疑问句把动词提到句首：Trinkst du Tee?",
     "Yes-no questions put the verb first."),
    ("现在进行用「动词 + gerade」，日常更多直接用现在时。",
     "Use present tense; add gerade for emphasis."),
    ("人称代词有格：ich / mich / mir；正式称呼一律用 Sie。",
     "Pronouns decline; use Sie formally."),
    ("方位介词要配格：in der Küche（三格，在哪里）、auf den Tisch（四格，去哪里）。",
     "Two-way prepositions take dative for place, accusative for direction."),
    ("过去常用 haben / sein + 过去分词：Ich habe gegessen.",
     "Perfect tense: haben / sein + past participle."),
    ("形容词放在名词前要加词尾：ein rotes Auto.",
     "Adjectives before nouns take endings."),
    ("情态动词占第二位，动词原形放句尾：Ich kann gut schwimmen.",
     "Modal in second position, infinitive at the end."),
    ("比较：größer als；最高级 am größten。",
     "Comparative with -er als; superlative am …sten."),
    ("从句里动词要放最后：weil ich müde bin.",
     "In subordinate clauses the verb goes last."),
]

LADDER["yue"] = [
    ("粤语语序和普通话一样：主语＋动词＋宾语，时间词放动词前。",
     "Cantonese word order matches Mandarin: subject + verb + object."),
    ("名词没有复数变化，数量用「数词＋量词」：三本书。",
     "No plural inflection; use number + measure word."),
    ("否定用「唔」（现在）和「冇」（没有、没做过）：我唔食辣。",
     "唔 negates the present; 冇 means not have or never did."),
    ("疑问句尾加「吗 / 呀」，或用「咩 / 边度」提问。",
     "Add 吗 / 呀 at the end, or ask with 咩 / 边度."),
    ("「喺度 + 动词」表示正在做：我喺度食饭。",
     "喺度 + verb marks an action in progress."),
    ("代词：我 / 你 / 佢，复数加「哋」；所属用「嘅」。",
     "Plurals add 哋; possession with 嘅."),
    ("方位用「喺……入面 / 上面」：书喺枱上面。",
     "Location with 喺……入面 / 上面."),
    ("完成用「咗」，经历用「过」：我食咗饭 / 我去过。",
     "咗 marks completion, 过 marks past experience."),
    ("形容词放名词前加「嘅」：靓嘅衫；程度用「好」。",
     "Adjectives take 嘅 before nouns; 好 marks degree."),
    ("「识 / 想 / 要 / 可以」放动词前：我识游水。",
     "Modals (识 / 想 / 要 / 可以) precede the verb."),
    ("比较用「过」：佢高过我。",
     "Compare with 过."),
    ("用「因为……所以」「虽然……但系」连接分句。",
     "Link clauses with 因为……所以, 虽然……但系."),
]

LADDER["fr"] = [
    ("语序是「主语＋动词＋宾语」，多数形容词放在名词后面：une maison blanche。",
     "Subject + verb + object; most adjectives follow the noun."),
    ("名词有阴阳性和单复数，冠词要一致：le livre / la maison / les livres.",
     "Nouns have gender and number; articles agree."),
    ("否定用 ne … pas 把动词夹在中间：Je ne mange pas de viande.",
     "Negation: ne … pas around the verb."),
    ("疑问可以用 Est-ce que 开头，也可以主谓倒装：Parles-tu français ?",
     "Questions with Est-ce que, or by inverting subject and verb."),
    ("现在进行 être en train de + 不定式；日常直接用现在时也可以。",
     "Progressive: être en train de + infinitive."),
    ("代词有重读形式：je / moi, tu / toi；动词变位已经表明人称。",
     "Pronouns have stressed forms; verb endings show the person."),
    ("方位用 dans / sur / sous / à côté de：sur la table.",
     "Location with dans, sur, sous, à côté de."),
    ("过去用 avoir / être + 过去分词：J'ai mangé.",
     "Passé composé: avoir / être + past participle."),
    ("形容词要跟名词的性数一致：des fleurs blanches.",
     "Adjectives agree in gender and number."),
    ("情态动词 pouvoir / vouloir + 不定式。",
     "Modals pouvoir / vouloir + infinitive."),
    ("比较：plus … que；最高级 le plus …。",
     "Comparisons: plus … que; superlative le plus …."),
    ("用 et / mais / parce que / quand 连接从句。",
     "Link clauses with et, mais, parce que, quand."),
]

LADDER["ru"] = [
    ("语序比较自由，但常用「主语＋动词＋宾语」，新信息放句尾。",
     "Word order is flexible; new information tends to go last."),
    ("名词有性、数、六个格，词尾随句子功能变化：книга / книгу.",
     "Nouns have gender, number and six cases; endings change with function."),
    ("否定用 не 放在动词前：Я не ем мясо.",
     "Negate with не before the verb."),
    ("疑问可以只靠语调，也可以加 ли 或疑问词。",
     "Questions by intonation, with ли, or with question words."),
    ("动词分体：未完成体表过程（читать），完成体表结果（прочитать）。",
     "Verbs have aspect: imperfective for process, perfective for result."),
    ("代词也有格：я / меня / мне。",
     "Pronouns decline by case: я / меня / мне."),
    ("方位用 в / на + 前置格：в комнате, на столе.",
     "Location with в / на + prepositional case."),
    ("过去时按性别加 -л / -ла / -ло：я читал, она читала.",
     "Past tense agrees with gender: -л / -ла."),
    ("形容词要与名词的性、数、格一致：красивая девушка.",
     "Adjectives agree in gender, number and case."),
    ("情态用 мочь / хотеть + 不定式：Я могу плавать.",
     "мочь / хотеть + infinitive."),
    ("比较：больше чем；最高级 самый …。",
     "Comparisons: больше чем; superlative самый …."),
    ("用 и / но / потому что / когда 连接从句。",
     "Link clauses with и, но, потому что, когда."),
]



# —— 活动语言（阿伊努 / 壮 / 苗 / 侗 / 土家）的语法台阶 ——
# 每门 8 级，内容按该语言真实语序与结构写，不套英语模板。
LADDER["tji"] = [
    ("土家语是「主语＋宾语＋动词」的语序，和汉语相反：arniev anxngair ov.（妈妈 弟弟 背）",
     "Tujia puts the verb last: subject + object + verb. arniev anxngair ov = mother carries younger brother."),
    ("名词中心词在前，计数量词放名词后面：名词 + 数词 + 量词。",
     "The noun comes first, then the number and classifier: noun + numeral + classifier."),
    ("形容词放在名词后面修饰名词，和汉语「小牛」的顺序相反。",
     "Adjectives follow the noun they modify, unlike Chinese."),
    ("否定词放在动词前面；「我没有」用否定词 + 动词。",
     "The negative word goes before the verb."),
    ("疑问句靠句末语气词和升调，语序不变，动词的位置也不提前。",
     "Questions keep the same word order and rely on a sentence-final particle and rising intonation."),
    ("人称代词：ngaf 我、nif 你、kof 他；领属关系用「人称 + 的 + 名词」。",
     "Pronouns: ngaf I, nif you, kof he/she; possession is possessor + 的 + noun."),
    ("声调字母写在韵母后面，不能省略：x 高平、r 低降、v 高降、f 中升。",
     "The tone letter follows the final and must be written: x high level, r low falling, v high falling, f rising."),
    ("时间词放在句首，动词保持句末：arniev 在等。",
     "Time words come first and the verb stays at the end of the sentence."),
]

LADDER["za"] = [
    ("壮语是「主语＋动词＋宾语」的语序：Gou gyaez mwngz.（我爱你）",
     "Zhuang is subject + verb + object: Gou gyaez mwngz = I love you."),
    ("名词中心词在前，修饰语在后：ranz gou 我家、raemx ndei 好水。",
     "The head noun comes before its modifier: noun + adjective/possessor."),
    ("否定用 mbouj 放在动词前：Gou mbouj ndei.（我不好）",
     "Negation: mbouj + verb."),
    ("一般疑问句在句末加 ma：Mwngz ndei ma?（你好吗？）",
     "Yes-no questions add ma at the end."),
    ("量词放在数词和名词之间，数词不能直接修饰名词。",
     "A classifier stands between the numeral and the noun."),
    ("人称代词：gou 我、mwngz 你、de 他；领属「名词 + 人称」：ranz gou 我家。",
     "Pronouns: gou I, mwngz you, de he/she; possession is noun + pronoun."),
    ("处所用 youq（在）放在动词前：De youq ranz.（他在家）",
     "Location uses youq before the verb."),
    ("疑问词不提前，留在它原来的位置：Mwngz bae gizlawz?（你去哪里？）",
     "Question words stay in place instead of moving to the front."),
]

LADDER["hea"] = [
    ("苗语（黔东）是「主语＋动词＋宾语」：Wil nongx gad.（我吃饭）",
     "Qiandong Miao is subject + verb + object: Wil nongx gad = I eat a meal."),
    ("名词修饰语通常跟在中心词后面，领属语后置。",
     "Modifiers and possessors generally follow the head noun."),
    ("否定用 ax 放在动词前：Wil ax mongl.（我不去）",
     "Negation: ax + verb."),
    ("疑问句靠句末语气词和语调，常用 ma 结尾。",
     "Questions are marked by sentence-final particles and intonation."),
    ("数词和量词放在名词后，量词不能省。",
     "Numeral + classifier follow the noun."),
    ("人称代词：wil 我、mongx 你、nenx 他；动词不随人称变化。",
     "Pronouns: wil I, mongx you, nenx he/she; verbs do not change for person."),
    ("niangb 表示「在、有」：Wil niangb zaid.（我在家）",
     "niangb expresses existence or location."),
    ("双宾语顺序是「动词 + 人 + 物」：baib mongx dlob benx dud（送你四本书）。",
     "With two objects: verb + person + thing."),
]

LADDER["kmc"] = [
    ("侗语是「主语＋动词＋宾语」：Yaoc jil kgoux.（我吃饭）",
     "Kam is subject + verb + object: Yaoc jil kgoux = I eat rice."),
    ("名词中心词在前，修饰语在后：yanc yaoc 我家。",
     "Head noun first, modifier after it."),
    ("否定用 gueec 放在动词前：Yaoc gueec bail.（我不去）",
     "Negation: gueec + verb."),
    ("疑问靠句末语气词或语调，语序不变。",
     "Questions keep word order and use final particles or intonation."),
    ("数词后面要跟量词，量词修饰名词。",
     "Numerals take classifiers before nouns."),
    ("人称代词：yaoc 我、nyac 你、maoh 他，动词不变位。",
     "Pronouns: yaoc I, nyac you, maoh he/she; verbs do not inflect."),
    ("处所用助词放在名词前，动词居中。",
     "Location uses a preposition before the noun."),
    ("连动句按动作先后排列，不用连接词：bail 去、mal 来。",
     "Serial verbs follow the order of the actions."),
]

LADDER["ain"] = [
    ("阿伊努语基本语序是「主语＋宾语＋动词」：クアニ アイヌ ク ネ（我是阿伊努人）",
     "Ainu word order is subject + object + verb."),
    ("修饰语放在被修饰名词前面，名词后接格助词表示主语、宾语、处所。",
     "Modifiers precede the noun; case particles follow nouns."),
    ("否定用 ソモ：ソモ ピㇼカ（不好、不太好）。",
     "Negation uses somo."),
    ("疑问在句末加 ヤ 并用升调：イワンケ ヤ（你好吗？）",
     "Questions add ya at the end with rising intonation."),
    ("动词常以前缀表示人称：ク= 表示第一人称，エ= 表示第二人称。",
     "Verbs take person prefixes: ku= for I, e= for you."),
    ("代词：クアニ 我、エアニ 你；指示词 タン 这、ネア 那。",
     "Pronouns kuani / eani; demonstratives tan / nea."),
    ("数词放在名词前，数字和量词连用。",
     "Numerals precede the noun."),
    ("并列和从句靠动词的连接形、助词衔接，句尾谓语保持在最后。",
     "Clauses are linked with connective verb forms and particles; the predicate stays last."),
]


# ===== 活动语言补到的第 9-12 级：时间、体标记、正反问、连动 =====
LADDER["za"] += [
    ("时间词放句首或动词前，不加介词：Ngoenzcog gou bae ranz.（明天我回家）",
     "Time words stand at the start or before the verb without a preposition."),
    ("领属和修饰都用「中心词 + 修饰语」：ranz gou 我家、buh nding 红衣服。",
     "Possession and modification put the modifier after the head noun."),
    ("句末 lo 表示已经发生或出现变化：Gou daengz ranz lo.（我到家了）",
     "Sentence-final lo marks a completed action or a change of state."),
    ("连动式按动作先后排列，通常后一动作接 bae（去）：Gou byaij bae hagdangz.",
     "Serial verbs follow the order of actions; bae 'go' often follows another verb."),
]

LADDER["hea"] += [
    ("程度副词 hsat 放形容词前，wat 放句末表示「很、极」：Hnaib nongd seil wat.",
     "hsat precedes the adjective; wat at the end means 'very / extremely'."),
    ("句末 yangx 表示完成或状态已经变化：Fangx hlat dax yangx.（月亮出来了）",
     "Sentence-final yangx marks completion or a new state."),
    ("正反问用「动词 + ax + 动词」，或句末用 ax bil：Mongx nongx gad ax bil?",
     "A-not-A questions repeat the verb with ax, or end with ax bil."),
    ("领属用「名词 + zaid / 人称后置」：Wil zaid 我家、mongx bad 你爸爸。",
     "Possession uses zaid or a following pronoun: Wil zaid, mongx bad."),
]

LADDER["kmc"] += [
    ("判断句用 jangs / xih 连接主语和表语：Nyac jangs nouc? Maoh jangs nyenc lail.",
     "jangs / xih links subject and predicate in equative sentences."),
    ("处所词直接用 nyaoh 引出，放动词前：Yaoc nyaoh yanc.（我在家）",
     "nyaoh introduces a location before the verb: Yaoc nyaoh yanc."),
    ("否定 gueec 放动词前；疑问靠句末语气词和语调，语序不变。",
     "gueec negates before the verb; questions rely on final particles and intonation."),
    ("连动式按动作先后排列：bail yanc、jil kgoux 可以连成一句。",
     "Serial verbs follow the order of actions and can be chained in one clause."),
]

LADDER["tji"] += [
    ("动词通常放句末，形成「主语—宾语—动词」：ngaf rar bav.（我看鸡）",
     "The verb normally comes last: subject + object + verb."),
    ("领属用「人称/名词 + 中心词」：ngaf arbav 我爸爸、arniev anxngair 弟弟。",
     "Possession precedes the head noun: ngaf arbav 'my father'."),
    ("声调字母 x r v f 跟在韵母后区分词义：dax 滴、dar 下、dav 只、daf 穿。",
     "Tone letters x, r, v, f follow the final and distinguish meanings."),
    ("并列只说两个主语再接句末动词：arniev anxngair ov（妈妈背弟弟）。",
     "Two arguments precede the final verb: arniev anxngair ov."),
]

LADDER["ain"] += [
    ("系动词 ne 放句末表示判断：クアニ アイヌ ク ネ（我是阿伊努人）。",
     "The copula ne stands at the end: kuani aynu ku ne."),
    ("形容词放名词前修饰：ポン チセ（小房子）、ポㇿ ペッ（大河）。",
     "Adjectives precede the noun they modify."),
    ("句末加 ya 并用升调提问：イワンケ ヤ（你好吗？）",
     "Add ya at the end with rising intonation for questions."),
    ("并列成分用助词连接，谓语仍然保持在最后。",
     "Particles link coordinate elements; the predicate stays last."),
]


# 2.1 新增语言与夏威夷语的语法阶梯
from world_langs import WORLD_LADDERS
LADDER.update(WORLD_LADDERS)

# 3.1 追加的 30 门语言语法阶梯
try:
    from v31_langs import V31_LADDERS
    LADDER.update(V31_LADDERS)
except ImportError:
    pass

def ladder(lang):
    return LADDER.get(lang) or LADDER["en"]


def rung_for(lang, unit, n_units):
    """单元号 → 阶梯级数。按该语言自己的单元总数铺开，别让少单元的语言走不到头。"""
    rows = ladder(lang)
    span = max(1, n_units - 2)
    k = int((unit - 3) * len(rows) / span)
    return max(0, min(len(rows) - 1, k))


if __name__ == "__main__":
    for code in LADDER:
        print(code, len(LADDER[code]), "级")
    print("总条数", sum(len(v) for v in LADDER.values()))
