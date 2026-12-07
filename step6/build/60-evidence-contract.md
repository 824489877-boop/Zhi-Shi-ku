## 13 证据与判读（第六步，建卡之后、放行之前）

> 本章接第 3 章的卡片形态。卡片里每写一条带证据的字段，就必须有一条证据记录、一条证据判读、
> 一条陈述判读；三者齐了，`evidence_status` 才算得出来。三件套是**生成物**，不手改；
> 要改判读，改输入重跑。本章不给新类型，也不改卡片形态。

### 13.1 什么算一条陈述

| 位置 | 算不算陈述 | 理由 |
|---|---|---|
| `## 知识主体` 三列表的每一行 | **算**，一行一条 | 有字段名、有值、有证据标记，可逐条判读 |
| `## 描述` | 不算 | 是摘要，由陈述合成；它的错误从陈述里查 |
| `## 来源语境` | 不算 | 讲来源怎么说的，属于来源画像 |
| `## 关系` 表 | 不算 | 关系有自己的门禁（第 5 章），不混进陈述层 |
| `## 验证状态` | 不算 | 状态是派生的结果，写在卡片里是为了人读 |

陈述的身份是**内容指纹**，不是行号：

```
claim_id = "claim-" + sha1(ku_id + "|" + 字段 + "|" + 值去空白)[:16]
```

改一个字，`claim_id` 就变，旧判读随即对不上——「判读引用失效陈述」因此能被机械发现，
不靠人记得。这就是指纹的用处，不是装饰。

但指纹只算「值」是不够的：如果判读输入只写「卡 + 字段」，挂接时再按当前值现算指纹，
那指纹永远是拿现值跟现值比，恒真——改了值也照样通过。所以**每条判读都必须带
`claim` 字段，抄下被审那一刻的值原文**：

```json
{"card":"neolithic","field":"time_range","claim":"约公元前 2300 年","outcome":"supported","reason":"…"}
```

挂接时先比快照（去空白后逐字比），再算指纹。快照不符 = 判读已被改动甩开，
该条目作废、进 `_claim_history.jsonl`、`evidence.py` 非零退出。这不是防手滑，
是防「改了卡片还留着旧结论」这种最像合规的作弊。

### 13.2 证据表：每卡一份，9 列

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-oldowan-001 | units/terms/oldowan | term_original | ch01 | §最早的工具 ¶2 | 与“能人”以及亚种东非直立人… | entity_identity_only | book_ch01 | — |
```

四条硬规则：

1. **`original_quote` 逐字**。校验方式是「去空白后是否为来源原文的子串」。OCR 会在汉字间插空格，
   比较时忽略空白，但**不改字**：错字仍算错。写不出逐字引文，就说明手上只有印象，这条证据不成立。
2. **`source_span` 必须能解析回行**。本章无页码，用 `§节名 ¶段序`；图注写 `图1.02 图注`；
   跨段写 `¶4–5`。解析不了就是定位失效。
3. **`source_id` 等于卡片的 `sources[].doc_id`**，`independence_group` 由来源决定（`book_<doc_id>`），
   同一本书的不同章节同组，不因分章而独立。
4. **`claim_scope` 不越级**。单源一律封顶 `source_backed`；`interpretive_claim` 不能当 `basic_fact` 用。

### 13.3 三件套

| 文件 | 粒度 | 键 | 存什么 | 谁能写 |
|---|---|---|---|---|
| `_review.yml` | 证据行级 | `evidence_id` | `claim_ids` / `stance` / `support_review` / `reviewed` / 方法 / 备注 | 生成器（源自判读输入） |
| `_claim_reviews.jsonl` | 陈述句级 | `claim_id` | `outcome` / `source_reviews` / 理由 | 生成器 |
| `_support_bundles.yml` | 组合级 | `claim_id` | 成员证据 + 各自角色 + 联合结论 | 生成器 |
| `_claim_history.jsonl` | 归档 | `claim_id` | 快照与现值不符的失效判读（生成器自动记账） | 生成器 |

`_review.yml` 的一条：

```yaml
evd-oldowan-001:
  ku_id: units/terms/oldowan
  field: term_original
  claim_ids: [claim-0123456789abcdef]
  stance: supports
  support_review: confirmed
  reviewed: true
  review_method: quote_verbatim+semantic_reading
  note: 句子含括注 Oldowan，逐字可回查。
