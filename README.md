# My-Agent KDS · 设计史论知识蒸馏系统

把三套互相冲突的参考体系，压成一套**可执行、可重生成、可整包粘贴给别的模型**的契约。本域为设计史论。

<p align="center">
  <img src="assets/preview/graph-force.png" alt="知识图谱 · 力导图视图：1518 个知识元、151 条正式关系" width="100%">
</p>

<p align="center"><sub>力导图视图 · 36 章 1518 个知识元 · 151 条正式关系 · 34 条对端未建 · 点击节点可展开证据</sub></p>

### 看图的两个入口

| 入口 | 看到什么 | 需要什么 |
|---|---|---|
| 本页上图（`assets/preview/*.png`） | 静态高清截图，力导图 + 层级图各一张 | 无，往下滚就能看 |
| GitHub Pages | 可交互的完整图谱：缩放、拖动、按类型/章筛选、点节点查证据 | 仓库 `Settings → Pages → Source: main / (root)` 开启后，访问 `https://824489877-boop.github.io/Zhi-Shi-ku/` |

本机看完整交互版：双击仓库根目录 `index.html`（单文件、零依赖、不联网）。

> **公开版说明**：本仓库不含 `step3/source/` 下的两章教材 OCR 原文（版权原因）。根目录 `index.html` 与 `runtime/build/74-graph.html` 为同源生成物，前者供 Pages 直接托管。

- **第一步**：类型与字段——这条知识是什么、每个值写在哪、什么形式。
- **第二步**：具体知识元——一张卡确切长什么样、字段落在哪一节、怎么校验。
- **第三步**：真实语料——第一章进来后，证据怎么定位、缺的类型怎么补。
- **第四步**：类型的边界审查与发现——哪些类型其实分不开、哪些对象无处安放。
- **第五步**：角色与准入——哪些对象根本不该建卡。建卡前先过四问，三态由四问算出。

五步都是**生成式**：改输入 JSON，跑一条命令，全部产物重算。整个包零依赖，Python 3.9+，不需要 `pip install`。

---

## 结果一览

| 项 | 数量 |
|---|---|
| 启用类型 | 14（核心 6 / 域层 7 / 扩展 1） |
| 受控子类 | 123（第三步补 5，第四步补 14，第五步补 2） |
| 类型专有字段 | 166（第三步补 `time_range`，第四步新增两类 21 个字段） |
| 全局元数据 | 23（必填 8 / 派生 3 / 可选 12） |
| 正文结构 | 12 节（必填 5 / 可选 7） |
| 知识主体小节 | 86（按类型 5–9 个） |
| 关系谓词 | 97（源侧 67 + 本域补充 30） |
| 证据列 | 9 列 + `claim_scope` 五级 + 独立性 6 组 |
| 空白骨架 | 14 份，可直接复制填写 |
| 类型对裁决 | 91 对（声明 32 / 自动 59，语料触发的 30 对全部声明） |
| 硬案例 | 33 条（含 4 条判「不建卡」） |
| 机械门禁 | 卡片 13 条 + 边界 4 类 + 分类账 12 条 + 证据 13 条（E1–E13） + 状态 6 条（S1–S6） |
| 认识论角色 | 7（4 个可建卡 / 3 个硬闸门） |
| 准入 | 四问 + 三态（admit / pending / reject），三态由四问算出，不许手填 |
| 分类账 | 56 个对象（admit 45 / pending 4 / reject 7） |
| 证据层 | 400 条陈述 / 377 条证据 / 377 条证据判读 / 357 条陈述判读 / 1 组组合支持 |
| 状态派生 | 逐陈述 → 字段 → 整卡取最低；`source_count` 按来源计；派生门禁 S1–S6 |
| 已建卡 | 45 张（第 1 章：`samples/` 3 张样张 + `units/` 第一批 10、第二批 12、第三批 8、第四批 4、第五批 8） |
| 索引 | 45 卡 / 5732 个索引词 / 113 条边，中文按二元组切词（零依赖） |
| 关系图 | 58 节点（45 卡 + 13 空节点）/ 8 个连通块 / 2 条桥边 / 配对 46 + 同义 16 |
| 发现层 | 45 KU → 12 Topic → 4 Theme → 7 Dimension → 1 Domain |

<details>
<summary>层级视图（36 章 → 知识元，卡片按章分栏，共 1552 张）</summary>

![层级视图](assets/preview/graph-tree.png)

</details>

**规则层不写知识内容**：五步产物零史实、零人物、零作品、零年代，只有规则、字段、骨架和校验脚本。
第四步的硬案例引用第一章原文的对象与行号，用来**判类型**，不是编出来的卡片。
内容层单独放在 `step3/build/samples/`（3 张试建）与 `step3/build/units/`（按准入台账批量建），
每张卡都带 9 列证据表与派生状态；两层的边界是「卡里可以有史实，规则文件里不许有」。

---

## 目录

