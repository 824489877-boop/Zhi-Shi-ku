# 73 发现层：KU → Topic → Theme → Dimension → Domain

生成物：改卡片或 `runtime/inputs/structure.json` 后重跑 `python structure_build.py`。

这一层只做归位与计量。**KU 是事实（卡片本身），上面四层是规则算出来的分组**，规则写在 `structure.json` 里，改规则即改结构。任何一条都不该被当成源内断言引用。

## 五层

| 层 | 单位 | 数 | 说明 |
|---|---|---|---|
| L1 KU | 卡片 | 1552 | 知识元，事实层 |
| L2 Topic | 同质对象簇 | 53 | 按对象类型与子类归位，每卡恰好一簇 |
| L3 Theme | 研究面向 | 12 | 若干 Topic 的上位并合 |
| L4 Dimension | 分析维度 | 7 | 跨主题横切：形态／材料／技术／功能／时间／语境／意义 |
| L5 Domain | 域 | 1 | 设计史 · 第1章 史前时代、第2章 早期文明、第3章 古典时期和早期拜占庭、第4章 中世纪欧洲和伊斯兰世界、第5章 亚洲、非洲和美洲、第6章 欧洲文艺复兴与奥斯曼帝国、第7章 文化的交汇、第8章 欧洲与美国的工业革命、第9章 博览会时代：英国、第10章 手工艺理想与艺术运动、第11章 博览会时代：英国之外的欧洲、第12章 新艺术和装饰的冲动、第13章 美国、第14章 加拿大、澳大利亚和新西兰、第15章 其他各个地区的初步工业化、第16章 亚非地区及前工业化国家、第17章 欧美现代设计、第18章 先锋派的艺术与文学、第19章 第一次世界大战、第20章 苏联、第21章 魏玛德国、第22章 法国、第23章 英国、第24章 西欧与南欧、第25章 中欧和东欧、第26章 斯堪的纳维亚、第27章 意大利、德国、苏联和葡萄牙、第28章 美国、第29章 拉丁美洲：古巴、墨西哥和巴西、第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭、第31章 英联邦国家、第32章 近东及中东地区、第33章 非洲、第34章 亚洲：印度、缅甸及其他地区、第35章 亚洲：中国和暹罗、第36章 亚洲：日本 |

归位率 1518/1552：**34 张卡尚未挂载到任何 Topic**，不参与上三层计数（明细见文末）。

## 域

> 人造物的形态、材料与做法，在文字出现之前如何变化，我们又是凭什么知道的

## 章节

图是叠加的：各章的卡进同一张图，按 `doc_id` 分开计数。章多了以后，「哪几张卡来自哪一章」只看这一节，不靠记忆。

| 章节 | doc_id | 卡 |
|---|---|---|
| 第1章 史前时代 | `ch01` | 45 |
| 第2章 早期文明 | `ch02` | 116 |
| 第3章 古典时期和早期拜占庭 | `ch03` | 59 |
| 第4章 中世纪欧洲和伊斯兰世界 | `ch04` | 42 |
| 第5章 亚洲、非洲和美洲 | `ch05` | 49 |
| 第6章 欧洲文艺复兴与奥斯曼帝国 | `ch06` | 48 |
| 第7章 文化的交汇 | `ch07` | 29 |
| 第8章 欧洲与美国的工业革命 | `ch08` | 34 |
| 第9章 博览会时代：英国 | `ch09` | 27 |
| 第10章 手工艺理想与艺术运动 | `ch10` | 50 |
| 第11章 博览会时代：英国之外的欧洲 | `ch11` | 39 |
| 第12章 新艺术和装饰的冲动 | `ch12` | 50 |
| 第13章 美国 | `ch13` | 50 |
| 第14章 加拿大、澳大利亚和新西兰 | `ch14` | 38 |
| 第15章 其他各个地区的初步工业化 | `ch15` | 15 |
| 第16章 亚非地区及前工业化国家 | `ch16` | 8 |
| 第17章 欧美现代设计 | `ch17` | 50 |
| 第18章 先锋派的艺术与文学 | `ch18` | 41 |
| 第19章 第一次世界大战 | `ch19` | 14 |
| 第20章 苏联 | `ch20` | 46 |
| 第21章 魏玛德国 | `ch21` | 50 |
| 第22章 法国 | `ch22` | 13 |
| 第23章 英国 | `ch23` | 50 |
| 第24章 西欧与南欧 | `ch24` | 50 |
| 第25章 中欧和东欧 | `ch25` | 50 |
| 第26章 斯堪的纳维亚 | `ch26` | 26 |
| 第27章 意大利、德国、苏联和葡萄牙 | `ch27` | 50 |
| 第28章 美国 | `ch28` | 50 |
| 第29章 拉丁美洲：古巴、墨西哥和巴西 | `ch29` | 50 |
| 第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭 | `ch30` | 50 |
| 第31章 英联邦国家 | `ch31` | 50 |
| 第32章 近东及中东地区 | `ch32` | 50 |
| 第33章 非洲 | `ch33` | 50 |
| 第34章 亚洲：印度、缅甸及其他地区 | `ch34` | 21 |
| 第35章 亚洲：中国和暹罗 | `ch35` | 44 |
| 第36章 亚洲：日本 | `ch36` | 48 |
| **合计** | | 1552 |

## 树

