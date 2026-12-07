# 怎么用这套系统

一句话：**改输入 → 跑 `rebuild.py` → 看图**。你不写产物，产物是算出来的。

所有命令都在 `my-agent-kds/` 目录下跑，零依赖，不需要 `pip install`。
下面四种场景覆盖 95% 的日常，按需跳读。

---

## 场景 A：只想查点什么（不改任何东西）

| 想干的事 | 命令 |
|---|---|
| 搜一张卡 | `python index.py -q 三时代` |
| 看两个概念怎么连的 | `python graph.py --path oldowan levallois` |
| 看某个主题归了哪些卡 | `python structure_build.py --topic 岩画` |
| 看图 | 打开 `76-view.html`，右上角按「层级／力导」切换 |

这四条都是只读，随便跑，不会改动任何文件。

---

## 场景 B：加一张卡

四步，缺一不可。

```bash
# 1. 起骨架（自动填好 frontmatter 的必填项，正文留空）
python new_card.py --type term --sub industry_name --slug my-new-term \
    --title "新术语（New Term）" --en "New Term" --doc ch01

# 2. 手工填：step3/build/units/terms/my-new-term.md
#    正文四个必填小节：描述 / 知识主体 / 验证状态 / 变更记录
#    知识主体表里每个值后面要跟证据（S1 §小节 ¶段落）

# 3. 登记进库（把卡写进证据层清单，否则第 6 步归位会漏掉它）
python new_card.py --register my-new-term

# 4. 重建 + 验收
python rebuild.py && python check_pipeline.py
```

第 3 步最容易忘。忘了的后果不是报错，而是**图里少一张卡却全绿**——所以
`validate_registry.py` 有一条 R1 专门抓「卡在磁盘上、不在清单里」。

---

## 场景 C：加一章内容（比如第 3 章）

```bash
# 1. 源文件放进去：step3/source/chapter-03.md

# 2. 量本章形态，生成本章约定
python step3/probe_chapter.py
python step3/build_annex.py

# 3. 拆卡（人工或模型，产物进 step3/build/units/<类型>/）
#    每张卡的 sources.doc_id 写 ch03

# 4. 在 runtime/inputs/structure.json 里给新章补归位规则
#    domain.chapters 加 {"id":"ch03","zh":"第3章 …"}
#    topics 里给本章会出现的子类指定去哪个主题

# 5. 重建
python rebuild.py && python check_pipeline.py
```

**第 4 步是判断题，不是填空题。** 脚本只做机械归位；「哪个簇算一个主题」写在
`structure.json` 里。没写规则的卡不会报错，会进 `unplaced` 池——
重建摘要里的「已归位 127／未挂载 34」就是这个数。

新章若带新子类、新关系谓词，还要回头补 `step4/inputs/pairs.json` 与
`catalog/predicates-domain.json`，否则新边建不出来（表现为「卡在、边不在」）。

### 批量入库第 4–36 章

这批章节用可复现的逐章流水线，不用手工一张张写：

```bash
# 1. 源材料按章号放进 step3/source/chapter-04.md … chapter-36.md
#    （第 5 章 2026-12-06 补入；此前缺该章，章表里只有 35 章）

# 2. 逐章抽取候选、字段、逐字引文与判读快照
python step3/build_chapter_cards.py --all

# 3. 人工校订误抽词与必建对象（可选，改完重跑上一步）
#    step3/chapter-overrides.json 的 skip / rename / force / types
#    types 按卡名直给 type·sub·role：classify() 只看关键词，
#    「大马士革钢」会被判成人物、「婆罗米文」会被判成机构。

# 4. 每章留可审的卡：至少 2 条证据、每章上限 50 张
python step3/curate_chapters.py

# 5. 同名小节给 occurrence 序号，按引文回查重定位证据跨度
python step3/repair_spans.py

# 6. 并入登记表与判读输入，补结构规则，最后重建
python step3/merge_chapter_cards.py
python step3/update_structure.py
python rebuild.py && python check_pipeline.py
```