```text
my-agent-kds/
├── README.md
├── profile/
│   └── design-history.json            域画像：唯一需要你确认的输入（含 boundary_policy）
├── catalog/
│   ├── types.json                     类型目录：14 类 + 123 子类 + 166 字段契约
│   ├── metadata.json                  元数据 23 字段 + 正文 12 节 + 硬规则
│   ├── roles.json                     七个认识论角色（4 可建卡 / 3 硬闸门）
│   ├── admission.json                 准入四问 + 三态 + R1–R7 裁决表
│   └── predicates-domain.json         本域补充谓词 30 个（真实卡用到、源表未覆盖）
├── adapt.py                           第一步适配器
├── checks/validate_contract.py        契约自检（结构不变量）
├── build/                             第一步产物（勿手改）
│   ├── 01-type-contract.md            类型契约
│   ├── 02-field-contract.md           字段契约
│   ├── 03-schema.json                 机器 schema
│   ├── 04-portable-prompt.md          完整提示词（第一步版）
│   ├── 04b-portable-prompt.compact.md 紧凑提示词
│   └── 05-adaptation-report.md        适配报告
├── step2/                             第二步：具体知识元
│   ├── source-manifest.json           源文件清单（换机器只改这里）
│   ├── extract_sources.py             抽取器：从 11 个源文件抽出卡片形态
│   ├── build_instances.py             生成器：落位、骨架、schema、提示词
│   ├── section-map.json               字段落位表（每类的小节与字段归属）
│   ├── extracted/sources.json         抽取结果（带行号与文件指纹）
│   ├── checks/
│   │   ├── validate_instance.py       卡片校验器（12 条门禁）
│   │   └── fixtures/                  校验器自测夹具（假数据）
│   └── build/                         第二步产物（勿手改）
│       ├── 20-instance-contract.md    一张卡的确切形态
│       ├── 21-type-instance-contract.md  14 类的分组与字段落位
│       ├── 22-instance.schema.json    机器 schema（含谓词、证据、门禁）
│       ├── 23-skeletons/<type>.md     14 份空白骨架
│       ├── 24-portable-prompt-v2.md   完整提示词（第二步版）
│       ├── 24b-portable-prompt-v2.compact.md
│       └── 25-extraction-report.md    抽取与适配报告
├── step3/                             第三步：真实语料
│   ├── source/chapter-01.md           第1章 史前时代（只读快照）
│   ├── probe_chapter.py               形态探测（节/段/图注/名对/年代/OCR 缺陷）
│   ├── chapter-rules.json             本章裁决（证据定位、命名、类型与谓词缺口）
│   ├── build_annex.py                 生成第 10 章来源约定
│   ├── make_test_kit.py               生成外发测试包
│   ├── split_cards.py                 回收：模型返回的整段拆成单卡
│   ├── test-kit/                      外发测试包（7 份，生成物）
│   └── build/
│       ├── 30-chapter-profile.md      探测报告
│       ├── 31-chapter-annex.md        本章约定（并入 v3／v4）
│       ├── samples/                   三张试建卡（term×2 + work×1）
│       ├── units/                     按准入台账批量建的卡（taxons/ terms/ works/ 按 ku_id 分目录）
│       └── batches/                   01–05-batch-cards.md（五批共 42 张）、03b-orphan-endpoints.md（11 个未进台账的关系端点）
├── step4/                             第四步：类型边界与发现
│   ├── inputs/
│   │   ├── pairs.json                 两两裁决 32 对 + 共享字段 + 判据缺陷
│   │   ├── hard-cases.json            33 条硬案例（含候选与判据）
│   │   └── discovery.json             10 个类型发现候选与裁决
│   ├── boundary.py                    生成 40–45（七份产物）
│   ├── checks/validate_boundary.py    边界校验：引用／裁决／闭合／新鲜度
│   └── build/
│       ├── 40-boundary-audit.md       十项机械审查
│       ├── 40b-audit.json             机器摘要（指纹、计数、未覆盖对）
│       ├── 41-pair-matrix.md          91 对矩阵（声明／auto）
│       ├── 42-discovery-report.md     候选与五种下场
│       ├── 43-hard-cases.md           硬案例词典
│       ├── 44-type-map-v2.md          类型拓扑前后对照
│       └── 45-boundary-copy.md        可复制：第 11 章（并入 v4）
├── step5/                             第五步：角色、准入、分类账
│   ├── inputs/ledger.json             逐对象判定（只写四问，不写结论）
│   ├── admission.py                   生成 50–53
│   ├── checks/validate_catalog.py     分类账校验（12 条）
│   └── build/
│       ├── 50-role-admission.md       可复制：第 12 章
│       ├── 51-catalog.md              分类账（人读）
│       ├── 51b-catalog.json           机器摘要（三态、待建、待决）
│       ├── 52-mention.md              mention 表（reject，可复活）
│       └── 53-role-cases.md           角色判例
├── step6/                             第六步：证据、判读、状态派生
│   ├── span.py                        定位解析：§节名 ¶段序／图注／跨段
│   ├── yamlite.py                     零依赖 YAML 子集读写（三件套用）
│   ├── derive.py                      派生纯函数：陈述→字段→整卡取最低
│   ├── evidence.py                    生成证据表 9 列 + 三件套 + 第 13 章
│   ├── status.py                      派生比对、报告、--fix 回写 frontmatter
│   ├── inputs/
│   │   ├── evidence.json              证据行（可手改；--emit 出候选）
│   │   └── reviews.json               判读（可手改；每条必带 claim 值快照）
│   ├── backfill_claim_snapshot.py     给旧判读补 claim 快照（默认只看）
│   ├── checks/validate_evidence.py    E1–E13 + S1–S6
│   ├── checks/validate_registry.py    R1–R6：卡片文件 ↔ 登记表 ↔ 章节表
│   ├── checks/selftest_fingerprint.py 反测：改一个值，判读必须失效
│   └── build/
│       ├── evidence/<类型>/<slug>.md  每卡一份 9 列证据表
│       ├── evidence/_review.yml       证据行级判读
│       ├── evidence/_claim_reviews.jsonl  陈述句级判读
│       ├── evidence/_support_bundles.yml  组合支持
│       ├── evidence/_claim_history.jsonl  失效判读归档（快照对不上自动记账）
│       ├── 60-evidence-contract.md    可复制：第 13 章
│       ├── 61-evidence-report.md      本批证据与判读的账
│       ├── 62-status-report.md        派生差异报告
│       ├── 62b-status.json            机器摘要
│       └── 63-status-contract.md      可复制：第 14 章
├── runtime/                           运行时：索引、关系图、发现层（产物勿手改）
│   ├── inputs/structure.json          发现层规则：Topic／Theme／Dimension 的归位表
│   └── build/
│       ├── 71-index.json              机器索引：卡表／倒排／字段表／关系边
│       ├── 71-index.md                人读报表：类型分布、字段覆盖、连接状况
│       ├── 72-graph.json              关系图：节点／边／连通块／配对／桥边
│       ├── 72-graph.md                人读报表：块、配对、桥、度数
│       ├── 73-structure.json          五层：KU→Topic→Theme→Dimension→Domain
│       ├── 73-structure.md            人读报表：树、维度覆盖矩阵、空缺
│       ├── 74-graph.html              层级版：单文件、内嵌数据、离线可用
│       └── 75-force.html              力导版：同一份数据，位置由物理算出来
├── graph_force.py                     力导图生成器（布局在 Python 里算，页面只渲染）
├── rebuild.py                         一键重建：按依赖顺序重跑七步（5.5 秒）
├── new_card.py                        起一张新卡／把已有卡登记进库
└── portable/                          单文件可复制版
    ├── build_portable.py              合并生成器
    ├── My-Agent-KDS-portable.md       完整版（两步合并，无章节约定）
    ├── My-Agent-KDS-portable-v3.md    ＋第 10 章本章来源约定
    ├── My-Agent-KDS-portable-v4.md    ＋第 11 章类型边界与发现
    ├── My-Agent-KDS-portable-v5.md    ＋第 12 章角色与准入
    ├── My-Agent-KDS-portable-v6.md    ＋第 13–14 章证据判读与状态派生（当前该用这份）
    └── My-Agent-KDS-portable.compact.md 紧凑版
```

---

## 快速开始

```bash
cd my-agent-kds

# 第一步
python adapt.py
python checks/validate_contract.py

# 第二步（需要源材料在位）
python step2/extract_sources.py          # 读源文件，抽形态
python step2/build_instances.py          # 生成 20 份产物
python step2/checks/validate_instance.py step2/checks/fixtures/test-object-1900.md

# 第三步：真实语料
python step3/probe_chapter.py            # 量出本章形态
python step3/build_annex.py              # 生成本章约定
python step2/checks/validate_instance.py step3/build/samples

# 第四步：类型边界与发现
python step4/boundary.py                 # 生成 40–45
python step4/checks/validate_boundary.py # 引用、裁决、闭合、新鲜度

# 第五步：角色与准入
python step5/admission.py                # 生成 50–53
python step5/checks/validate_catalog.py  # 三态可算、引用可查、卡账一致

# 第六步：证据、判读、状态派生
python step6/evidence.py --emit          # 首次：按卡自动选句，出候选证据行
python step6/evidence.py                 # 生成证据表 + 三件套 + 第 13 章
python step6/status.py                   # 派生比对，出差异报告（不写卡）
python step6/status.py --fix             # 差异判完后回写 frontmatter
python step6/checks/validate_evidence.py # E1–E13 + S1–S6
python step6/checks/selftest_fingerprint.py  # 反测：改值必被抓、重审必放行
python step6/backfill_claim_snapshot.py  # 旧判读补快照（确认值没动过再加 --write）
python step2/checks/validate_instance.py step3/build/units   # 批量建的卡也要过 G1–G13

# 合并单文件
python portable/build_portable.py        # 重出 v3 / v4 / v5 / v6

# 外发测试（拿 v4 去别的模型试）
python step3/make_test_kit.py            # 生成测试包
python step3/test-kit/split_cards.py step3/test-kit/_selftest.md   # 先自测工具链
python step3/test-kit/split_cards.py received-A.md                 # 回收模型输出

# 运行时（卡片进来之后）
python index.py                       # 索引 + 倒排
python index.py -q 三时代              # 检索
python graph.py                       # 关系图：块／配对／桥
python graph.py --path oldowan levallois
python structure_build.py             # 五层发现
python structure_build.py --topic 岩画
python graph_html.py                  # 层级版 74-graph.html
python graph_force.py                 # 力导版 75-force.html
python rebuild.py                     # 一条命令按依赖顺序重跑上面七步

# 一致性：一条命令跑完 15 项生成物、7 项门禁与 1 项反测
python check_pipeline.py

# 或者逐项（改了输入没重跑，会立刻报）
python adapt.py --check
python step2/build_instances.py --check
python portable/build_portable.py --check
python step3/probe_chapter.py --check
python step3/build_annex.py --check
python step3/make_test_kit.py --check
python step4/boundary.py --check
python step5/admission.py --check
python step6/evidence.py --check
python step6/status.py --check
python index.py --check
python graph.py --check
python structure_build.py --check
```