```
设计史 · 第1章 史前时代、第2章 早期文明、第3章 古典时期和早期拜占庭、第4章 中世纪欧洲和伊斯兰世界、第5章 亚洲、非洲和美洲、第6章 欧洲文艺复兴与奥斯曼帝国、第7章 文化的交汇、第8章 欧洲与美国的工业革命、第9章 博览会时代：英国、第10章 手工艺理想与艺术运动、第11章 博览会时代：英国之外的欧洲、第12章 新艺术和装饰的冲动、第13章 美国、第14章 加拿大、澳大利亚和新西兰、第15章 其他各个地区的初步工业化、第16章 亚非地区及前工业化国家、第17章 欧美现代设计、第18章 先锋派的艺术与文学、第19章 第一次世界大战、第20章 苏联、第21章 魏玛德国、第22章 法国、第23章 英国、第24章 西欧与南欧、第25章 中欧和东欧、第26章 斯堪的纳维亚、第27章 意大利、德国、苏联和葡萄牙、第28章 美国、第29章 拉丁美洲：古巴、墨西哥和巴西、第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭、第31章 英联邦国家、第32章 近东及中东地区、第33章 非洲、第34章 亚洲：印度、缅甸及其他地区、第35章 亚洲：中国和暹罗、第36章 亚洲：日本（1552 KU，其中 34 未挂载）
├─ making 造物与技术（66）
│  ├─ lithic-industry 石器工业（序列与工序）（27）：acheulean、aegean-civilization、aurignacian、cishan-culture、cycladic、dawenkou-culture、erligang-culture、erlitou-culture、glass-blowing、harappan-culture、indus-valley-civilization、jomon、levallois、longshan-culture、minoan-civilization、mode-1-to-mode-5、mousterian、mycenaean、oldowan、olmec、peiligang-culture、piece-mold-casting、sumer、ubaid、urnfield-culture、uruk、yangshao-culture
│  ├─ lithic-objects 石器器物（12）：adze-bce7000、ch01-fig01-undated、ch01-fig02-bce500000、ch01-fig03-bce37000、ch01-fig04-bce3500、ch02-fig08-bce2500、cylinder-seal-bce3400、handaxe-bce1700000、plow-6000bp、potters-wheel-undated、seal-undated、sickle-18000bp
│  ├─ ceramics 陶器（4）：ch01-fig05-bce5000、ch02-fig01-bce4500、kamares-ware-bce2000、pot-bce12000
│  ├─ rock-art 岩画与图像（7）：arnhem-land-aboriginal-artists、assyrians、cave-painting-bce40000、hittites、persians、phoenicians、tassili-rock-art-bce2500
│  ├─ woodcraft 木作与复合器具（8）：bireme-undated、ch02-fig09-bce2400、chariot-undated、dugout-canoe-bce9000、holmgaard-bow-bce9000、mycenaean-dagger-bce1500、trireme-undated、wheeled-vehicle-bce3500
│  └─ materials 材料（8）：bronze、clay、glass、greenstone、iron、papyrus、soapstone、tyrian-purple
├─ time-and-agent 时间与主体（15）
│  ├─ periodization 分期与三时代（10）：egyptian-dynasties、mesolithic、neolithic、paleolithic、qin-dynasty、shang-dynasty、stone-age、three-age-system、xia-dynasty、zhou-dynasty
│  ├─ social-form 社会形态（2）：city-state、hunters-and-gatherers
│  └─ hominin 人科演化（3）：homo-habilis、homo-neanderthalensis、homo-sapiens
├─ space 空间与地点（21）
│  └─ places 遗址与地点（21）：arnhem-land、banpo、byblos、cambridgeshire、carthage、cornwall、egypt、english-lake-district、fertile-crescent、harappa、isleham、knossos、langdale-pike-axe-factory、lascaux、lydia、mesopotamia、mohenjo-daro、northern-wales、olduvai-gorge、phoenicia、scandinavia
├─ knowledge 知识生产（25）
│  ├─ scholarship 学者与学科（12）：ahiram、cheops、croesus、cyrus-the-great、daniel-wilson、hetepheres、leakey、mumford、national-museum-of-denmark、sarah-allan、thomsen、tutankhamen
│  └─ publications 文献（13）：a-short-history-of-africa、art-history、bevelled-rim-bowls、chinese-arts-and-crafts、erlitou-formation-chinese-civilization、furniture-a-concise-history、iron-in-sub-saharan-africa、kaogongji、technology-in-the-ancient-world、the-visual-arts-a-history、transformations-of-man、world-history-a-new-perspective、world-history-roberts
├─ classical 古典与拜占庭（59）
│  ├─ ch03-crafts 第三章·器物与工程（15）：aeolipile-undated、amphora-undated、automatic-wine-dispenser-undated、crosby-garret-helmet-undated、greek-trireme-undated、gundestrup-cauldron-undated、kismos-undated、kylix-undated、parthenon-undated、portland-vase-0025、roman-water-mill-undated、screw-press-undated、sella-curulis-undated、spear-bearer-undated、x-fold-chair-undated
│  ├─ ch03-techniques 第三章·材料与工序（7）：cumaean-alphabet、glassblowing-undated、greek-alphabet、greek-siege-engines、red-figure-undated、roman-catapults、slip-undated
│  ├─ ch03-writing 第三章·文字与视觉传播（6）：capitalis-rustica-undated、libelli-undated、roman-shop-signs-undated、roman-square-capitals-undated、star-and-crescent-undated、uncials-undated
│  ├─ ch03-publications 第三章·论著（3）：mechanics-hero、mechanike-syntaxis、pneumatics-hero
│  ├─ ch03-agents 第三章·人物与行会（15）：adam-lucas、amasis、archimedes、byzas、celts、constantine、ctesibius、euphronios、exekias、goths、hero-of-alexandria、ordinator、philon、polykleitos、vandals-franks-huns
│  ├─ ch03-places 第三章·地点（5）：byzantium、constantinople-0330、herculaneum、pompeii、vesuvius
│  ├─ ch03-periods 第三章·分期与文化（4）：hallstatt、la-tene、migration-period、roman-iron-age
│  └─ ch03-ideas 第三章·观念与制度（4）：banausoi、invention-as-design、makers-of-things、roman-legal-system
├─ medieval-world 中世纪世界（91）
│  ├─ ch04-chapter 第4章 中世纪欧洲和伊斯兰世界（42）：adam-lucas-2、albarello-undated、apprentice、arabic-calligraphy、ballista-undated、bellifortis、cathedral-crusade、ch04-ku-1ae1169a、ch04-ku-2122c973、ch04-ku-dcc1eb54、ch04-ku-e2a5ac7d、chain-mail-undated、charlemagne、chest-undated、cupboard-undated、guild、heavy-wheel-plough-undated、horseshoe-undated、ibn-al-bawwab、jean-gimpel、journeyman、koran、kufic-undated、limbourg、lustreware-undated、master-craftsman、mechanical-clock-undated、mechanical-eagle-undated、miniscule、muhammad、perpetual-motion-machine-undated、scriptoria、seljuk、sling-undated、spectacles-undated、stanniferous-glaze、stirrup-undated、trebuchet-undated、vikings、villard-de-honnecourt、water-clock-undated、water-mill-undated
│  └─ ch05-chapter 第5章 亚洲、非洲和美洲（49）：ainu、almoravid、aramaic、ashoka、bantu-2、berber、blue-and-white-undated、brahmi、breast-harness-undated、ch05-ku-4b9aae71、ch05-ku-4cf1517c、ch05-ku-9b53183e、ch05-ku-b5caa3e7、chola、damascus-steel、delhi-sultanate、devanagari、diamond-sutra、dorset、great-mosque-undated、gupta、igbo-ukwu、joseph-needham、junk-undated、kairouan、kumbi-saleh、lacquerware-2-undated、mali、maura、minamoto-yoritomo、moche、movable-type、olmec-culture、otokode、rashtrakutas、sei-shonagon、shotuku、soninke、takrur、teotihuacan、terracotta-army-undated、thule、tifinagh、umayyad、vishwakarma、waterwheel-undated、white-porcelain-undated、woodblock-printing、zapotec
├─ renaissance-exchange 文艺复兴与交汇（77）
│  ├─ ch06-chapter 第6章 欧洲文艺复兴与奥斯曼帝国（48）：aldine、arno、arsenal、augsburg、baroque-and-rococo、bayezid-ii、caravel、caribbean、carrack、cassone、ch06-ku-1b41aa8f、ch06-ku-92d9d8eb、ch06-ku-9dc4edfd、ch06-ku-cd2b1c51、ch06-ku-df440fd6、ch06-ku-fb85f7c7、champ-fleury、cicero、colleoni-war、constantine-2、diwani、ehl-i-hiref、english-boulle、fluitschip、francesco-griffo、galileo、gobelins、great-turkish-bombard、henry、isabella、latin-psalter、louis-xiv、ludovico-sforza、luther、medicis、mehmed-ii、murano、old-testament、ottoman、painter-and-engineer-of-the-duke、pistoia、selim-i、serrurier-de-roi、seville、soncinos、suleymaniye、topkapi-palace、tughra-undated
│  └─ ch07-chapter 第7章 文化的交汇（29）：akbar、akbar-2、algonquin、atakebune、aztecs、ch07-ku-390bbe3e、ch07-ku-9a8d4f19、ch07-ku-9e4e8167、ginza、go-yozei、guatamala、gujerat、inca、juan-cromberger、juan-pablos、kamakura、lima、maya、mexica、muromachi、nahuatl、plains、red-seal、seto、shah-jahan-2、sun-stone、tokugawa-ieyasu、uchigatana-undated、windsor
├─ industrial-age 工业革命与博览会（200）
│  ├─ ch08-chapter 第8章 欧洲与美国的工业革命（34）：adam-smith、biedermeier、bucolica、ch08-ku-406c55fc、ch08-ku-a101c1a1、ch08-ku-ad6ffa9d、chinoiserie、darlington、et-aeneis、georgi、georgica、great-britain、james-watt、john-d-barrow、josiah-wedgwood、london-times、louis-xv-and-louis-xvi、manchester、menuisiers、napoleon-bonaparte、neo-classicism、newcastle、old-style、point-system、robert、rocket、staffordshire、stanhope、stockton、tuscan-2、vedomosti、virgil-2、walbaum、warren
│  ├─ ch09-chapter 第9章 博览会时代：英国（27）：art-manufactures、beggarstaff-brothers、birmingham、ch09-ku-3fb60420、ch09-ku-40887586、ch09-ku-603b4194、ch09-ku-6dc25f71、ch09-ku-bfbd1f9d、ch09-ku-c6abd1ba、christopher-dresser、coventry、farthing、felix-summerly、hms-warrior、houses-of-parliament、miller-richard、moorish、owen-jones、penny、penny-farthing、rover、rover-safety、sans-pareil、sheffield、society-of-arts-2、summerly-s-art-manufactures、w-g-armstrong
│  ├─ ch10-chapter 第10章 手工艺理想与艺术运动（50）：anglo-japanese、art-movement、art-workers-guild、arts-and-crafts-exhibition-society、c-f-a-voysey、century-guild、ch10-ku-0fef0cda、ch10-ku-8b6bbe07、ch10-ku-a80eda8c、ch10-ku-bd726261、ch10-ku-c519c7ba、ch10-ku-d3a2955c、ch10-ku-e4e794d3、chiswick-press、christopher-dresser-2、christopher-dresser-3、clarion-guild-of-handicraft、cobden-sanderson、doves-press、e-w-godwin、e-w-godwin-2、edmund-evans、frederick-leyland、geoffrey-chaucer、georgiana-burne-jones、golden、green-dining-room、guild-and-school-of-handicraft、hobby-horse、holy-grail、house-decoration、institute-of-british-architects、jeffrey-and-co、kelmscott-press、kendon-and-company、king-arthur、lesser-arts、lewis-f-day、m-h-baillie-scott、merton-abbey、morris-marshall-faulkner-and-co、oscar-wilde、oscar-wilde-2、peacock-room、sussex、sussex-chairs、t-j-cobden-sanderson、toy-books、walter-crane-2、workmanship
│  ├─ ch11-chapter 第11章 博览会时代：英国之外的欧洲（39）：alexander-graham-bell、alexander-graham-bell-2、alfonse-mucha、arabia、artemis-yagou、austro-hungarian-empire、belle-epoque、biedermeier-2、bremen-baroque、budapest-museum-of-applied-art、ch11-ku-32af90bc、ch11-ku-3c5c7270、ch11-ku-41460032、ch11-ku-4d0de302、ch11-ku-ad855c4c、ch11-ku-c6e5d7e2、don-quichotte、ephemeris、franco-prussian-war、fritz、german-confederation、gil-blas、imprimerie-chaix、j-l-lobmeyr、julius-lessing、kaiser-wilhelm-der-grosse、kunstgewerbe、kunstgewerbeschule、magasin-pittoresque、miguel-cervantes、mitchell-schwarzer、mitchell-schwarzer-2、munich、officine-graphiche-ricordi、pilsen、royal-industrial-museum、semper、siemens-halske、skrivekugle-undated
│  └─ ch12-chapter 第12章 新艺术和装饰的冲动（50）：alphonse-mucha、alphonse-mucha-2、art-nouveau、aubrey-beardsley、auriol、bruno-paul、ch12-ku-32b42922、ch12-ku-844821f9、ch12-ku-e779b14c、charles-rennie-mackintosh-2、cracow-2、craftsman、czas-ii-721、des-esseintes、dijsselhof、emporium、fraktur、frances、georges-lemmen、georges-lemmen-2、gesamtkunstwerk-2、gesamtkunstwerk-3、glasgow-school-of-art、hector-guimard、hill-house、j-k-huysman、joseph-maria-olbrich、king-leopold-of-belgium、kunstler-kolonie、l-art-nouveau、l-arte-moderne、l-oeuvre-artistique、l-oeuvre-artistique-2、louis-comfort-tiffany、margaret-macdonald、modernisme、palais-stoclet、peter-behrens、riemerschmid、school-of-applied-arts、secession、simplicissimus、studio、talashkino、toroczkai-wigand、uccle、v-a-n-k、ver-sacrum-3、vienna-secession、viollet-le-duc
├─ expanding-world 工业化外围与殖民世界（111）
│  ├─ ch13-chapter 第13章 美国（50）：ann-lee、booker-t-washington、candace-wheeler、century-furniture-company、ch13-ku-08cd2e08、ch13-ku-1fbf31ed、ch13-ku-3b41414c、ch13-ku-724e69bf、ch13-ku-8c998f46、ch13-ku-98578797、ch13-ku-c1571db8、ch13-ku-e5c23c39、ch13-ku-efb5dbe3、chap-book、copeland-day、craftsman-2、craftsman-workshops、e-w-godwin-3、eastman-kodak-company、ellen-gates-starr、emancipation、frank-lloyd-wright-2、george-wallis、handicraft、harper-brothers、henry-cole、herbert-stone、his-master-s-voice、house-decoration-2、j-a-fay-and-co、j-george、l-prang-and-company、mission、montgomery-ward、montgomery-ward-2、montgomery-ward-3、nelson-matter-and-company、ott-and-brewer、rookwood-pottery、scribner、sears-roebuck、stone-kimball、village-font、volney-b-palmer、w-e-b-dubois、walter-smith、will-bradley-2、will-bradley-3、will-bradley-4、will-bradley-5
│  ├─ ch14-chapter 第14章 加拿大、澳大利亚和新西兰（38）：australian、australian-art、canadian-national-railways、ch14-ku-267f26eb、ch14-ku-2d919522、ch14-ku-38658197、ch14-ku-3fea1ff1、ch14-ku-5c2cdcb7、ch14-ku-63708c7c、ch14-ku-7c8e2ba3、ch14-ku-895a8c44、ch14-ku-8a14e821、ch14-ku-9173064a、ch14-ku-b4da6876、ch14-ku-b5e08af6、ch14-ku-d43ed360、ch14-ku-de727422、ch14-ku-ed4e8468、ch14-ku-ff9d48e3、cobourg-car-works、cpr、daniel-white、duncan-fraser、frederick-brigden、great-western-railway、grip、grip-ltd、j-r-clarke、john-a-macdonald、laurier、lucien-henry、oceania、paterson-wisner、phoenix-foundry、studio-2、tonson-garlick-company、toronto-lithographing-company、will-bradley-6
│  ├─ ch15-chapter 第15章 其他各个地区的初步工业化（15）：abdulhamid-ii、ch15-ku-3c39c542、ch15-ku-3c42fa0b、ch15-ku-46137d7b、ch15-ku-49be16b4、ch15-ku-5581cf3f、ch15-ku-7932efca、ch15-ku-833f44a5、ch15-ku-8f414d9a、ch15-ku-c09a5cc5、fukuzawa-yukichi、juliameech-pekarik、manilla、muhammad-ali-pasha、watteau
│  └─ ch16-chapter 第16章 亚非地区及前工业化国家（8）：ch16-ku-5e64f70e、ch16-ku-97ab5ce7、chulalongkom、henry-cole-2、richard-redgrave、richard-redgrave-2、serampore-missionpress、sir-j-j-school-of-art-and-industry
├─ modern-war 现代设计与战争（105）
│  ├─ ch17-chapter 第17章 欧美现代设计（50）：aquitania-2、atelier-martine、beggarstaff-brothers-4、bruno-paul-2、cadillac、central-school-of-arts-and-crafts、ch17-ku-5de0f133、ch17-ku-809fde7f、ch17-ku-bd1b0297、ch17-ku-d0835ae5、ch17-ku-e7ab0600、ch17-ku-ebd2b16e、constructeur、cunard-line、das-plakat、designer-and-the-museum、dryad-handicrafts、f-w-kleukens、fabbrica-italiani-automobili-torino、francis、henry-van-de-velde、hermann-muthesius、hollerbaum、imprint、imprint-2、johnston、josef-hoffmann-2、klingspor、krupp、kunstgewerbeschule-4、lusitania、materialized-abstractions、mauritania、model-t、nebiolo-foundry、north-german-lloyd-2、o-w-h-hadank、olympic、omega-workshops、peyer-behrens、prinz-friedrich-wilhelm-2、ransom-olds、richard-riemerschmid-2、richard-riemerschmid-3、richard-riemerschmid-4、royal、sachplakat、simplicissimus-2、toulouse-lautrec-2、vienna-workshops
│  ├─ ch18-chapter 第18章 先锋派的艺术与文学（41）：al-buffet-della-stazione、bathhouse、blast、blue-rider、bottle-of-suze、cabaret-voltaire、calligramme、ch18-ku-06badb0e、ch18-ku-13f56866、ch18-ku-18aa90ad、ch18-ku-35e10a83、ch18-ku-4089e850、ch18-ku-46527586、ch18-ku-4e63766d、ch18-ku-5bb21f30、ch18-ku-6a21ad83、ch18-ku-6cd5bf21、ch18-ku-7f4a297c、ch18-ku-8480190b、ch18-ku-9057620a、ch18-ku-b2ee1352、ch18-ku-f5c2a762、ch18-ku-fd0dee10、collage、dada-2、david-burliuk、der-anbruch、die-aktion、dresden-2、futuristy-or-futurists、guillaume-apollinaire、hylaeans、johanna-drucker、le-figaro、luchizm、new-ways-of-the-word、orphic-cubism、orphism、readymades、surrealists、vorticism
│  └─ ch19-chapter 第19章 第一次世界大战（14）：allies、big-bertha、central-powers、char-schneider、depth-charge-undated、little-willie、long-max、marki-undated、maxim-gun-undated、propaganda、tank-undated、u-boat-undated、vickers-machine-gun-undated、world-war-i-undated
├─ interwar-europe 两次大战之间的欧洲（385）
│  ├─ ch20-chapter 第20章 苏联（46）：agit-porcelain、aircraft-design-bureau、alexei-gan、all-union-polygraphic-exhibition、anton-lavinsky、arts-and-crafts、biomechanics-undated、black-square、ch20-ku-b2c18d55、ch20-ku-e17d0695、chad-gadya、circus、constructivism、dermetfak、dlia-golosa、dziga-vertov、el-lissitzky、gosizdat、gosizdat-2、gum、gyorgy-stenberg、inkhuk、izo、kino-pravda、lef、lili-brik、lubok、metfak、moscow-graphics-institute-2、mosselprom、narkompros、novyi-lef、pravda、red-star、rosta、sergei-eisenstein、sinskul-ptarkh、sovkino、stroganov-school-of-applied-art、svomas、vesenkha、vitebsk-art-institute、vkhutemas、vladimir-lebedev、we、world-of-art
│  ├─ ch21-chapter 第21章 魏玛德国（50）：adolf-meyer、aeg-2、bmw、burg-giebichenstein-in-halle、ch21-ku-16acff2d、ch21-ku-63b56037、ch21-ku-689356c6、ch21-ku-807728a6、ch21-ku-db30cc89、ch21-ku-e3f01230、ch21-ku-f00f0914、ch21-ku-f3e2e955、ch21-ku-fa6d4815、dadaco、der-dada、deutsch、el-lissitzky-2、first-international-dada-fair、fraktur-2、frederick-winslow-taylor-2、gebrauchsgraphik、h-k-frenzel-2、halle-2、haus-am-horn、hausrat、jan-tschichold-2、john-heartfeld、kabel-2、kpm、le-corbusier、lucia、lucian-bernhard、ludwig-hohlwein、marianne-brandt、mart-stam、master-school-for-german-book-printers、mercedes、merz、neue-jugend、new-frankfurt、o-w-h-hadank-2、opel-2、oskar-schlemmer、reklamekunst、stalin-s-first-five-year-plan、tatlin-at-home、tree-frog、universal、veshch、wassily
│  ├─ ch22-chapter 第22章 法国（13）：art-deco、aux-trois-quartiers、ch22-ku-2d65851d、ch22-ku-46443132、ch22-ku-669e14c2、ch22-ku-db40cf14、ch22-ku-e80c9bdf、ch22-ku-f24c9a7b、ch22-ku-f3a06c05、marne、salon-d-automne-undated、soci-t-des-artistes-d-corateurs、uam
│  ├─ ch23-chapter 第23章 英国（50）：ashley-havinden、aston-martin、austin7、bassett-gray、best、british-petroleum、ch23-ku-0630ed55、ch23-ku-1e593b99、ch23-ku-c2bcee7a、christopher-dresser-5、cliff、crawford、design-and-industries-association、dorland-hall、dorland-hall-2、empire-marketing-board、enid-marx、frank-pick、gill-sans、golden-cockerel、gordon-russell-ltd、gpo、great-western、hans-schleger、hans-schleger-2、heal-sons、imperial-airways、industrial-design-partnership、james-pryde、lms、lner、lund-humphries-2、makers-of-simple-furniture-ltd、marion-dorn、mcgrath、monotype-corporation、orion、paul-nash、paul-nash-2、queen-mary、serge-chermayeff、shell-mex、short-brothers、silver-ghost-2、unit-one、walter-gropius-2、waring-gillow、wells-coates、william-crawford、william-nicholson-2
│  ├─ ch24-chapter 第24章 西欧与南欧（50）：a-m-cassandre、amsterdam-school、binnenhuis-2、catalonia、ch24-ku-486a4676、ch24-ku-488d05ef、ch24-ku-9394d9af、ch24-ku-bb348b9e、ch24-ku-f95b64cf、cubism、de-8-enopbouw、de-stijl-2、deco、deco-style、die-kunstismen、druksels、escola-d-art、futura-4、gerard-kiljan、h-p-berlage、hispano-suiza、hollandsche-mediaeval、iberia-radio、industrial-advertising、industrial-graphics、information、j-j-p-oud-2、jan-tschichold-4、l-oeuvre、le-corbusier-3、leerdam、lutetia、marcel-baugniet、mart-stam-2、nederland、new-typography-2、next-call、nkf、noucentisme、philips、primo-de-rivera、ptt、rationalist、scientific、t-woonhuys、theo、universal-2、valencian、van-nelle、wendingen-2
│  ├─ ch25-chapter 第25章 中欧和东欧（50）：a-r、abeceda、adolf-loos、art-nouveau-2、blok、ch25-ku-1c6e7856、ch25-ku-536aaf0f、ch25-ku-b5611d89、ch25-ku-df6ce4db、constructivism-2、constructivist、cubism-2、czakowski、dada、deutscher-werkbund-2、europa、functionalism、historicism、hitler、jeanneret、john-heartfield-3、josef-hoffmann-3、karel-teige、le-corbusier-4、ma、munka、neurath、nyugat、plakat、poetism、praesens、prague-castle、reklama、sachplakat-5、san-serif、school-of-applied-arts-2、social-democrats-workers-academy、soft-modernism、stavba、surrealism、tajny-detektyw、tank、tarta、thonet-6、total-stage、typografia、unizm、vienna-secession-2、weissenhof-siedlung-2、zenith-2
│  ├─ ch26-chapter 第26章 斯堪的纳维亚（26）：aino、alvar-aalto-2、arabia-2、arkitekten、arkitekten-2、carwardine-undated、das-plakat-2、det-kongelige-danske-kunstakakademi、eliel-saarinen、georg-jensen、haandvaerkerskole、holmegaard、iittala-2、jacob-tostrup、kerava、landsforbundet-norsk-brukskunst、landsforeningen-dansk-kunsthaandvaerk、lucian-bernhard-3、marcel-breuer-3、marcel-breuer-4、nimbus、otava、sachplakat-2、sachplakat-6、savoy、savoy-2
│  ├─ ch27-chapter 第27章 意大利、德国、苏联和葡萄牙（50）：adalberto-libera、alexander-rodchenko-3、arte-e-letras、autarky、balla、boggeri、bruno-munari、bruno-munari-2、campari、campari-2、campo-grafico、ch27-ku-2662ce8f、ch27-ku-6c0b47b6、ch27-ku-83483f2b、ch27-ku-9d017cb4、ch27-ku-b0c0dba6、ch27-ku-c32e9621、ch27-ku-ed14c2ad、compagnia-italia、d-annunzio、depero、domus-nova、dorland、dudovich、edoardo-persico、edoardo-persico-2、enapi、enrico-prampolini、fontana-arte、fortunato-depero、giuseppe-pagano、il-duce、italo-balbo、labyrinth、lancia、marcello-dudovich-2、marcello-nizzoli-2、marinetti-3、mario-sironi、mario-sironi-2、nebiolo-foundry-2、new-typography-3、novecento-art-movement、phonola、ricas、room-for-a-man、securit、studio-maga、xanti-schawinsky、xanti-schawinsky-2
│  └─ ch28-chapter 第28章 美国（50）：alco、alfred-a-knopf、alfred-h-barr-jr、ann-swainson、atf-2、audac、bruno-paul-4、calkins-holden、cbs、cca、ch28-ku-2e303528、ch28-ku-521c4c40、ch28-ku-52c8181a、ch28-ku-849f1cd9、ch28-ku-97384d6a、ch28-ku-ac47c532、ch28-ku-b2edccba、ch28-ku-bd0857c3、ch28-ku-c7b1b3de、ch28-ku-df44678d、ch28-ku-e95d34d3、dymaxion-car、egmont-arens、esquire、esquire-coronet、fap、fokker、futura-6、gyorgy-kepes、herman-rosse、hiawatha、howell-co、howell-company、hudson、joseph-sinel、lehigh-valley、libbey-glass-company、modernistic、nash、paye-and-baker、pm、r-t-davis、random-house、ruth-reeves、scarab、sears-roebuck-2、t-m-cleland、thecrisis、white、wpa
└─ interwar-world 两次大战之间的世界（363）
   ├─ ch29-chapter 第29章 拉丁美洲：古巴、墨西哥和巴西（50）：art-deco-2、bohemia、carioca、carteles、cav、ch29-ku-0fdb28e9、ch29-ku-2b22afa3、ch29-ku-35ea0041、ch29-ku-397598e3、ch29-ku-486c1fb0、ch29-ku-53485890、ch29-ku-68a215f4、ch29-ku-7d4e5802、ch29-ku-80deb44f、ch29-ku-a5227825、ch29-ku-b628ae52、ch29-ku-c92df71e、ch29-ku-cd3e482d、critica、department-of-workers-education、diego-rivera、editorial-cultura、ejidos、el-arquitecto、el-machete、el-universal、forma、grupo-minorista-2、integralismo、interior-decoration、interior-design、klaxon、lba-publicistas、leopoldo-mendez、livraria-do-globo、madero、marly、maxim-s、multicolor、multicolor-2、new-art、o-imigrante、o-malho、oscar-wilde-4、porfiriato、roberto-montenegro、rotofoto、s-paulo、vargas、zig-zag
   ├─ ch30-chapter 第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭（50）：academia-de-bellas-artes、ahora、ars-publicidad、arte-moderno、austral、bayer、centenary-of-independence、ch30-ku-467e3239、ch30-ku-968df3f9、ch30-ku-b5fd43c4、ch30-ku-b6198112、circulo-de-bellas-artes、claridad、comte-group、core、corfo、cromos、don-quijote、editorial-zig-zag、el-grafico、el-payaso、escuela-de-artes-y-oficios、especial-argentino、estampa、familia、federation-of-socialist-youth、gathy-chaves、geniol、grupo-montparnasse、historietas、hogar-obrero-cooperativa、imprenta-universo、imprenta-y-litografia-barcelona、la-prensa-2、leo、llao-llao-hotel、movimiento-nacional-socialista、mundo-uruguay、pedro-aguirre-cerda、pedro-alvarez-caselli、popular-front-2、rumbos、selecta、shell、spanish-civil-war、sucesos、tipografia-vargas、trabajo、valparaiso、zig-zag-2
   ├─ ch31-chapter 第31章 英联邦国家（50）：a-h-reed、a-h-robson、abo、adrian-feint、anta、austral-undated、canadian-handicrafts-guild、canadian-pacific、canadian-pacific-railroad、cecil-r-hall、ch31-ku-066e0781、ch31-ku-3d6bfa13、ch31-ku-3e0c10b0、ch31-ku-8d9ed577、ch31-ku-c792f1b2、ch31-ku-d51e1a1f、ch31-ku-f84906d9、collier-beale、commonwealth-of-australia、communist-party-s-workers-art-guild、curtiss-airplane-and-motor-company、david-jones、douglas、douglas-annand、dunedin、eaton-s、group-of-seven、handicrafts、hecla、hera-roberts、james-northfield、kiwi-2、lindesay、man、massey-harris-2、metalsmiths-co-ltd、new-brunswick、nova-scotia、paysana、r-haughton-james、railways-studios、roo、silver-dart、smith-julius-studios、smith-s-weekly、thea-proctor、turnbulland-jones、w-a-massey、w-e-roberts、wirraway
   ├─ ch32-chapter 第32章 近东及中东地区（50）：al-misr、ali-yusuf-2、arieh-el-hanani、ashbee、ashbee-2、ashbee-3、ashbee-4、bauhaus-2、beirut、boris-schatz、boris-schatz-2、boris-schatz-3、ch32-ku-01cf52a8、ch32-ku-5c77df0d、ch32-ku-7d7901bb、ch32-ku-da388e80、chares-robert-ashbee、damascus-2、deutsch-2、dome-of-the-rock、haifa、histadrut、histadrut-2、histadrut-3、ihap-hulusi-gorey、ihap-hulusi-gorey-2、ihap-hulusi-gorey-3、ihap-hulusi-gorey-4、iran、istanbul、izmir、iznik-2、jerusalem、jewish-and-zionist、kunstgewerbeschule-5、levant-2、levant-3、lufthansa、miqwe-ysrael、misr-bank、ohannessian、ohannessian-2、reza-shah、schatz、sir-roland-storrs、stein、storrs、sumerbank、tcdd、young-turk-revolution
   ├─ ch33-chapter 第33章 非洲（50）：achimota-college、austen、bantu、bida、booker-t-washington-2、booker-t-washington-3、booker-t-washington-4、booker-t-washington-5、broders、cape-colony、ch33-ku-02451026、ch33-ku-6da79992、ch33-ku-a6358b6d、ch33-ku-ae656650、ch33-ku-e08676e6、cyrenaica、cyrenaica-2、danquah、duros、eritrean、fez、jocelyne-s-of-johannesburg、jonnart、jonnart-2、kenya、la-libya、libyan-tourism-and-hotel-association、lyautey、lyautey-2、makerere-college、marcus-garvey、menalik、meyerowitz、meyerowitz-2、nupe、nupe-2、prosper-ricard、ricard、s-f-nadel、south-africa、southern-rhodesia、tripoli、tripoli-trade-fair、tripolitania、tripolitania-2、tripolitania-3、trowell、uganda、united-africa-company、w-essumangwira
   ├─ ch34-chapter 第34章 亚洲：印度、缅甸及其他地区（21）：baburao-painter、birdwood、ch34-ku-0c72d729、ch34-ku-42ccd020、ch34-ku-982bb8a3、d-g-phalke、indian-national-congress、j-j-school-of-art、kajri-jain、kalyan、kalyan-khajina、kipling、kodak-3、maples-co、mysore、paisa-fund-glass-works、r-c-dutt、s-balaram、tata-iron-and-steel-company-tisco、tiger-balm、wadia-movietone
   ├─ ch35-chapter 第35章 亚洲：中国和暹罗（44）：alexander-rodchenko-6、alexander-rodchenko-7、ark、aubrey-beardsley-7、bat、ch35-ku-302a61cb、ch35-ku-3822f6ba、ch35-ku-3e524dd6、ch35-ku-49391df2、ch35-ku-4a7bc76d、ch35-ku-5c515b6e、ch35-ku-6d91485c、ch35-ku-8d420deb、ch35-ku-8d5a182e、ch35-ku-a4a46752、ch35-ku-bcac0c92、ch35-ku-bda973bb、ch35-ku-c69e5b0b、chinese-national-goods、commercial-press、dongfang、dongfang-zazhi、ellen-laing、gongyi-meishu、huang-chiuju、humane-elixir、jintan、karl-gerth、king-vajiravudh、manga、modern-woodcut、nanyang-brothers-tobacco-company、new-culture、new-life-movement、rub-and-paint、sapajou、sherman-cochran、sincere、student、sun-sun、tokyo-academy-of-arts、wing-on、world-books、zonghua-books
   └─ ch36-chapter 第36章 亚洲：日本（48）：ch36-ku-0069fd9b、ch36-ku-02f60f34、ch36-ku-139bd1ce、ch36-ku-146250e1、ch36-ku-1ad211b2、ch36-ku-2519dfcd、ch36-ku-2ef4db69、ch36-ku-2fd50607、ch36-ku-428a2c2f、ch36-ku-4ac0203b、ch36-ku-538a7f6a、ch36-ku-580d942f、ch36-ku-63cd6510、ch36-ku-657db876、ch36-ku-6d9bb123、ch36-ku-6e7ead09、ch36-ku-72e8f709、ch36-ku-7745b9e7、ch36-ku-7d1699a9、ch36-ku-98da31e6、ch36-ku-9b263a4f、ch36-ku-a22ca9ed、ch36-ku-b6326c7b、ch36-ku-b88c3e3e、ch36-ku-bd625f27、ch36-ku-bfe120ba、ch36-ku-c48c0a4b、ch36-ku-cf340b9c、ch36-ku-d2c3c09c、ch36-ku-d864a54a、ch36-ku-d9d51684、ch36-ku-ebae5b9a、ch36-ku-f27fd443、ch36-ku-f5a65fa3、ch36-ku-f66b73f7、ch36-ku-fa986095、christine-frederick-4、fujishima-takeji、hiraoka-gompachiro、jean-dunand、katsuhei、keiji-kobo、kinome-sha、mavo、mci、mukei、sanka、yosano-akiko
```