`step3/build/chapter-cards/chNN.json` 是每章的中间账：候选、字段值、引文、
判读快照都能单章回查。未入选的卡移到 `step3/build/_stale-cards/`，不删除。

几个已踩过的坑，重跑时注意：

- **合并是幂等的**：`merge_chapter_cards.py` 会先删净本轮入选卡的旧证据/判读再写入。
  若曾手动改乱输入，先从干净基线恢复（只留 ch01–ch03）再合并，避免新旧叠加。
- **纯数字名称**：《291》《391》这类期刊名会被 YAML 读成整数，生成器已自动加引号；
  手工建卡时若 `name_en` 是纯数字，也要写成 `name_en: "291"`。
- **span 定位**：同名小节（如多次出现的「·意大利」）必须先跑 `repair_spans.py`，
  它会按逐字引文回查，写成 `§节名#序号 ¶段序`，否则证据层会报「只有 N 段」。
- **参考文献的分区小节**：第 5 章的「参考文献」下按「综合／中国／日本／印度／非洲／拉丁美洲」再分节，
  这些名字不在 `REF_HEADS` 里，会被当正文小节扫描。第 5 章实测没有抽出书目垃圾（书目行没有「中文（English）」括注），
  但换一批书目就可能抽进来；遇到先看 `--list` 的最后几条落在哪一节。

---

## 场景 D：改完判读 / 证据之后

必须先重审再挂接，顺序不能反：

```bash
python step6/evidence.py --emit      # 按卡重新挑候选证据行（可选）
python step6/evidence.py             # 生成证据表 + 判读三件套
python step6/status.py --fix         # 派生状态回写卡片
python step6/status.py               # 只看差异，不写
```

`evidence.py` 会拦「判读值快照对不上」的情况：某条判读当初记下的是
`time_range: 公元前2300年`，现在卡上改成了 `2000`，这条判读立刻失效并被归档到
`_claim_history.jsonl`，同时**非零退出、不出产物**。这不是 bug，是设计——
避免旧结论被挂到新值上。正确做法是重跑判读，不是跳过。

---

## 看图

**平时只看一个文件：`76-view.html`。** 右上角的「层级 / 力导」是同一份数据的两种排法，
一按就换，选中的卡、搜过的词、筛过的类型都跟着走——不是两个页面，是同一页的两种看法。

| 读法 | 位置怎么定 | 什么时候用 |
|---|---|---|
| 层级 | 排版排出来的（`graph_html.py`） | 看归属：卡 → 簇 → 题 → 域，边界清楚 |
| 力导 | 物理算出来的（`graph_force.py`） | 看结构：谁跟谁被硬连在一起，谁孤立 |

`74-graph.html` 与 `75-force.html` 是拆开的单读法版，留着给旧链接用，内容与合并页一致。

点节点右侧出面板：字段值、证据定位、关系边、派生状态。地址栏会带 `#slug`（力导下是
`#force/slug`），可以直接把某张卡的某种读法发给别人。`Esc` 关面板，点空白处复位视图。

卡片名默认不画：161 张卡缩到一屏时字只有 3px，是噪点不是信息。滚轮放大到一定程度
自动出现；也可以勾「卡片标签」强制全开。

**力导图能看出、层级图看不出的东西**：大量卡零关系边。161 张卡里 **115 张
一条对外关系都没有**，全库的 116 条边只连在 46 张卡和 13 个空节点上。层级图
看着归类齐整，力导图会直接告诉你这座库其实是散的。

---

## 发到线上

```bash
python sync.py --once      # 复制两张图到根目录 + commit + push
python sync.py             # 常驻，每 20 秒看一次改动
```

`sync.py` 做两件事：把 `runtime/build/` 的图复制到根目录（GitHub Pages 的首页
`index.html` 就是 `76-view.html`），然后 `git add -A` 提交推送。

