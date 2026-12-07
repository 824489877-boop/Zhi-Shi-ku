# 关系判读账

生成物：改 `step6/inputs/relation_reviews.json` 后重跑 `python step6/relation_reviews.py`。

图上的边原先只说明「某张卡的 `## 关系` 表写了这行」。这里给每条边补一条人工判读：落点跨度、结论与理由。跨度可回原文，判读不再靠虚线本身。

## 规模

| 项 | 数 |
|---|---|
| 边 | 171 |
| 有跨度 | 171 |
| 判读结论 | supported 170、disputed 1 |

## 逐边判读

| 从 | 谓词 | 到 | verdict | 跨度 | 可回查 | 理由 |
|---|---|---|---|---|---|---|
| `terms/oldowan` | `exemplified_by` | `works/ch01-fig01-undated` | supported | S1 图1.01 图注 | **否** | 图1.01 为奥杜韦文化砍斫器（反向补边） |
| `terms/oldowan` | `predecessor_of` | `terms/acheulean` | supported | S1 §最早的工具 ¶4 | **否** | 奥杜韦之后的新式工具属阿舍利；阿舍利在奥杜韦工具制造逐渐衰落的时期开始传播 |
| `terms/oldowan` | `named_after` | `places/olduvai-gorge` | supported | S1 §最早的工具 ¶2 | **否** | 文化得名于坦桑尼亚的奥杜韦峡谷 |
| `terms/oldowan` | `discovered_by` | `persons/leakey` | supported | S1 §最早的工具 ¶2 | **否** | 在那里，考古学家路易斯·利基于 20 世纪 30 年代发现第一批这种类型的工具 |
| `terms/oldowan` | `part_of` | `terms/mode-1-to-mode-5` | supported | S1 §最早的工具 ¶3 | **否** | 奥杜韦工具另一个更具时代感的名称是 Mode 1 |
| `terms/acheulean` | `successor_of` | `terms/oldowan` | supported | S1 §最早的工具 ¶4 | **否** | 奥杜韦之后的新式工具属阿舍利；阿舍利在奥杜韦工具制造逐渐衰落的时期开始传播（反向补边） |
| `terms/acheulean` | `contains` | `works/handaxe-bce1700000` | supported | S1 §最早的工具 ¶4 | **否** | 与「Mode 2」工具相关的是以心形、锥形、卵形等形状划分的几种类型的手斧（反向补边） |
| `terms/acheulean` | `named_after` | `places/saint-acheul` | supported | S1 §最早的工具 ¶4 | **否** | 名字起源于法国亚眠的圣阿舍利郊区 |
| `terms/acheulean` | `predecessor_of` | `terms/mousterian` | supported | S1 §最早的工具 ¶5 | **否** | 莫斯特类型由阿舍利石器演变而来 |
| `terms/acheulean` | `part_of` | `terms/mode-1-to-mode-5` | supported | S1 §最早的工具 ¶3 | **否** | Mode 1 用以与阿舍利石器 Mode 2 相区分 |
| `terms/acheulean` | `exemplified_by` | `works/ch01-fig02-bce500000` | supported | S1 §最早的工具 ¶4；图1.02 图注 | **否** | 图1.02 的手斧即阿舍利工业的代表器形 |
| `works/ch01-fig02-bce500000` | `instantiates` | `terms/acheulean` | supported | S1 §最早的工具 ¶4；图1.02 图注 | **否** | 图1.02 手斧属阿舍利工业的代表器形 |
| `works/ch01-fig02-bce500000` | `instantiates` | `works/handaxe-bce1700000` | supported | S1 图1.02 图注 | **否** | 图1.02 即阿舍利手斧（反向补边） |
| `taxons/homo-habilis` | `predecessor_of` | `taxons/homo-sapiens` | supported | S1 §简介 ¶6 | **否** | 人类祖先经石器时代的数个阶段逐渐进化成智人 |
| `taxons/homo-habilis` | `associated_person` | `persons/leakey` | supported | S1 §最早的工具 ¶2 | **否** | 与其相关的奥杜韦工具由利基在奥杜韦峡谷首次发现 |
| `taxons/homo-sapiens` | `creator_of` | `works/ch01-fig03-bce37000` | supported | S1 §最早的工具 ¶8 | **否** | 在那段时期迁徙到欧洲的智人制造了这些工具（反向补边） |
| `taxons/homo-sapiens` | `successor_of` | `taxons/homo-habilis` | supported | S1 §简介 ¶6 | **否** | 经过石器时代的数个阶段，人类祖先逐渐进化成智人 |
| `taxons/homo-sapiens` | `creator_of` | `terms/aurignacian` | supported | S1 §最早的工具 ¶8 | **否** | 迁徙到欧洲的智人制造了 Mode 4 奥瑞纳工具 |
| `taxons/homo-neanderthalensis` | `creator_of` | `terms/mousterian` | supported | S1 §最早的工具 ¶7 | **否** | 这种技术与穴居人有关（反向补边） |
| `taxons/homo-neanderthalensis` | `part_of` | `taxons/homo-sapiens` | supported | S1 §最早的工具 ¶7 | **否** | 穴居人是现代人或智人的一个亚种群（源内措辞；按域内层属关系处理，不作生物分类断言） |
| `taxons/homo-neanderthalensis` | `uses_procedure` | `procedures/levallois` | supported | S1 §最早的工具 ¶7 | **否** | 这种技术与穴居人有关 |
| `terms/aurignacian` | `created_by` | `taxons/homo-sapiens` | supported | S1 §最早的工具 ¶8 | **否** | 在那段时期迁徙到欧洲的智人制造了这些工具 |
| `terms/aurignacian` | `successor_of` | `terms/mousterian` | supported | S1 §最早的工具 ¶7–8 | **否** | Mode 3 之后为 Mode 4，Mode 4 与奥瑞纳文化有关 |
| `terms/aurignacian` | `part_of` | `terms/mode-1-to-mode-5` | supported | S1 §最早的工具 ¶8 | **否** | Mode 4 工具与 47,000 到 41,000 年前欧洲和西南亚的奥瑞纳文化有关 |
| `terms/aurignacian` | `named_after` | `places/aurignac` | supported | S1 §最早的工具 ¶8 | **否** | 对奥瑞纳期的命名源于其最早发现于法国南部的村庄奥瑞纳克 |
| `terms/aurignacian` | `exemplified_by` | `works/ch01-fig03-bce37000` | supported | S1 §最早的工具 ¶8；图1.03 图注 | **否** | 图1.03 即奥瑞纳 Mode 4 工具 |
| `terms/mousterian` | `successor_of` | `terms/acheulean` | supported | S1 §最早的工具 ¶7 | **否** | 由阿舍利石器演变而来 |
| `terms/mousterian` | `predecessor_of` | `terms/aurignacian` | supported | S1 §最早的工具 ¶7–8 | **否** | Mode 3 之后为 Mode 4，Mode 4 与奥瑞纳文化有关 |
| `terms/mousterian` | `part_of` | `terms/mode-1-to-mode-5` | supported | S1 §最早的工具 ¶7 | **否** | Mode 3，亦即莫斯特类型 |
| `terms/mousterian` | `uses_procedure` | `procedures/levallois` | supported | S1 §最早的工具 ¶7 | **否** | 其特点是由一种被称为勒瓦卢瓦技术的复杂工序制作而成 |
| `terms/mousterian` | `created_by` | `taxons/homo-neanderthalensis` | supported | S1 §最早的工具 ¶7 | **否** | 这种技术与穴居人有关 |
| `terms/jomon` | `exemplified_by` | `works/ch01-fig05-bce5000` | supported | S1 图1.05 图注 | **否** | 图1.05 为早期绳文文化时期的陶制炊具 |
| `terms/jomon` | `uses_procedure` | `procedures/pottery` | supported | S1 §最早的工具 ¶15 | **否** | 该器皿设计生成了一种物的恒定形态，这是对黏土这一材料的成功运用 |
| `terms/jomon` | `contains` | `works/pot-bce12000` | supported | S1 §最早的工具 ¶15 | **否** | 可以说绳文陶罐代表的是早期工艺而不是工具制造（反向补边） |
| `terms/stone-age` | `includes_unit` | `terms/paleolithic` | supported | S1 §最早的工具 ¶11 | **否** | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 |
| `terms/stone-age` | `includes_unit` | `terms/mesolithic` | supported | S1 §最早的工具 ¶11 | **否** | 同上，三段之首为中石器时代 |
| `terms/stone-age` | `includes_unit` | `terms/neolithic` | supported | S1 §最早的工具 ¶11 | **否** | 同上，三段之末为新石器时代 |
| `terms/stone-age` | `part_of` | `concepts/three-age-system` | supported | S1 §最早的工具 ¶10 | **否** | 石器时代是托姆森系统总结的三个时代之一 |
| `terms/paleolithic` | `contains` | `works/cave-painting-bce40000` | supported | S1 §洞穴和岩石绘画 ¶2 | **否** | 学者们将它们的起源归于旧石器时代晚期（反向补边） |
| `terms/paleolithic` | `part_of` | `terms/stone-age` | supported | S1 §最早的工具 ¶11 | **否** | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 |
| `terms/paleolithic` | `predecessor_of` | `terms/mesolithic` | supported | S1 §最早的工具 ¶11 | **否** | 旧石器时代从 200 万年前延伸到公元前 10000 年，中石器时代自公元前 10000 年起 |
| `terms/mesolithic` | `contains` | `works/adze-bce7000` | supported | S1 §最早的工具 ¶13 | **否** | 在中欧，扁斧从中石器时代后期一直被使用，在早期东南亚文化中也有使用（反向补边） |
| `terms/mesolithic` | `part_of` | `terms/stone-age` | supported | S1 §最早的工具 ¶11 | **否** | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 |
| `terms/mesolithic` | `successor_of` | `terms/paleolithic` | supported | S1 §最早的工具 ¶11 | **否** | 中石器时代是从公元前 10000 年到公元前 7000 年 |
| `terms/mesolithic` | `predecessor_of` | `terms/neolithic` | supported | S1 §最早的工具 ¶11 | **否** | 新石器时代为公元前 7000 年到公元前 2300 年 |
| `terms/neolithic` | `exemplified_by` | `works/ch01-fig04-bce3500` | supported | S1 图1.04 图注 | **否** | 新石器时代，公元前 3500—公元前 2100 年（反向补边） |
| `terms/neolithic` | `contains` | `works/sickle-18000bp` | supported | S1 §最早的工具 ¶14 | **否** | 在新石器时代末期，无论是用来敲击或捣碎的锤子状物品，抑或是狩猎所用的箭头等火石工具都很普遍（反向补边） |
| `terms/neolithic` | `part_of` | `terms/stone-age` | supported | S1 §最早的工具 ¶11 | **否** | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 |
| `terms/neolithic` | `successor_of` | `terms/mesolithic` | supported | S1 §最早的工具 ¶11 | **否** | 新石器时代为公元前 7000 年到公元前 2300 年 |
| `terms/neolithic` | `uses_procedure` | `procedures/grinding-polishing` | supported | S1 §最早的工具 ¶13 | **否** | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 |
| `works/handaxe-bce1700000` | `part_of` | `terms/acheulean` | supported | S1 §最早的工具 ¶4 | **否** | 与「Mode 2」工具相关的是以心形、锥形、卵形等形状划分的几种类型的手斧 |
| `works/handaxe-bce1700000` | `variant_of` | `works/ch01-fig01-undated` | supported | S1 §最早的工具 ¶5 | **否** | 同为石核类砍斫工具，阿舍利在手斧上另加两面对称处理（反向补边） |
| `works/handaxe-bce1700000` | `exemplified_by` | `works/ch01-fig02-bce500000` | supported | S1 图1.02 图注 | **否** | 图1.02 即阿舍利手斧 |
| `works/handaxe-bce1700000` | `uses_procedure` | `procedures/bifacial-flaking` | supported | S1 §最早的工具 ¶5 | **否** | 阿舍利工具在石头的两端经过了对称处理，因此人们用两面器这个名称来描绘其特征 |
| `works/ch01-fig01-undated` | `instantiates` | `terms/oldowan` | supported | S1 图1.01 图注 | **否** | 图1.01 为奥杜韦文化砍斫器 |
| `works/ch01-fig01-undated` | `located_at` | `places/melka-kunrure` | supported | S1 图1.01 图注 | **否** | 玛卡龚杜雷（Melka Kunrure）出土 |
| `works/ch01-fig01-undated` | `variant_of` | `works/handaxe-bce1700000` | supported | S1 §最早的工具 ¶5 | **否** | 同为石核类砍斫工具，阿舍利在手斧上另加两面对称处理 |
| `works/ch01-fig03-bce37000` | `instantiates` | `terms/aurignacian` | supported | S1 图1.03 图注 ；§最早的工具 ¶8 | **否** | 图1.03 为奥瑞纳 Mode4 工具 |
| `works/ch01-fig03-bce37000` | `created_by` | `taxons/homo-sapiens` | supported | S1 §最早的工具 ¶8 | **否** | 在那段时期迁徙到欧洲的智人制造了这些工具 |
| `works/ch01-fig03-bce37000` | `uses_procedure` | `procedures/prepared-core` | supported | S1 §最早的工具 ¶8 | **否** | 其代表是用精制岩心而非粗糙鳞片石打造而成的长火石刀 |
| `works/ch01-fig04-bce3500` | `produced_at` | `places/langdale-pike-axe-factory` | supported | S1 图1.04 图注 | **否** | 兰代尔派克（Langdale Pike）斧头工场产品 |
| `works/ch01-fig04-bce3500` | `located_at` | `places/english-lake-district` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 |
| `works/ch01-fig04-bce3500` | `derived_from` | `materials/greenstone` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 |
| `works/ch01-fig04-bce3500` | `uses_procedure` | `procedures/grinding-polishing` | supported | S1 §最早的工具 ¶13 | **否** | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 |
| `works/ch01-fig04-bce3500` | `instantiates` | `terms/neolithic` | supported | S1 图1.04 图注 | **否** | 新石器时代，公元前 3500—公元前 2100 年 |
| `works/ch01-fig04-bce3500` | `variant_of` | `works/adze-bce7000` | supported | S1 §最早的工具 ¶13 | **否** | 湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一（反向补边） |
| `works/ch01-fig05-bce5000` | `instantiates` | `terms/jomon` | supported | S1 图1.05 图注 | **否** | 陶制炊具，早期绳文文化时期 |
| `works/ch01-fig05-bce5000` | `instantiates` | `works/pot-bce12000` | supported | S1 图1.05 图注 | **否** | 图1.05 为早期绳文文化时期的陶制炊具（反向补边） |
| `works/ch01-fig05-bce5000` | `variant_of` | `works/pot-bce12000` | supported | S1 §最早的工具 ¶15 | **否** | 陶罐作为满足人类需求的新型器物，在设计上有所突破 |
| `works/ch01-fig05-bce5000` | `uses_procedure` | `procedures/pottery` | supported | S1 §最早的工具 ¶15 | **否** | 这是对黏土这一材料的成功运用 |
| `works/pot-bce12000` | `variant_of` | `works/ch01-fig05-bce5000` | supported | S1 §最早的工具 ¶15 | **否** | 陶罐作为满足人类需求的新型器物，在设计上有所突破（反向补边） |
| `works/pot-bce12000` | `exemplified_by` | `works/ch01-fig05-bce5000` | supported | S1 图1.05 图注 | **否** | 图1.05 为早期绳文文化时期的陶制炊具 |
| `works/pot-bce12000` | `part_of` | `terms/jomon` | supported | S1 §最早的工具 ¶15 | **否** | 可以说绳文陶罐代表的是早期工艺而不是工具制造 |
| `works/pot-bce12000` | `derived_from` | `materials/clay` | supported | S1 §最早的工具 ¶15 | **否** | 这是对黏土这一材料的成功运用 |
| `works/pot-bce12000` | `uses_procedure` | `procedures/pottery` | supported | S1 §最早的工具 ¶15 | **否** | 这是对黏土这一材料的成功运用 |
| `works/dugout-canoe-bce9000` | `uses_procedure` | `procedures/mode5-microlith` | supported | S1 §最早的工具 ¶9 | **否** | 智人还发明了“Mode 5”工具，即一种细石器 |
| `works/dugout-canoe-bce9000` | `associated_work` | `works/holmgaard-bow-bce9000` | supported | S1 §最早的工具 ¶9 | **否** | 学者们认为第一艘船——由空心树干制成的独木舟——也出现于这一时期 |
| `works/holmgaard-bow-bce9000` | `located_at` | `places/denmark` | supported | S1 §最早的工具 ¶9 | **否** | 现存最古老完好的弓是来自丹麦的候姆皋弓（Holmgaard bow） |
| `works/holmgaard-bow-bce9000` | `associated_work` | `works/dugout-canoe-bce9000` | supported | S1 §最早的工具 ¶9 | **否** | 学者们认为第一艘船——由空心树干制成的独木舟——也出现于这一时期 |
| `works/holmgaard-bow-bce9000` | `uses_procedure` | `procedures/wood-shaping` | supported | S1 §最早的工具 ¶9 | **否** | 基础的木条必须由大木块削制，之后塑形以便赋予它拉伸的强度 |
| `works/sickle-18000bp` | `part_of` | `terms/neolithic` | supported | S1 §最早的工具 ¶14 | **否** | 在新石器时代末期，无论是用来敲击或捣碎的锤子状物品，抑或是狩猎所用的箭头等火石工具都很普遍 |
| `works/sickle-18000bp` | `uses_procedure` | `procedures/composite-hafting` | supported | S1 §最早的工具 ¶14 | **否** | 这些镰刀有用火石制成的锯齿形刀片，插入弯曲的木头或骨头块里 |
| `works/adze-bce7000` | `uses_procedure` | `procedures/grinding-polishing` | supported | S1 §最早的工具 ¶13 | **否** | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 |
| `works/adze-bce7000` | `part_of` | `terms/mesolithic` | supported | S1 §最早的工具 ¶13 | **否** | 在中欧，扁斧从中石器时代后期一直被使用，在早期东南亚文化中也有使用 |
| `works/adze-bce7000` | `variant_of` | `works/ch01-fig04-bce3500` | supported | S1 §最早的工具 ¶13 | **否** | 湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一 |
| `works/cave-painting-bce40000` | `located_at` | `places/lascaux` | supported | S1 §洞穴和岩石绘画 ¶2 | **否** | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 |
| `works/cave-painting-bce40000` | `associated_work` | `works/tassili-rock-art-bce2500` | supported | S1 §文献综述 ¶1 | **否** | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 |
| `works/cave-painting-bce40000` | `part_of` | `terms/paleolithic` | supported | S1 §洞穴和岩石绘画 ¶2 | **否** | 学者们将它们的起源归于旧石器时代晚期 |
| `works/tassili-rock-art-bce2500` | `located_at` | `places/tassili-n-ajjer` | supported | S1 §文献综述 ¶1 | **否** | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 |
| `works/tassili-rock-art-bce2500` | `associated_work` | `works/cave-painting-bce40000` | supported | S1 §文献综述 ¶1 | **否** | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 |
| `works/tassili-rock-art-bce2500` | `associated_work` | `places/lascaux` | supported | S1 §文献综述 ¶1 | **否** | 与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物 |
| `works/tassili-rock-art-bce2500` | `part_of` | `terms/rock-art` | supported | S1 §文献综述 ¶1 | **否** | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 |
| `places/olduvai-gorge` | `name_source_of` | `terms/oldowan` | supported | S1 §最早的工具 ¶2 | **否** | 该文化得名于坦桑尼亚的奥杜韦峡谷 |
| `places/olduvai-gorge` | `excavation_site_of` | `persons/leakey` | supported | S1 §最早的工具 ¶2 | **否** | 在那里，考古学家路易斯·利基于20世纪30年代发现第一批这种类型的工具 |
| `places/english-lake-district` | `source_of` | `materials/greenstone` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 |
| `places/english-lake-district` | `location_of` | `works/ch01-fig04-bce3500` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料（反向补边） |
| `places/english-lake-district` | `contains` | `places/langdale-pike-axe-factory` | supported | S1 图1.04 图注；§最早的工具 ¶13 | **否** | 绿岩斧，兰代尔派克斧头工场产品 |
| `places/english-lake-district` | `location_of` | `procedures/grinding-polishing` | supported | S1 §最早的工具 ¶13 | **否** | 湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一 |
| `places/langdale-pike-axe-factory` | `part_of` | `places/english-lake-district` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 |
| `places/langdale-pike-axe-factory` | `production_site_of` | `works/ch01-fig04-bce3500` | supported | S1 图1.04 图注 | **否** | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品 |
| `places/lascaux` | `location_of` | `works/cave-painting-bce40000` | supported | S1 §洞穴和岩石绘画 ¶2 | **否** | 学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前40000年到公元前10000年 |
| `places/lascaux` | `associated_work` | `works/tassili-rock-art-bce2500` | supported | S1 §文献综述 ¶1 | **否** | 与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物 |
| `places/arnhem-land` | `location_of` | `groups/arnhem-land-aboriginal-artists` | supported | S1 §洞穴和岩石绘画 ¶1 | **否** | 澳大利亚北部阿纳姆地的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的数百处遗迹 |
| `materials/clay` | `source_of` | `works/pot-bce12000` | supported | S1 §最早的工具 ¶15 | **否** | 该器皿设计生成了一种物的恒定形态，这是对黏土这一材料的成功运用 |
| `materials/clay` | `uses_procedure` | `procedures/pottery` | supported | S1 §最早的工具 ¶15 | **否** | 在这个时期陶器也几乎是很普遍的，而各个文化的技艺、材料和装饰都各有不同 |
| `materials/greenstone` | `derived_from` | `places/english-lake-district` | supported | S1 §最早的工具 ¶13 | **否** | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 |
| `materials/greenstone` | `uses_procedure` | `procedures/grinding-polishing` | supported | S1 §最早的工具 ¶13 | **否** | 工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 |
| `materials/greenstone` | `source_of` | `works/ch01-fig04-bce3500` | supported | S1 图1.04 图注 | **否** | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品 |
| `procedures/levallois` | `procedure_used_by` | `terms/mousterian` | supported | S1 §最早的工具 ¶7 | **否** | 莫斯特（Mousterian）类型……其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成 |
| `procedures/levallois` | `procedure_used_by` | `taxons/homo-neanderthalensis` | supported | S1 §最早的工具 ¶7 | **否** | 这种技术与穴居人有关 |
| `terms/mode-1-to-mode-5` | `includes_unit` | `terms/oldowan` | supported | S1 §最早的工具 ¶3 | **否** | 奥杜韦工具另一个更具时代感的名称是 Mode 1 |
| `terms/mode-1-to-mode-5` | `includes_unit` | `terms/acheulean` | supported | S1 §最早的工具 ¶3 | **否** | Mode 1 用以与阿舍利石器 Mode 2 相区分 |
| `terms/mode-1-to-mode-5` | `includes_unit` | `terms/mousterian` | supported | S1 §最早的工具 ¶7 | **否** | Mode 3，亦即莫斯特类型 |
| `terms/mode-1-to-mode-5` | `includes_unit` | `terms/aurignacian` | supported | S1 §最早的工具 ¶8 | **否** | Mode 4 工具与 47,000 到 41,000 年前欧洲和西南亚的奥瑞纳文化有关 |
| `concepts/three-age-system` | `contains` | `terms/stone-age` | supported | S1 §最早的工具 ¶10 | **否** | 石器时代是托姆森系统总结的三个时代之一，另两个时代是青铜时代和铁器时代 |
| `concepts/three-age-system` | `introduced_by` | `persons/thomsen` | supported | S1 §最早的工具 ¶10 | **否** | 石器时代是丹麦考古学家、克里斯蒂安斯泰恩森·托姆森于19世纪初系统总结的三个时代之一 |
| `institutions/national-museum-of-denmark` | `associated_person` | `persons/daniel-wilson` | supported | S1 §最早的工具 ¶10 | **否** | 威尔逊以三时代系统为依据，在丹麦国家博物馆模仿了托姆森的古器排列方式 |
| `institutions/national-museum-of-denmark` | `associated_person` | `persons/thomsen` | supported | S1 §最早的工具 ¶10 | **否** | 被模仿的是托姆森的古器排列方式 |
| `terms/hunters-and-gatherers` | `associated_person` | `persons/mumford` | supported | S1 §简介 ¶5 | **否** | 芒福德将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者组成的小社会 |
| `persons/leakey` | `discoverer_of` | `terms/oldowan` | supported | S1 §最早的工具 ¶2 | **否** | 在奥杜韦峡谷，利基于 20 世纪 30 年代发现第一批这种类型的工具 |
| `persons/leakey` | `excavated_at` | `places/olduvai-gorge` | supported | S1 §最早的工具 ¶2 | **否** | 该文化得名于坦桑尼亚的奥杜韦峡谷，在那里利基发现第一批这种类型的工具 |
| `persons/leakey` | `associated_person` | `taxons/homo-habilis` | supported | S1 §最早的工具 ¶2 | **否** | 与其相关的奥杜韦工具由利基在奥杜韦峡谷首次发现 |
| `persons/thomsen` | `introducer_of` | `concepts/three-age-system` | supported | S1 §最早的工具 ¶10 | **否** | 石器时代是托姆森于 19 世纪初系统总结的三个时代之一，另两个是青铜时代和铁器时代 |
| `persons/thomsen` | `associated_institution` | `institutions/national-museum-of-denmark` | supported | S1 §最早的工具 ¶10 | **否** | 威尔逊在丹麦国家博物馆模仿了托姆森的古器排列方式 |
| `persons/daniel-wilson` | `associated_institution` | `institutions/national-museum-of-denmark` | supported | S1 §最早的工具 ¶10 | **否** | 威尔逊在丹麦国家博物馆模仿了托姆森的古器排列方式 |
| `persons/mumford` | `author_of` | `publications/transformations-of-man` | supported | S1 §简介 ¶5 | **否** | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现 |
| `persons/mumford` | `associated_person` | `terms/hunters-and-gatherers` | supported | S1 §简介 ¶5 | **否** | 他把文化定义为与组织化生活方式的分离，那种组织方式是狩猎者和采集者组成的小社会 |
| `groups/arnhem-land-aboriginal-artists` | `located_at` | `places/arnhem-land` | supported | S1 §洞穴和岩石绘画 ¶1 | **否** | 澳大利亚北部阿纳姆地的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的数百处遗迹 |
| `publications/transformations-of-man` | `authored_by` | `persons/mumford` | supported | S1 §简介 ¶5 | **否** | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现 |
| `places/mesopotamia` | `location_of` | `terms/sumer` | supported | S1 §美索不达米亚 ¶2 | **否** | 美索不达米亚南部的苏美尔是首个出现文字的早期文明地 |
| `terms/sumer` | `located_at` | `places/mesopotamia` | supported | S1 §美索不达米亚 ¶2 | **否** | 美索不达米亚南部的苏美尔 |
| `terms/cuneiform` | `created_by` | `terms/sumer` | supported | S1 §美索不达米亚 ¶11 | **否** | 苏美尔人以众多的发明而闻名，但其中最重要的还是楔形文字的发明 |
| `terms/banausoi` | `member_of` | `terms/makers-of-things` | supported | S1 §简介 ¶3 | **否** | 手工匠人共享同一个社会身份——器物制造者 |
| `terms/makers-of-things` | `includes_unit` | `terms/banausoi` | supported | S1 §简介 ¶1、3 | **否** | 手工匠人是这一阶层的自称 |
| `terms/makers-of-things` | `contains` | `terms/banausoi` | supported | S1 §简介 ¶3 | **否** | 手工匠人共享同一个社会身份——器物制造者（反向补边） |
| `works/kylix-undated` | `created_by` | `persons/amasis` | supported | S1 图3.01 图注 | **否** | 图3.01 图注写明作者为画家阿玛西斯 |
| `works/kylix-undated` | `illustrated_by` | `persons/amasis` | supported | S1 图3.01 图注 | **否** | 图3.01 图注：杯面作者为画家阿玛西斯 |
| `persons/amasis` | `creator_of` | `works/kylix-undated` | supported | S1 图3.01 图注 | **否** | 图注写明杯面作者 |
| `persons/polykleitos` | `creator_of` | `works/spear-bearer-undated` | supported | S1 §简介 ¶3 | **否** | 执矛人由波留克列特斯设计 |
| `works/spear-bearer-undated` | `created_by` | `persons/polykleitos` | supported | S1 §简介 ¶3 | **否** | 由波留克列特斯设计 |
| `persons/philon` | `author_of` | `publications/mechanike-syntaxis` | supported | S1 §拜占庭 ¶3 | **否** | ¶3 明写编撰 |
| `persons/philon` | `author_of` | `publications/pneumatics-hero` | disputed | S1 §拜占庭 ¶4 | **否** | ¶4 称水磨载于菲隆《气体力学》，但同名著作亦列为希罗论著；源内两说并存，书名归属待核 |
| `persons/philon` | `contributor_to` | `works/automatic-wine-dispenser-undated` | supported | S1 §拜占庭 ¶4 | **否** | ¶4 明写菲隆对自动装置的兴趣（反向补边） |
| `persons/hero-of-alexandria` | `creator_of` | `works/aeolipile-undated` | supported | S1 图3.03 图注 | **否** | 汽转球最初由希罗设计 |
| `persons/hero-of-alexandria` | `author_of` | `publications/pneumatics-hero` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | ¶9 列为希罗论著（反向补边） |
| `persons/hero-of-alexandria` | `author_of` | `publications/mechanics-hero` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | ¶9 列为希罗论著（反向补边） |
| `works/aeolipile-undated` | `created_by` | `persons/hero-of-alexandria` | supported | S1 图3.03 图注 | **否** | 图注写明最初由希罗（亚历山大）设计 |
| `publications/pneumatics-hero` | `authored_by` | `persons/hero-of-alexandria` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | ¶9 列为希罗论著 |
| `publications/mechanics-hero` | `authored_by` | `persons/hero-of-alexandria` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | ¶9 列为希罗论著 |
| `publications/mechanics-hero` | `derived_from` | `works/screw-press-undated` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | 见希罗《力学》（反向补边） |
| `works/screw-press-undated` | `source_of` | `publications/mechanics-hero` | supported | S1 §希腊手工艺品及发明 ¶9 | **否** | 见希罗《力学》 |
| `works/roman-water-mill-undated` | `source_of` | `persons/adam-lucas` | supported | S1 §罗马工艺品及工程建造 ¶1 | **否** | ¶1 明确引用其说法 |
| `persons/adam-lucas` | `derived_from` | `works/roman-water-mill-undated` | supported | S1 §罗马工艺品及工程建造 ¶1 | **否** | ¶1 明确引用其说法（反向补边） |
| `works/roman-shop-signs-undated` | `hosted_by` | `places/pompeii` | supported | S1 §罗马标识、海报及字体 ¶2 | **否** | 标识发现于庞贝废墟（反向补边） |
| `works/roman-shop-signs-undated` | `hosted_by` | `places/herculaneum` | supported | S1 §罗马标识、海报及字体 ¶2 | **否** | 标识发现于赫库兰尼姆（反向补边） |
| `places/pompeii` | `host_of` | `works/roman-shop-signs-undated` | supported | S1 §罗马标识、海报及字体 ¶2 | **否** | 标识发现于庞贝废墟 |
| `places/pompeii` | `located_at` | `places/vesuvius` | supported | S1 §罗马标识、海报及字体 ¶4 | **否** | 庞贝邻近维苏威火山，公元79年毁于其爆发 |
| `places/herculaneum` | `host_of` | `works/roman-shop-signs-undated` | supported | S1 §罗马标识、海报及字体 ¶2 | **否** | 标识发现于赫库兰尼姆 |
| `terms/migration-period` | `predecessor_of` | `terms/roman-iron-age` | supported | S1 §欧洲铁器时代及大迁徙时期 ¶4 | **否** | 来源称罗马铁器时代之后是日耳曼铁器时代，即民族大迁徙时期（反向补边） |
| `terms/roman-iron-age` | `successor_of` | `terms/migration-period` | supported | S1 §欧洲铁器时代及大迁徙时期 ¶4 | **否** | 来源称罗马铁器时代之后是日耳曼铁器时代，即民族大迁徙时期 |
| `places/byzantium` | `named_after` | `persons/byzas` | supported | S1 §拜占庭 ¶1 | **否** | 以希腊国王拜占斯之名命名 |
| `places/byzantium` | `renamed_to` | `places/constantinople-0330` | supported | S1 §拜占庭 ¶1 | **否** | 337年后更名：拜占庭是旧名，君士坦丁堡是新名 |
| `persons/byzas` | `name_source_of` | `places/byzantium` | supported | S1 §拜占庭 ¶1 | **否** | 以希腊国王拜占斯之名命名（反向补边） |
| `places/constantinople-0330` | `renamed_from` | `places/byzantium` | supported | S1 §拜占庭 ¶1 | **否** | 337年后更名 |
| `publications/mechanike-syntaxis` | `authored_by` | `persons/philon` | supported | S1 §拜占庭 ¶3 | **否** | ¶3 明写菲隆编撰 |
| `works/automatic-wine-dispenser-undated` | `contributed_by` | `persons/philon` | supported | S1 §拜占庭 ¶4 | **否** | ¶4 明写菲隆对自动装置的兴趣 |
| `taxons/homo-sapiens` | `contains` | `taxons/homo-neanderthalensis` | supported | S1 §最早的工具 ¶7 | **否** | 穴居人是现代人或智人的一个亚种群（源内措辞；按域内层属关系处理，不作生物分类断言）（反向补边） |
| `terms/sumer` | `creator_of` | `terms/cuneiform` | supported | S1 §美索不达米亚 ¶11 | **否** | 苏美尔人以众多的发明而闻名，但其中最重要的还是楔形文字的发明（反向补边） |
| `persons/amasis` | `illustrator_of` | `works/kylix-undated` | supported | S1 图3.01 图注 | **否** | 图3.01 图注：杯面作者为画家阿玛西斯（反向补边） |
| `publications/pneumatics-hero` | `authored_by` | `persons/philon` | supported | S1 §拜占庭 ¶4 | **否** | ¶4 称水磨等「首次出现在他所著的《气体力学》」；书名与希罗著作重名，待核（反向补边） |
| `places/vesuvius` | `location_of` | `places/pompeii` | supported | S1 §罗马标识、海报及字体 ¶4 | **否** | 庞贝邻近维苏威火山，公元79年毁于其爆发（反向补边） |

## 判据

- `supported`：卡内关系行给出的跨度足以支持这条边。
- `partially_supported`：跨度只覆盖关系的一部分（如只给身份未给时间）。
- `disputed`：原文有相反陈述，边保留但标记为有争议。
- `unverifiable`：跨度无法回查或原文未给出，边仅作待建占位。