## 维度覆盖（Theme × Dimension）

单元格是「该主题下写过此维度至少一个字段的卡数／该主题卡数」。`—` 是零覆盖：那一面在这一题里完全没有材料。

| Theme | 形态与结构 | 材料 | 技术与工序 | 功能与用途 | 时间 | 语境与归属 | 意义与解释 |
|---|---|---|---|---|---|---|---|
| 造物与技术（66） | 56/66 | 30/66 | 17/66 | 33/66 | 47/66 | 19/66 | 34/66 |
| 时间与主体（15） | 10/15 | — | 4/15 | — | 13/15 | 4/15 | 9/15 |
| 空间与地点（21） | — | — | — | — | 20/21 | 21/21 | 7/21 |
| 知识生产（25） | — | — | — | — | 6/25 | — | 13/25 |
| 古典与拜占庭（59） | 19/59 | 7/59 | 13/59 | 16/59 | 29/59 | 4/59 | 19/59 |
| 中世纪世界（91） | 22/91 | 12/91 | 3/91 | 6/91 | 29/91 | 9/91 | 26/91 |
| 文艺复兴与交汇（77） | 2/77 | — | 1/77 | — | 16/77 | 1/77 | 25/77 |
| 工业革命与博览会（200） | 2/200 | — | — | — | 9/200 | — | 101/200 |
| 工业化外围与殖民世界（111） | — | — | — | — | 3/111 | — | 52/111 |
| 现代设计与战争（105） | 5/105 | — | — | 2/105 | 12/105 | 2/105 | 40/105 |
| 两次大战之间的欧洲（385） | 1/385 | — | 1/385 | — | 19/385 | 1/385 | 191/385 |
| 两次大战之间的世界（363） | 1/363 | — | 1/363 | — | 14/363 | 1/363 | 160/363 |
| **全库** | 141/1552 | 55/1552 | 40/1552 | 71/1552 | 234/1552 | 71/1552 | 700/1552 |