`--check` 返回非零就重跑对应生成器。`step2/extract_sources.py --check` 在源材料不在本机时返回 2 并列出缺失项，
**不动**已有 `sources.json`——只带走生成物也能继续用。

---

## 第二步怎么用

1. **拿骨架**：`step2/build/23-skeletons/<type>.md`，复制一份改成 `<slug>.md`。骨架已按该类的小节把字段名排好，只留空值。
2. **填卡**：按 `20-instance-contract.md` 的规则写。每个值后面必须有 `S1`、`S2` 或 `未核`。
3. **校验**：`python step2/checks/validate_instance.py <你的卡>`，12 条门禁全过才算成型。
4. **给别的模型**：用 `portable/My-Agent-KDS-portable-v4.md` 一份就够（详见下一节）。

校验器的判定不是猜的：类型、子类、小节、谓词、枚举、未知标记，全部从 `22-instance.schema.json` 读。改契约 → 重建 → 校验标准同步变。

---

## 给别的模型：单文件版

| 文件 | 体积 | 用在哪 |
|---|---|---|
| `My-Agent-KDS-portable.md` | 42KB | 只要通用契约，不带任何章节约定 |
| `My-Agent-KDS-portable-v3.md` | 47KB | 处理**第 1 章**（无页码、图注即锚点） |
| `My-Agent-KDS-portable-v4.md` | 57KB | v3 ＋ 第 11 章类型边界与发现 |
| `My-Agent-KDS-portable-v5.md` | 61KB | v4 ＋ 第 12 章角色与准入 |
| `My-Agent-KDS-portable-v6.md` | 69KB | **默认用这份**：v5 ＋ 第 13–14 章证据判读与状态派生 |
| `My-Agent-KDS-portable.compact.md` | 9KB | 上下文紧、或只做初稿。字段只列名不列规则 |

v6 与 v5 的差别只有两章：证据 9 列与三件套（第 13 章）、状态派生与回写（第 14 章）。
v5 与 v4 的差别只有一章：角色七值、准入四问、R1–R7 裁决表、分类账格式。
v4 与 v3 的差别也只有一章：类型从 12 类增至 14 类、类型对裁决表、33 条判例、粒度规则、四种不建卡。
若对方的上下文已经被 v3 占满，可以只补贴 `step4/build/45-boundary-copy.md` 这一份增量。

粘贴方式（三步）：

1. 整份作为**系统提示词**，或对话的第一条消息；
2. 追加一句：「现在按上述契约处理我发来的来源文本，一次一篇，输出一张卡」；
3. 每发一篇源文本，模型输出一张卡。

三条防线写在提示词开头：**没来源就写「未核」**、**关系不进内容区**、**不自封已核实**。对方模型不会替你补史实。
第四步又加了第四条：**判据优先于名称**——类型按 `test` 判，不按名字像什么判。

回填本库前，先跑 `python step2/checks/validate_instance.py <卡>`：12 条门禁会挑出缺节、谓词越界、占位残留、自封状态。

---

## 第三步：真实语料怎么进

1. **先探测，不改契约**：`python step3/probe_chapter.py` 量出节数、段数、图注、中英名对、年代表达与 OCR 断裂，落成 `30-chapter-profile.md`。这一步不判断对象是什么类型。
2. **再做裁决**：`chapter-rules.json` 记录本章的四类约定——证据定位形式、命名规则、类型/字段/谓词缺口、OCR 处置。每条都要能指到具体行号。
3. **补位而不是预先设类**：本章补了 5 个子类、1 个字段、8 个谓词。起因都写在 `31-chapter-annex.md` 的 10.4–10.6。
4. **重建**：`adapt.py` → `build_instances.py` → `build_annex.py` → `build_portable.py`，全链路 `--check` 应无漂移。
5. **试建卡**：`step3/build/samples/` 三张样张，`validate_instance.py` 0 错。通过后才批量建。
6. **批量建卡**：按 `step5/build/51b-catalog.json` 的 `to_build` 分批建到 `step3/build/units/`，每批走完
   `evidence.py` → `status.py --fix` → `validate_evidence.py` 才进下一批。第一批 10 张的整包在
   `step3/build/batches/01-batch-cards.md`；台账里对应的 10 行要补 `"built": true, "card": "…"`，
   否则 `51b-catalog.json` 仍把它们算作待建。

本章最特殊的一条：**没有页码**。`source_span` 只用 `§节名 ¶段序`、`图1.0X 图注`、以及跨块拼接 `¶4+¶9`。不许写 p.xx。

---

## 第四步：类型的边界审查与发现

第三步的问题是「这一章缺什么」，第四步的问题是「这套类型本身站不站得住」。

### 审查：十项机械检查

`python step4/boundary.py` 产出 `40-boundary-audit.md`，十项都由脚本算：

| 项 | 查什么 | 第四步查出什么 |
|---|---|---|
| A1 | 每类是否有回答／判据／边界／本域口径 | 14 类齐全 |
| A2 | 判据本身是否成立、降级路径是否可达 | **6 处缺陷**：term 的「用法」判据把四个子类排除在外；work 没定粒度；place 排不掉机构；institution 排不掉血缘群体；concept 排不掉 movement；movement 的降级路径指向不存在的子类 |
| A3 | 字段同名（同 id 跨类） | 6 组，其中 `boundary_note` 是有意复用 |
| A4 | 中文名撞车 | 4 组，各有类型前缀，不改 |
| A5 | 子类同名 | `other` 全类兜底；`textile` 在 work／material 各一份，含义不同 |
| A6 | 时间字段命名 | **13 种**（date／publication_year／time_range／existence_range…），不合并 |
| A7 | 每类是否有粒度字段 | 14／14 具备 |
| A8 | 扩展类型的降级路径 | 原路径不可达，已补 `term/style_name` |
| A9 | 语料覆盖 | `movement` 0 实例，边界未受检验 |
| A10 | **判定闭包** | 91 对里 32 对声明；语料触发的 30 对 100% 声明 |

### 发现：五个候选只有五种下场