```

`_claim_reviews.jsonl` 的一条：

```json
{"claim_id":"claim-0123456789abcdef","ku_id":"units/terms/oldowan","field":"term_original","claim":"Oldowan","outcome":"supported","source_reviews":[{"source_id":"ch01","verdict":"supported","reason":"§最早的工具 ¶2 括注原文"}],"reason":"单源直接陈述"}
```

**审阅完成 ≠ 支持成立。** `reviewed: true` 只说明有人看过；`support_review` 才说明看完的结论。
一条证据可以 `reviewed: true` 而 `support_review: pending`——那在派生里等同于「没有支持」，不是「差一道手续」。

`outcome` 五个值：`supported` / `partial` / `unsupported` / `unverifiable` / `not_a_factual_claim`。
`partial` 必须写明支持了哪一部分、缺哪一部分；只写 `partial` 不写缺口的，等于没判。

### 13.4 组合支持：一条陈述由多段原文合起来才成立

用 `_support_bundles.yml`。判据是「把成员拆开，任何单独一条都不足以支撑整句」。

| 约束 | 为什么 |
|---|---|
| 成员各自只确认自己的局部（`role` 写清是哪一部分） | 局部支持不冒签整句 |
| `joint` 单独判，不由成员自动合成 | 三段都对，合起来仍可能说过头 |
| 缺一个成员或该成员未确认，组合不生效 | 组合不是投票，是合证 |
| 组合数量不证明来源独立 | 同一本书拆成三段，仍是一个来源 |

### 13.5 状态派生的规则（算法与回写见第 14 章）

| 条件 | 陈述状态 |
|---|---|
| 无证据行（字段标 `未核`／`未载`，或未登记证据） | `unverified` |
| 有证据但支持关系未确认（`pending` / `rejected`） | `unverified` |
| 判读为 `unsupported` / `unverifiable` | `unverified` |
| 判读为 `partial`，缺口未补 | `unverified` |
| 判读为 `supported`，证据已确认，同一独立性分组 | `source_backed` |
| 判读为 `supported`，≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 人工完整核实 | `externally_verified`（**脚本永不赋值，也不自动降级**） |

- **字段状态** = 该字段各陈述取最低；**整卡状态** = 各字段取最低。
- **非事实陈述不参与**：边界判定（`boundary_note`／`instance_boundary`）、译名说明、书目字段，
  判为 `not_a_factual_claim`，不进最低值计算。它们不是关于世界的断言，算进来会把整卡永远压到 `unverified`。
- **`confidence` 走另一条线**：有缺口（空字段、`未核` 值、未决判读）→ `low`；
  全部有支持但仍单源 → `medium`；全部独立印证且无冲突 → `high`。
  状态管「有没有证据」，`confidence` 管「有没有缺口」，两件事不合并。
- 派生结果先报告，`--fix` 才回写。差异不为 0 时不许说「状态已同步」。

### 13.6 机械门禁

| 门 | 查什么 |
|---|---|
| E1 | `evidence_id` 唯一且形如 `evd-<slug>-NNN` |
| E2 | `source_id` 等于卡片 `sources[].doc_id` |
| E3 | `source_span` 能解析到具体行（节名、段序、图号存在） |
| E4 | `original_quote` 是来源原文子串（去空白比较） |
| E5 | `claim_scope` / `independence_group` 属于受控表 |
| E6 | 每条证据都有判读条目；每条判读都指向存在的证据 |
| E7 | 每条事实陈述都有 `outcome`；`outcome` 受控 |
| E8 | `claim_id` 与卡内文本一致（改字即失效） |
| E9 | 组合成员存在、各自 `confirmed`、`joint` 与成员不矛盾 |
| E10 | 标 `未核` 的字段没有证据行；有证据行的字段不写 `未核` |
| E11 | `stance` 与 `support_review` 不自相矛盾（`rejects` 不能 `confirmed`） |
| E12 | `_claim_reviews` 里没有孤儿判读（每条判读都能在卡内找到对应陈述） |
| E13 | 每条判读都带 `claim` 值快照，且快照与卡内现值一致（去空白比较）；不符即判读失效 |

### 13.7 出错时

| 现象 | 原因 | 处理 |
|---|---|---|
| 判读引用失效陈述 | 改了卡片正文或值，`claim_id` 变了 | 重审该陈述，更新判读输入的 `claim` 快照与结论；旧条目进 `_claim_history.jsonl` |
| 判读缺 `claim` 快照 | 按旧格式写的判读输入 | 补快照：`python step6/backfill_claim_snapshot.py --write`，再逐条确认没有借机「洗白」 |
| 判读引用不存在的证据 | `evidence_id` 变了或证据行被删 | 更新判读；先确认是删对了还是删错了 |
| 引文与来源不符 | 引文被改写，或来源快照换过 | 以来源为准重摘；不许「润色」引文 |
| 组合成员未确认 | 成员证据的 `support_review` 还是 `pending` | 先判成员，再判组合；不要直接给 `joint` |
| 状态差异不为 0 | 卡片上的值是手填的，与派生不一致 | 看报告里的理由列，先判是卡片错还是判读错，再 `--fix` |
| `未核` 却有证据行 | 补了证据忘了改值 | 改值，或删掉那条证据 |

### 13.8 交稿前四问

1. 这条陈述的引文，是逐字抄的，还是照着印象写的？
2. 这条证据的 `support_review`，是判出来的 `confirmed`，还是「看过了」就算？
3. 这条组合，拆开任何一个成员还成立吗？成立就说明它不该是组合。
4. 卡片上的 `evidence_status`，是算出来写上去的，还是手填的？

四问有一问答不上，就不要交。

> 本批语料：1552 张卡、6101 条陈述、5992 条证据、
> 1 组组合。逐卡账见 `61-evidence-report.md`；状态怎么算、差异怎么判，见第 14 章。