## 空在哪

- **形态与结构**（全库 141/1552，薄）：3/12 个主题完全没有——缺 空间与地点、知识生产、工业化外围与殖民世界
- **材料**（全库 55/1552，薄）：9/12 个主题完全没有——缺 时间与主体、空间与地点、知识生产、文艺复兴与交汇、工业革命与博览会、工业化外围与殖民世界、现代设计与战争、两次大战之间的欧洲、两次大战之间的世界
- **技术与工序**（全库 40/1552，薄）：5/12 个主题完全没有——缺 空间与地点、知识生产、工业革命与博览会、工业化外围与殖民世界、现代设计与战争
- **功能与用途**（全库 71/1552，薄）：8/12 个主题完全没有——缺 时间与主体、空间与地点、知识生产、文艺复兴与交汇、工业革命与博览会、工业化外围与殖民世界、两次大战之间的欧洲、两次大战之间的世界
- **时间**（全库 234/1552，薄）：四个主题都有材料
- **语境与归属**（全库 71/1552，薄）：3/12 个主题完全没有——缺 知识生产、工业革命与博览会、工业化外围与殖民世界
- **意义与解释**（全库 700/1552，薄）：四个主题都有材料

零覆盖组合共 28 个（共 84 个格）。空格有两种来源，别混为一谈：「空间与地点」缺形态／材料／技术／功能，是因为地点卡本来就不承担器物层面的字段；「时间与主体」缺材料与功能，才是这一章真的没说。