`42-discovery-report.md`。门槛是 **≥5 个可区分实例**，不足必须给退路。

| 候选 | 裁决 | 理由 |
|---|---|---|
| `taxon` 分类群 | **新增** | 6 实例（能人、智人、穴居人…）；person 要求个体，term 太薄 |
| `group` 人群 | **新增** | 源卡 2 张 family 无落点 + 第 1 章族群／社群；institution 要求章程 |
| `material` 材料 | **转正** | 10 种材料名，5 种满足判据，由扩展层升域层 |
| `movement` 流派 | **暂缓** | 0 实例；降级会误伤后文的流派章节，补好落点再议 |
| `family` 家族 | **路由** | 不作独立类型，作 `group/family` 子类（推翻第一步的整类停用） |
| 书写系统／工业复合体／纹样／器物组合 | **不设** | 证据不足，或只是属性与派生视图 |
| 断代方法 | **路由** | 已有 `procedure/analytical_method` |

### 判定闭包：这一节是第四步的核心

不靠通读类型说明找冲突，而是反过来做：

1. 每个硬案例记下「当时并列考虑过哪几个类型」；
2. 这些候选集合反推出**必须裁决的类型对**；
3. `pairs.json` 少写一对，`validate_boundary.py` 就报错。

改类型、加语料后重跑，缺口自动暴露。这比「人工过一遍 91 对」可靠，也不会随着类型变多而失效。

### 33 条硬案例

`43-hard-cases.md`。每条只有三样东西：候选、裁决、一句判据。它们不是示例卡，是判例——
「兰代尔派克斧头工场」只有地名与产出、没有成员与组织，所以是 `place/site` 而不是 `institution`；
「手斧」讲过型制也给了单件图，所以允许 `scope=type` 与 `scope=instance` 两卡并存；
「绳文」既是文化又是时期，但 `sub_type` 是单值，只能取一个、另一个写进 `scope_note`。

---

## 第五步：角色、准入与分类账

第四步问「这套类型站不站得住」，第五步问「这个对象该不该建卡」。顺序上调了一步：
**先过准入，再判类型**。没过准入的对象去看类型表，一定会被硬塞进某一类。

### 角色：与类型正交的第三个维度

类型答「是什么」，角色答「在这项研究里扮演什么」。七个值，四个可建卡：

| 可建卡 | 不可建卡（硬闸门） |
|---|---|
| `subject` 研究对象、`actor` 行动者、`context` 背景、`source_document` 证据文献 | `mention_only` 仅提及、`subject_matter` 作品题材、`apparatus` 学术装置 |

后三个**一律不建卡**，进 mention 表。这一条挡掉的不是小东西：被作品描绘的纹样、只在致谢里出现的名字、
参考文献里的书目条目，都属于「看起来像知识元、其实只是文本装置」的对象。

### 准入四问，三态由四问算出

四问：**断言**（有超出名字的陈述吗）、**端点**（是关系里不可替代的一端吗）、**区分**（能与既有卡分开吗）、
**角色**（可建卡吗，硬闸门）。结论不手填，按 `catalog/admission.json` 的 R1–R7 顺序算：

| 序 | 条件 | 结论 |
|---|---|---|
| R1 | 角色不可建卡 | `reject` |
| R2 | 消歧结论 `undecided` | `pending` |
| R3 | 断言否、端点否 | `reject` |
| R4 | 断言否、端点是 | `pending` |
| R5 | 区分否（范围未定） | `pending` |
| R6 | 区分否（不是独立对象） | `reject` |
| R7 | 其余 | `admit` |

台账的每一行只写四问与依据，**没有 verdict 字段**——写了也要与算出的结论一致，否则 `validate_catalog.py` 报 C3。
这就是「不许自封 admit」从一句嘱咐变成机械约束的地方。

### 第 1 章的账：56 个对象

| 结论 | 数 | 说明 |
|---|---|---|
| `admit` 建卡 | 45 | 已建 45，待建 0（第 1 章内容层完成） |
| `pending` 待决 | 4 | 东非直立人（有端点无断言）、书写系统（范围未定）、丹麦、美索不达米亚（背景无断言） |
| `reject` 不建 | 7 | 两部书目条目、绳纹图案（题材）、复合工具与三种斧形（属性／变体）、碳年代测定（无断言）、坦桑尼亚（仅提及） |

七种角色都有实例——这是本章语料的运气，不是设计：史前章同时有器物、材料、物种、人群、地点与文献。

`pending` 与 `reject` 的区别不是「重不重要」，是**缺什么**：pending 有断言或端点但身份未定，reject 是连断言都没有，
或内容根本不属于它。两者都要写复活条件，都记在表里等下一次被判。

---

## 第六步：证据、判读与状态派生

第五步定「该不该建卡」，第六步定「卡上写的这句話算不算数」。三件事按顺序落地：

### 一条陈述有一个指纹

卡片 `## 知识主体` 三列表的每一行是一条陈述，身份是内容指纹：

```
claim_id = "claim-" + sha1(ku_id + "|" + 字段 + "|" + 值去空白)[:16]
```

改一个字，指纹就变，挂在旧指纹上的判读随即失效。

**但指纹自己算、自己比是恒真的。** 判读输入如果只写「卡 + 字段」，挂接时再按当前值现算指纹，
那等于拿现值跟现值比，改了值照样全绿——这个漏洞被实测抓到过一次（把 `neolithic.time_range`
的 2300 改成 2000，18 项检查一项没报）。补丁是：**每条判读必须带 `claim`，抄下被审那一刻的值原文**，
挂接前先比快照，不符即作废、归档、非零退出。

```json
{"card": "neolithic", "field": "time_range", "claim": "公元前 7000 年至公元前 2300 年",
 "outcome": "supported", "reason": "¶11 原文直接给出年代区间"}
```

现在这件事由三道独立机制兜住：`evidence.py` 直接拒绝生成（并写 `_claim_history.jsonl`）、
门禁 E13 逐条比快照、派生 S1 把该卡压回 `unverified`。
`step6/checks/selftest_fingerprint.py` 把这段验证做成可重复执行的四步，跑在 `check_pipeline.py` 里。

`## 描述`、`## 来源语境`、`## 关系`、`## 验证状态` 都不算陈述：前两个是摘要与画像，关系有自己的门禁，最后一个是派生的结果。

### 三件套，都是生成物

| 文件 | 粒度 | 存什么 |
|---|---|---|
| `_review.yml` | 证据行级 | `claim_ids` / `stance` / `support_review` / `reviewed` / 方法 / 备注 |
| `_claim_reviews.jsonl` | 陈述句级 | `outcome` / `source_reviews` / 理由 |
| `_support_bundles.yml` | 组合级 | 成员证据 + 各自 `role` + `joint` |

**审阅完成 ≠ 支持成立**。`reviewed: true` 只说明有人看过，`support_review` 才说明看完的结论。
一条证据可以「看过了」而结论是 `pending`，在派生里等同于「没有支持」。

`_support_bundles.yml` 只在一种情况下用：把成员拆开，任何单独一条都不足以支撑整句。
本批有一个真例——图1.02 的 `format_structure`：¶4 只给三种形制的器形描述，图注才指明图中是阿舍利手斧，
两条合起来才成立「图1.02 所示器形属三种形制之一」。

### 状态是算出来的

```
每条事实陈述 → 一个状态 → 字段取最低 → 整卡取最低 → evidence_status
```