⚠️ 仓库目前是 **private**，Pages 不会生效。要对外可见，得在 GitHub 仓库
Settings → General 把可见性改成 Public，再 Settings → Pages 选 `main / root`。

---

## 状态怎么看

```bash
python check_pipeline.py     # 23 项：16 个生成物 + 6 个门禁 + 1 个反测
```

- **失败 = 改了输入没重跑生成器**，按提示跑对应命令即可，不用查代码。
- **门禁错误 = 内容真有问题**（缺证据、状态不符、卡账不一致），要改内容。
- **门禁提示 = 内容欠账**（`[E10]` 有值无证据行之类），不挡重建，但做完才算真的闭合。
- `--check` 就是「产物是否等于输入算出来的样子」，防止手改产物后被当成真的。

当前基线：**23 项全过，门禁错误 0，提示 34**（conditional 30 + optional 4；core 已清零，
conditional 里的 `time_range` 27 条也已补齐，剩下的是 `image_assets`、`name_original`、
`representation`、`etymology`、`volume_issue` 这几类）。
要清这些非核心提示，先跑 `python step6/checks/list_backlog.py`：它按卡聚合 E10，
标出每条待补字段的级别（core 才卡住 `source_backed`）和卡内已记跨度，
输出 `reports/backlog-<日期>.md` 与同名 `.csv`，补完再跑一次就能看到剩余条数。
批量补的时候用 `step6/checks/draft_evidence.py` 生成草稿（自动取逐字整句并分 A/B/C 档），
再用 `apply_drafts.py` 合并；C 档要人工重挑引文，不要盲合。
产物**不写生成日期**：同一份输入今天跑和下周跑必须逐字节相同，否则 `--check`
每天都会判一次假漂移，真漂移就没人看了。要看产物是什么时候生成的，查 git 历史；
要认身份，看抬头里的输入指纹。卡上的 `created` / `updated` 是真实建卡日期，另算。

---

## 三条红线

1. **不手改产物**。`runtime/build/`、`step4/build/`、`step6/build/` 全是生成物，
   手改会被下一次 `--check` 判为漂移，覆盖后你的修改就没了。要改就改输入。
2. **不手填派生字段**。`evidence_status` / `confidence` / `source_count` 是算出来的。
   手填会被 `status.py --fix` 改回去；人工核实过的状态只有写 `manual_verified`
   才不会被降级。
3. **不给判读打补丁**。值改了、判读就得重审。改判读里的 `claim` 去迎合新值，
   等于自己伪造了指纹。

---

## 排错速查

| 报错 | 原因 | 怎么办 |
|---|---|---|
| `--check` 漂移，列出文件 | 输入改了，产物没重算 | 跑它提示的那条命令 |
| `[G3] source_count 与 sources 不一致` | 卡上源数写错，或新卡没进证据层 | 跑 `status.py --fix`；仍错就查 `sources` 条数 |
| `[E10] 有值无证据行` | 知识主体表填了值但没给证据 | 补证据行，或把值改标「未核」 |
| `[E13] 判读快照不符` | 被审的值改过了 | 重跑 `evidence.py`，旧判读已归档 |
| `[R1] 卡未登记` | 新卡没进清单 | `python new_card.py --register <slug>` |
| 重建摘要「未挂载 34」 | 这些卡没有归位规则 | 在 `structure.json` 的 topics 里补规则 |
| 图里缺边 | 新关系谓词没在谓词表里 | 补 `catalog/predicates-domain.json` 后重跑 `graph.py` |
| 页面白屏 | JS 语法错 | `graph_html.py` / `graph_force.py` 自带 `node --check` 门，会拦在前一步 |
| test-kit 报「变 manifest.json」，本地却是绿的 | 换行符不一致：`make_test_kit` 用 `read_bytes` 算 sha256，CRLF 与 LF 哈希不同 | 产物一律写 LF（`write_text(..., newline="\n")`），仓库用 `.gitattributes` 钉 `eol=lf` |