## 单卡成簇

无。

## 未挂载（34 张）

这些卡在库里、在图里，但还没有归到任何 Topic——因为 `structure.json` 里没有一条规则能命中它们的（类型／子类／标签）组合。**这是缺口，不是错误**：补一条规则或改一下卡的子类，重跑即可；不补就一直留在这里被看见。

| 卡 | 类型／子类 | 章 | 原因 |
|---|---|---|---|
| `battle-of-kadesh-bce1274` 卡迭石之战（Battle of Kadesh） | event/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `taotie` 饕餮（taotie） | term/style_name | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `bronze-script` 金文（bronze script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `chinese-characters` 汉字（Chinese characters） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `cuneiform` 楔形文字 | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `demotic` 世俗体（demotic） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `egyptian-hieroglyphs` 埃及象形文字（hieroglyphs） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `guwen` 古文（guwen） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `hieratic` 祭祀体（hieratic） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `large-seal-script` 大篆（large seal script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `linear-a` 线形文字A（Linear A） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `linear-b` 线形文字B（Linear B） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `oracle-bone-script` 甲骨文（oracle bone script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `phoenician-alphabet` 腓尼基字母（Phoenician alphabet） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `regular-script` 楷书（regular script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `small-seal-script` 小篆（small seal script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig07-bce1333` 图2.07 图坦卡蒙墓出土折叠椅 | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `egyptian-furniture-undated` 埃及家具（型制） | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `tutankhamen-throne-undated` 图坦卡蒙王座 | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `book-of-the-dead-undated` 《死亡之书》（Book of the Dead） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `book-undated` 书（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig02-bce0400` 图2.02 苏美尔文与阿卡德文双语楔形铭文 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig05-bce0400` 图2.05 雅典三排桨座战船 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig06-bce1000` 图2.06 阿希雷姆石棺 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig10-bce1600` 图2.10 青铜方鼎 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig11-undated` 图2.11 甲骨文 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ding-undated` 鼎（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `glass-vessel-bce1500` 玻璃壶（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `gui-undated` 簋（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `harvester-vase-bce1500` 丰收者陶罐（the Harvester Vase） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `lacquerware-undated` 漆器（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `writing-brush-undated` 毛笔（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig04-bce0560` 图2.04 吕底亚金币 | work/product | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `coin-undated` 硬币（型制） | work/product | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |

最常见的成因是「新章节带来了新的子类」——第一章全是石器与陶器，第二章一讲建筑与平面，`work/building`、`work/poster` 就没有归处。此时该动的是规则，不是内容。


## 没进维度的字段（74 个）

以下是名称、身份、边界说明一类，不承担分析维度的角色：

`action_name`、`activity`、`alias`、`archaeological_findings`、`associated_work`、`bibliographic_boundary`、`birth_death`、`boundary_note`、`composition`、`composition_scale`、`concept_zh`、`constituent_terms`、`contents`、`date_range`、`defining_claims`、`derived_from`、`diffusion`、`disambiguation_note`、`edition`、`etymology`、`event`、`event_zh`、`examples`、`excavated_at`、`exemplified_by`、`expertise`、`exports`、`founded`、`functions`、`group_name_zh`、`image_assets`、`includes_unit`、`instance_boundary`、`key_dates`、`limitations`、`located_at`、`location`、`material_name_original`、`member_of`、`name_authority_for`、`name_original`、`name_zh`、`nationality`、`object_type`、`occupation`、`official_name`、`organizational_scope`、`period_active`、`period_developed`、`precedent`、`process`、`products_services`、`publication_place`、`publication_year`、`publisher`、`renamed_from`、`role_description`、`scene_of`、`source_of`、`spatial_scope`、`successor`、`symbolism`、`taxon_name_original`、`taxon_name_zh`、`technological_context`、`term_original`、`term_original_language`、`term_zh`、`text_author_of`、`title_original`、`translation_note`、`translation_status`、`visualized_in`、`volume_issue`

## 口径

- Topic 的规则是「类型 + 子类 + 标签」的合取，按 `structure.json` 里的顺序先到先得；
- 一张卡进两个簇会被报出来（本版 0 例）；没有规则命中则进「未挂载」，不阻塞出图——加新章时缺规则是常态，配错规则才是事故；
- 规则本身写坏了（Theme 指向不存在的 Topic、Dimension 指向不存在的字段）仍然直接报错，不出产物；
- Dimension 按字段归组，字段名拼错会被当场抓住；
- 覆盖只计「字段有值」，不计值的对错——对错在第四、六步。