| 条件 | 状态 |
|---|---|
| 无证据行，或支持关系未确认，或判读为 `partial`／`unsupported`／`unverifiable` | `unverified` |
| 判读 `supported`、证据已确认、同一独立性分组 | `source_backed` |
| 同上，但 ≥2 个独立分组、无未决冲突 | `partially_verified` |
| 人工完整核实 | `externally_verified`（脚本永不赋值，也永不自动降级） |

`confidence` 走另一条线：有缺口（空字段、未核值、未决判读）→ `low`；全有支持但仍单源 → `medium`；
全部独立印证 → `high`。**状态管有没有证据，confidence 管有没有缺口**，两件事不合并。

单源封顶：`independence_group` 由来源决定（`book_<doc_id>`），同一本书的不同章节同组。
只用一本书建卡时 `partially_verified` **结构上不可达**——这不是判读偷懒，是只有一本书。

### 第一次跑出的三处差异

`status.py` 首轮报告了 3 处「卡上」与「派生」不一致，逐条判完才回写：

| 卡 | 字段 | 卡上 | 派生 | 判的是什么 |
|---|---|---|---|---|
| `oldowan` | `confidence` | `low` | `medium` | 核心字段齐、无未核值，缺口其实没有，`low` 填保守了 |
| `acheulean` | `evidence_status` | `source_backed` | `unverified` | `time_range` 写了「延续至奥杜韦衰落之后」，原文只说 170 万年前开始传播 → 判 `partial` |
| `ch01-fig02` | `evidence_status` | `source_backed` | `unverified` | `visual_features`、`attribution_status` 两个核心字段未核 |

第二处不是改状态了事：卡片值超出原文，改的是**值**（现作「约 170 万年前起」），改完判读重跑，
`claim_id` 随之变化，旧判读自动对不上——这正是指纹要管的事。

### `--fix` 的边界

| 改 | 不改 |
|---|---|
| frontmatter 的 `evidence_status` / `confidence` / `source_count` | 正文一个字符 |
| 只在该值 ≠ 派生值时 | `externally_verified`（人工值优先） |

正文「## 验证状态」里那句「证据状态 `source_backed`」会因此过时。脚本不改它，只在报告里列成
「需人工同步的正文」——那句话是人写的摘要，改了就是替人下结论。本批改完剩 0 处。

### 门禁

E1–E13 查证据本身（id 形状、来源一致、定位可解析、引文逐字、受控值、判读双向覆盖、指纹一致、组合成员、
未核与证据不并存、stance 不自相矛盾、无孤儿判读、判读快照与现值一致）；S1–S6 查派生（三个值一致、
取最低没被绕过、有未闭合字段不得 ≥`source_backed`、`partially_verified` 必须能指出 ≥2 个分组）。

E13 是补上去的，理由写在上面「一条陈述有一个指纹」里：没有它，其余十二条都能在「值被改过」的情况下全绿。

### 反测：漏洞不复发，靠能重跑的证据

`step6/checks/selftest_fingerprint.py` 在临时副本里做四件事，原件一个字节不动：

| 用例 | 动作 | 期望 |
|---|---|---|
| A | 什么都不改 | `evidence.py --check` 通过 |
| B | 把一个字段值改一个字 | 报「判读失效」，非零退出，不生成产物 |
| C | 保留判读条目、拿掉 `claim` 快照 | 报「缺值快照」 |
| D | 改值并同步快照、重跑生成物 | 通过——门禁是「变了要重审」，不是「不许变」 |

B 与 D 是一对：只挡不认，就会逼人把审查记录改写成背书；只认不挡，就是原来的漏洞。
四个用例都过，才说明「判读钉在被审的那句话上」这句话是真的。这一项挂在 `check_pipeline.py` 里，
所以每次说「这版干净」，都是重新证过的。

---

## 运行时：索引、关系图、发现层、汇总裁决

前六步管「一张卡对不对」。运行时管「四十五张卡放在一起是什么」。四个脚本，各自一份 JSON + 一份人读报表，
全部零依赖、全部可 `--check`。

| 脚本 | 回答的问题 | 产物 |
|---|---|---|
| `index.py` | 库里有什么，在哪 | `71-index.json`（卡表／倒排／字段表／关系边）、`71-index.md` |
| `graph.py` | 它们怎么连，哪块散着，哪条边最经不起改 | `72-graph.json`、`72-graph.md` |
| `structure_build.py` | 能归成几层，哪一面完全没材料 | `73-structure.json`、`73-structure.md` |
| `graph_html.py` | 这张图长什么样，点开看 | `74-graph.html`（单文件，双击即开） |
| `graph_force.py` | 换个读法：谁和谁真的连着 | `75-force.html`（力导版） |
| `rebuild.py` | 改完内容，产物跟上 | 终端七行，失败即停 |
| `new_card.py` | 起一张新卡／把它登记进库 | 一张空骨架卡，或一条登记 |
| `check_pipeline.py` | 这版能不能说干净 | 终端一张 22 行的表 |

### 索引：找得到

中文没有分词依赖，按**二元组**切词，原串本身也留一个词；英文按词切，英文虚词与中文高频二组进小停用表。
标题权重 8、别名 6、英文名 4、标签 3、字段值 2、描述 1，检索时按文档长度开方归一，整串字面命中另加重排。
45 张卡压成 5732 个词。

```bash
python index.py -q 三时代
python index.py -q 手斧 打磨 --top 5
```

### 关系图：连得对不对

113 条边、58 个节点（45 张卡 + 13 个标了「待建」的空节点）。跑出来四件事：

1. **分成 8 块**。最大两块 17 张（新石器—磨制—岩画—分期—学科史）与 15 张（早期石器工业—人科—发现者）；
   三本专著里有两本各成一块孤岛，出边为 0——它们在本章确实只被提了一句。
2. **2 条桥边**：`sickle-18000bp → neolithic`、`cave-painting → paleolithic`。拆掉任一条，所在块就分成两半。
3. **配对**：46 条按契约逆词配上，16 条按同义逆词配上，14 条缺反向，17 条谓词无逆词（`associated_*` 一族），
   20 条对方卡未建。
4. **三处契约问题**，都是跑图才露出来的：
   - **逆词表不是对合**。`22-instance.schema.json` 里 `part_of → contains → member_of → contains`，
     86 条里就这 2 条对不上；卡片实际又用 `includes_unit` 与 `part_of` 配对，`includes_unit` 与 `contains` 同义并存，
     于是同一族关系有三个名字。表里记成「同义逆词」，不硬判成错。
   - **缺「年代归属」谓词**。3 条「器物 → 时期」用的是 `part_of`，语义却不是「组成部分」；
     受控 97 谓词里没有 `dated_to`／`belongs_to_period`，时代卡也就写不出自然的反向。
   - **14 条真缺反向**：11 条是对端卡漏写（如 `oldowan predecessor_of acheulean`，阿舍利卡没有 `successor_of`），
     3 条是「器物 → 时期」那一族。**这 14 条没动卡**：改卡要重同步五个批次包，等下一轮一起做。

### 发现层：五层里只有一层是事实

`KU → Topic → Theme → Dimension → Domain`。四十五张卡归成 12 个 Topic（石器工业 7、石器器物 7、
分期 5、遗址 5、学者 5、岩画 3、人科 3、文献 3、陶器 2、木作 2、材料 2、社会形态 1），
再并成 4 个 Theme（造物与技术 23、时间与主体 9、知识生产 8、空间与地点 5），横切 7 个分析维度，落在 1 个域上：

```
设计史 · 第1章 史前时代（45 KU）
├─ 造物与技术（23）  石器工业／石器器物／陶器／岩画／木作／材料
├─ 时间与主体（9）   分期与三时代／人科演化／社会形态
├─ 空间与地点（5）   遗址与地点
└─ 知识生产（8）     学者与学科／文献
```

**这一层不是源内断言**：KU 是卡片，上面四层是 `runtime/inputs/structure.json` 里的规则算出来的分组。
规则写明「类型 + 子类 + 标签」的合取与先后，脚本只做归位与计量。有卡无处可去、规则命中 0 张、
字段名拼错，一律报错停下——新卡进来必须归位，这是这一层唯一的硬约束。

跑出来的空缺最值得看：形态与结构 27/45、意义与解释 39/45、时间 35/45 都算够，
但**材料 16/45、技术与工序 20/45、功能与用途 15/45 都偏薄**，而且「时间与主体」这一题在材料与功能上完全为零——
本章谈分期与演化时，确实没怎么说材料与用途。这是改判读改不动的，只能换来源。

### 图：能看的版本

账是给人核的，图是给人看的。`graph_html.py` 把上面三份产物合成一个 HTML：单文件、内嵌数据、双击即开，
不联网、不引外部脚本、不走 CDN。四层压在一条竖直轴上，右栏点谁看谁。

| 交互 | 做什么 |
|---|---|
| 点节点 | 右栏出判据：类型、归位路径、证据状态与 confidence、几人入几人出、关系表；关系行可点，直接跳过去 |
| 滚轮 / 拖动 | 缩放、平移；「重置视图」回到全览 |
| 搜索 | 命中知识元、主题、簇、谓词；命中项标橙，右上角报数 |
| 四个复选 | 主题层级／正式关系／对端未建／桥边，各自开关一层线 |
| `#slug` | 深链：`74-graph.html#acheulean` 直接打开那张卡（也用于截图验收） |

图里最容易骗人的地方，就写在右栏第一段：**只有最下一层是事实**。上面三层是规则归位，换
`structure.json` 就换结构；虚线只说明某张卡的「## 关系」表写了这一行，不代表作者说过，也不保证双向。
桥边用琥珀色单列，是因为拆掉它整块就断——那是最经不起改的断言，也就不该藏在一堆浅线里。

先生成后比对的规矩没变：`python graph_html.py --check` 重算一遍逐字节比。另外它落盘前会用
`node --check` 过一遍内联脚本的语法：白屏是最难查的故障，HTML 打开不报错、只有一片空白，
所以这一关拦在写文件之前（没装 node 就跳过，不挡生成）。

### 力导图：同一份数据的另一种读法

层级版把每张卡都摆得整整齐齐，代价是它**看不出谁和谁真的没关系**。库里 127 个已挂载知识元中，
**115 个一条关系边都没有**——在层级版里它们照样整齐地排在簇下面，和有关系的那 12 个长得一样。
`graph_force.py` 换一种读法：只给物理规则，位置自己长出来。

| 力 | 作用 | 谁受它管 |
|---|---|---|
| 斥力 `ch_i·ch_j/d²` | 所有节点互相推开，半径大的推得更狠 | 全部 |
| 弹力 `(d-rest)·w` | 一条边把两端拉到 rest 附近 | 全部 |
| 锚点 `(anchor-x)·k` | 把层级节点按在排版算好的位置上 | 域／主题／簇／未挂载卡 |
| 向心 `0.015·alpha` | 往中心收，防止整团漂走 | **只有卡片** |

**这张图里位置分两种**，说清楚比假装都是算出来的诚实：

- **算出来的**：每张卡的位置。它只有一个来源——连到它所在簇的那根弹簧，加上周围节点的斥力。
  所以一团密不等于关系密，也可能只是同属一簇；真正的判据在右栏的「关系」一节，每一条都能点。
- **排版定的**：域在中心，四个主题四等分，十二个簇按角度落在椭圆环上，未挂载的 34 张在外环。
  环是**椭圆**不是圆，因为画布是 16:9，圆环必然左右各空一大块。

几处刻意的选择：

- 斥力**截断在 340px**。超过这个距离不再互相推——簇与簇分开靠锚点，不靠让 191 个节点互相推，
  那样只会得到一团均匀的糊，且数值上很容易炸（第一版就炸了：速度没有归一，飞出去几千像素）。
- 温度 `alpha` 从 1 退火到 0.018，共 400 步，速度每步乘 0.4。收敛判据不是「看起来差不多」，
  而是终端报的末速：`vmax < 0.2` 才算停。同时报**重叠对数**，落图前必须是 0。
- 布局在 **Python** 里算完再嵌进去，页面打开就是定局，不会先抖三秒；也正因为如此 `--check`
  能逐字节比。页面里的 JS 只在拖拽与「重新排布」时重算，用的是同一组常数——两边必须一起改。

| 交互 | 做什么 |
|---|---|
| 点节点 | 右栏出判据并高亮它的邻域，其余压暗；选中的点放大 1.8 倍，总览缩放下也找得到 |
| 拖节点 | 拖动时有物理响应，松手后按 0.2 的温度回弹收敛 |
| 拖空白 / 滚轮 | 平移、缩放；滚过 1.45 倍自动显示卡片标签 |
| 重新排布 | 撒点重来一次，与 Python 同一套公式，收敛结果同类 |
| 图例 | 点任一类型即隐藏该类，方便看剩下的（未挂载、对端未建各有独立图例） |
| `#slug` | 深链：`75-force.html#acheulean` 直接打开并居中那张卡 |

力的常数都集中在文件头（`CH_BASE`／`CH_K`／`REST_*`／`ANCHOR_K`／`CUT`／`R_*`），
调参不用翻代码；但改完要同时改页面里的 JS 常量，否则「重新排布」的结果和初始布局会不一致。

### 汇总裁决

```bash
python check_pipeline.py          # 15 项生成物 + 7 项门禁 + 1 项反测，约 36 秒
python check_pipeline.py --only gate -v
```

任何一项非零退出，它也非零退出。反测过两次：往 `71-index.md` 末尾加一个字节，`index.py --check` 立刻报漂移；
把 `structure.json` 里 `publications` 那条规则删掉，三张专著卡改为落进「未挂载」带，
产物照常生成、图上多一条带——缺规则是内容问题，不该拦住出图；
把 `themes` 里某个 Topic 名改成不存在的 id，则当场报错、不出产物：那是规则写错，算出的是错答案。

---

## 加一章：从落卡到出图

一章新材料进库只有一条路，四步，每步都能单独跑：

```bash
python new_card.py --type work --sub building --slug crystal-palace-1851 \
    --title "水晶宫（The Crystal Palace）" --en "The Crystal Palace" --doc ch02
# 填内容：## 描述、## 知识主体（每个值后带 S1；源内没有就留空，别写「未载」）
python step2/checks/validate_instance.py step3/build/units/works/crystal-palace-1851.md
python new_card.py --register crystal-palace-1851
python rebuild.py
```

顺序不能换。`new_card.py` 只起骨架，**不登记就等于这张卡不存在**——因为「库里有哪几张卡」
由 `step6/inputs/evidence.json` 的 `cards` 决定，不由 `units/` 目录决定。这一步漏了，
四个生成器照样全绿、图照样出，只是静默少一张。`validate_registry.py` 的 R1 就是为这个漏法写的。

登记之后卡立刻进索引和图，但**不会自动知道它归哪一簇**：

| 状态 | 图上表现 | 处置 |
|---|---|---|
| 类型／子类命中某条 Topic 规则 | 直接落进那一列 | 无 |
| 一条规则都没命中 | 落到底部「尚未挂载主题（N）」带，空心灰圈 | 去 `structure.json` 补规则，或改卡的子类 |

未挂载不阻塞出图，这是刻意的分界：**加新章时缺规则是常态，配错规则才是事故**。
所以「无处归位」进带、「Theme 指向不存在的 Topic」直接报错不出产物。

第二章要额外动两处：

```jsonc
// runtime/inputs/structure.json
"chapters": [ { "id": "ch01", "zh": "第1章 史前时代" },
              { "id": "ch02", "zh": "第2章 设计史" } ],   // 少这一行，章节表里它叫「ch02（未配章名）」
"topics": [
  { "id": "architecture", "zh": "建筑与展陈",
    "rule": { "types": ["work"], "sub_types": ["building", "exhibition_design"] } }
]
```

规则是「类型 + 子类 + 标签」的合取，按 `topics` 数组顺序先到先得。实测过一遍：
三张 `work/building|furniture|graphic` 的卡进来 → 图 45→48 卡、未挂载 3、底部多一条带；
补三条规则后 → 未挂载 0、Topic 12→15，**其余 45 张卡的归位一个没动**。
`rebuild.py` 全程 5.5 秒，所以「改完就能看见」是分钟以内的事，不是要不要重启服务的事。

口径三条：

- **图是叠加的**：各章的卡进同一张图，按 `doc_id` 分章计数（`73-structure.md` 的「章节」表）；
- **上三层是判断，不是计算**：KU 和关系边能自动增量，簇／主题／维度必须有人写规则，缺了会被点名；
- **不是实时**：落卡后要跑一次 `rebuild.py`。不做文件监听是有意的——半套产物比没有产物更难查，
  重建必须是「要么全成、要么停在某一步并说清停在哪」。

---

## 外发测试：拿 v6 去别的模型跑

契约能不能用，不能只看自己建的样张。`step3/test-kit/` 是外发用的整套东西。

| 文件 | 干什么 |
|---|---|
| `00-操作卡.md` | 三步粘贴顺序、回收命令、换模型的三个坑 |
| `01-样本A` | 盲测：洞穴和岩石绘画，**没有对照答案**，也没有本地图注 |
| `02-样本B` | 对照：最早的工具，包内三张样张就是答案 |
| `03-验收清单.md` | 6 条红旗（一票否决）+ 12 门禁人工版 + 5 分制 |
| `split_cards.py` | 模型吐一大段，按「文件名」行拆成单卡并跑校验 |
| `_selftest.md` | 先验证工具链：3 张、0 错、退出码 0 |

两个样本的设计差别是有意的：A 测迁移（新对象、无图注、末段被切断），B 测一致性（同一段落，可与本包并排比）。
样本由脚本按行号从 `chapter-01.md` 原样切出，`make_test_kit.py --check` 会抓到手改。

「文件名」那一行是必须的：契约把命名交给第 7 节的规则，模型不报文件名，回收时只能兜底成 `card-01`，G11 一报就白跑。

---

## 怎么改

| 想改什么 | 改哪里 | 重跑 |
|---|---|---|
| 增删类型 | `profile/design-history.json` → `type_policy.active` | `adapt.py` + `build_instances.py` |
| 改子类 / 字段 | `catalog/types.json` | 同上 + `step2/section-map.json` |
| 新增类型 | 三处都要改：`types.json`、`section-map.json`、`profile.active`；再在 `discovery.json` 记候选 | `adapt.py` → `build_instances.py` → `boundary.py` |
| 改元数据 | `catalog/metadata.json` → `tiers` | `adapt.py` + `build_instances.py` |
| 改正文节 | `catalog/metadata.json` → `sections` | 同上（`build_instances.py` 的 `BODY` 需同步） |
| 字段落在哪一节 | `step2/section-map.json` | `build_instances.py` |
| 补谓词 | `catalog/predicates-domain.json` | `build_instances.py` |
| 换源材料 | `step2/source-manifest.json` | `extract_sources.py` → `build_instances.py` |
| 换一个域 | 复制 `profile/design-history.json` 改名，改 domain 与类型集 | `adapt.py --profile 新名` |
| 加一条判例 | `step4/inputs/hard-cases.json` | `boundary.py`（缺声明的类型对会被校验器点名） |
| 改类型对裁决 | `step4/inputs/pairs.json` | `boundary.py` |
| 改边界原则 | `profile/design-history.json` → `boundary_policy` | `boundary.py` |
| 改角色定义 | `catalog/roles.json` | `adapt.py` → `build_instances.py` → `admission.py` → `build_portable.py` |
| 改准入规则 | `catalog/admission.json` | 同上（`validate_catalog.py` 的 C12 会先查表序是否与代码一致） |
| 加台账行 | `step5/inputs/ledger.json` | `admission.py` → `validate_catalog.py` |
| 改判据文字 | 该行 `note`；结论会随之变，不必改 verdict | `admission.py` |
| 加证据行 | `step6/inputs/evidence.json`（定位 + 逐字引文） | `evidence.py` → `status.py` |
| 改判读 | `step6/inputs/reviews.json` | 同上 |
| 加组合支持 | `reviews.json` → `bundles` | 同上（E9 查成员是否已确认） |
| 改派生规则 | `step6/derive.py`（纯函数，四处共用） | `evidence.py` → `status.py` → 校验器 |
| 换一章语料 | 替换 `step3/source/chapter-01.md`，改 `chapter-rules.json` | `probe_chapter.py` → `build_annex.py` → `build_portable.py` → `make_test_kit.py` |
| 换测试样本 | 改 `make_test_kit.py` 里 `SLICES` 的行号区间与 `watch` | `make_test_kit.py` |
| 改任何契约 | 见上 | 末尾都补 `portable/build_portable.py` |

`build/`、`step2/build/`、`step3/build/`、`step4/build/`、`step5/build/`、`step6/build/`、`portable/*.md`
下都是生成物，手改会被 `--check` 抓到。**唯一可手改的是 `step6/inputs/` 下的两个 JSON**——
证据与判读是语义工作，必须有人写。

`--fix` 会改 `step3/build/samples/*.md` 的 frontmatter。那是卡片本体，不是生成物，改了要重跑
`make_test_kit.py`（它把样张全文拼进 `_selftest.md`），否则 `--check` 报漂移。

---

## 关键裁决

### 第五步

1. **准入先于类型**。类型表在准入之后用；反过来做，任何对象都能找到「一个还凑合的类型」。
2. **三态不手填**。台账只存四问的答案，结论按 R1–R7 算。手填 verdict 与算出的不符即报错。
3. **`pending` 不是 `admit` 的草稿**。待决不建卡，必须写 `wait_for`；不写就是「先建着以后再说」，而那句话从来不是判据。
4. **mention 表可复活**。reject 不是删除：留名、留理由、留条件，条件一到改判角色重走四问。
5. **补了两个子类**：`person/scholar`（利基、托姆森、威尔逊三个实例）与 `material/stone`（绿岩、玄武岩、火石）。
   前者原先只能落 `other`，后者让石器时代一章的材料无处可归。
6. **修正第四步一处自相矛盾**：`H14` 的判据写「泛称不建卡」，结论却给 `term/social_form_name`。
   现改为「它不是群体而是社会形态名」；泛称不建卡只适用于「人们」「大众」这类无可定义内容的词。

### 第一步

1. **类型数不定死**。15 / 9 / 8 三套类数都不是标准，改成「核心层 + 域层 + 扩展层」，按域裁剪，停用 5 类并给替代建卡路径。
2. **类型专有字段不进 frontmatter**。生卒、材料、尺寸、步骤一律写正文，frontmatter 只放身份、溯源、治理、检索。
3. **建筑归 `work` 的 building 子类**，不单列。建筑要与产品、室内、展览同框比较；所在城市、地段另建 `place`。

### 第二步

4. **正文取两套范式的并集，定 12 节**。PNP 真实卡是 `## 内容` + 自由小节；INFO-KU 新示范是描述/核心内容/外部补足/历史意义/比较与研究问题/层级位置/相关知识元/验证状态/参考文献。合并后都不丢。
5. **内容表统一三列** `字段 | 值 | 证据`。
6. **关系只在关系层**。机器层是关系记录表，卡内 `## 关系` 只作派生展示。
7. **谓词要扩**。真实卡用到 12 个源表未覆盖的谓词，补成 `predicates-domain.json`，每个都有端点限制与禁用条件。

### 第四步

8. **边界审查做成闭包**。语料里并列考虑过的类型对必须都有裁决；新增类型或新语料会立刻暴露缺口。
9. **判据优先于名称，粒度必须写明**。`work` 允许单件与型制两级，`instance_boundary` 写 `scope`；同型制不重复建卡。
10. **类型不足时不硬塞**。落不进任何 `test` 的对象先记候选，过不了 ≥5 实例门槛的，走既有落点或明确不建——「不建卡」也是裁决。
11. **推翻自己的旧决定要有据**。`family` 第一步整类停用，第四步因源卡 2 张实例无落点，改作 `group/family` 子类恢复；理由写进 `profile.decisions`。

### 第六步

12. **审阅与支持分开记**。`reviewed` 说看没看，`support_review` 说结论。合成一个字段就会把「看过」当「成立」。
13. **`partial` 不升级**。判读为 partial 的陈述一律 `unverified`，缺口补上再重判；不因为「大部分对」就放行。
14. **组合不是投票**。成员各自只确认自己的局部，`joint` 单独判；缺一个成员或该成员未确认，组合不生效。
15. **非事实陈述不进最低值**。边界判定、译名说明、书目字段算 `n/a`；算进来会把整卡永远压在 `unverified`。
16. **差异先判后改**。差异是「两个值不一致，必有一边错」，不是「脚本对了」。先看判读、再看证据、最后才改卡片；
    顺序反了会把「漏证据」洗成「状态正确」。
17. **正文不自改**。派生值可回写 frontmatter，正文的摘要句留给人改，报告单列清单。

完整对照见 `build/05-adaptation-report.md`、`step2/build/25-extraction-report.md`、
`step4/build/40-boundary-audit.md` 与 `44-type-map-v2.md`。

---

## 还悬着的事

1. `publication` 的「内容与论证」「接受与研究」两节仍缺真实出版物检验。第 1 章的出版物只有书目信息，两节按实况整节省略，不靠书名推测。
2. ~~`movement` 仍是 hold~~（2026-12-08 已转正）：第18章出现表现主义、立体主义与俄耳甫斯主义、未来主义、俄国未来主义、旋涡主义画派、达达主义 6 个有主张与形式语汇的流派，触发 `discovery.json` 写明的转正条件（任一章 ≥5 个）。裁决 `hold → promote`，`catalog/types.json` 的 layer 升为 `domain`、`profile` 移出 `extensions`，证据补 6 条第18章逐字引文；边界校验与 25 项门禁全过。
3. ~~源材料（`知识元分析.rar`、`copys.rar`）已不在本机~~（2026-12-08 核实：过时信息）。manifest 的 11 项源材料都在本机对应路径，`extract_sources.py` 实测 0 缺失、指纹一致。脚本仍保留"源不在本机时返回 2、不动 sources.json"的换机兜底，但当前不适用。
4. 图1.02 卡停在 `unverified`：`visual_features`、`attribution_status` 两个核心字段未核，`dimensions`、`collection_current` 亦然。图像文件没随来源提供，补图才能动；改判读改不动它。
5. **第 2 章证据层已清零到只剩图版（2026-12-08）**：469 条 core + 27 条 `time_range` + 20 条其他
   conditional + 4 条 `representation` 全部配上逐字引文与判读。补 core 时修了书目节 `paras=0`
   的结构缺口（`step6/span.py` 现在把书目条目收成 `bib` 块）；4 条 `representation` 值跨三段，
   用 3 成员组合支持联合支撑。余下 10 条 `image_assets` 的值是「图像文件缺失」状态，
   原文取不到证，等图到位再补。
6. **关系层已闭环（2026-12-08）**：171 条边逐条有判读台账（`step6/inputs/relation_reviews.json`），
   `validate_relations` 检查覆盖、受控值、跨度回查与 doc_id 一致。补了 31 条反向边，
   `missing`／`no_inverse` 均归零；3 条谓词用错已按原文改正，菲隆《气体力学》作者两说标 `disputed`。
   余 20 条 `target_unbuilt` 全是卡片里明确标「待建」的端点，源内只给地名或工序名，按不硬造内容的原则保留占位。

---

## 下一步

**当前状态：25 项全过、门禁 0 错，core 字段已无欠账。** 1552 张卡（36 章）、6020 条证据行、6101 条陈述、
171 条关系（第 5 章 2026-12-06 补入，49 张卡、94 条证据）、3 组组合支持、34 条硬案例；
`rebuild.py` 十步与门禁全部通过，`check_pipeline.py` 的 10 条提示全是 `[E10] 有值无证据行`，
全部是图版卡的 `image_assets`（图没随来源提供），没有一条卡住 `source_backed`。
关系层：`paired` 125、`paired_synonym` 26、`target_unbuilt` 20（有意占位），`missing`／`no_inverse` 归零。
产物不写生成日期——同一输入必得同一字节，否则 `--check` 每天都会报假漂移。

再往下三件，性质各不相同：

1. **补内容只能换来源**。材料 16/45、技术与工序 20/45、功能与用途 15/45 偏薄，
   六张图版卡停在 `unverified`（图没随来源提供），这些改判读改不动。
2. **20 条待建端点**：全是卡片里标了「待建」的地名与工序名，源内只给名称不给内容，
   按「不硬造内容」保留占位；等第二篇／第二卷或图像资料到位再逐条建。
3. **第二篇／第二卷进来时**，先跑 `python check_pipeline.py` 确认这版是干净的，再动卡片。

`step2/extract_sources.py` 保留换机兜底：源材料不在本机时返回 2 并保留 `sources.json` 原样，其余环节不受影响。当前本机 11 项源材料齐全，实测可直接重抽。2026-12-08 补修该脚本残留的 `date.today()`——`sources.json` 的 `generated` 墙钟字段已删除，抽取结果重新成为输入的函数。
