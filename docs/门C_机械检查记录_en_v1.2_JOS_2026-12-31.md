# 门 C 机械检查、writing-gate 与质量门禁记录 · Journal of Official Statistics 改投版 v1.2（2026-12-31）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

- 稿件：`Manuscript_en_v1.2_JOS.md`（330 行，LF 字符 57,962，磁盘字节 58,214，SHA-256 7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d）
- 配套材料：`Title_Page_JOS_v1.md`、`Supplementary_Tables_S1_S7_JOS_v1.md`、`STROBE_checklist_en_v1.2_JOS.md`、`GateA_proof_Manuscript_en_v1.2_JOS.docx` 与 `.pdf`、`数字对账_en_v1.2_JOS_2026-12-30.md`、`门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md`、`对抗自审_en_v1.2_JOS.md`、`创新性评估_JOS_v1_20261230.md`、`目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md`、`退稿处理记录_R-06_20261230.md`、`论证链自检.md` 与 `AI使用记录.md`，共 12 件
- 工具：`gate_text.py`、`writing-gate.py`、`writing_check.py`、`paper_quality_gate.py`
- 运行脚本：`_src/round027_czech/stage3/retreat_r06/run_gateC_v1_2_JOS.py`
- 校验脚本：`_src/round027_czech/stage3/retreat_r06/check_gateC_en_v1_2_JOS.py`
- 校验结果：`_src/round027_czech/stage3/retreat_r06/check_gateC_en_v1_2_JOS_result.json`
- 汇总：`_src/round027_czech/stage3/retreat_r06/gateC_v1_2_JOS_summary.json`

## 一、四项检查结果

| 工具 | 输出 | 结果 |
|---|---|---|
| gate_text（12 件） | `_src/round027_czech/stage3/retreat_r06/logs/gate_text_gateC_v1.2_*.txt` | 12 件均 FAIL 0，其中 11 件 WARN 0，退稿处理记录 WARN 1 为历史记录中引述的 4 处未完成标记字样（T6 规则误报，属内部记录用途，非投稿正文） |
| writing-gate（12 件） | `_src/round027_czech/stage3/retreat_r06/logs/writing_gate_gateC_v1.2_*.txt` | 交付与记录层 8 件 PASS 且无阻断项无警告项，4 件内部工作记录的阻断项全部为 process_residue 过程词，按文件用途豁免 |
| writing_check（11 件 Markdown） | `_src/round027_czech/stage3/retreat_r06/logs/writing_check_gateC_v1.2_*.txt` | 11 件全部通过，破折号 0，分号 0，省略号 0，AI 腔词无 |
| paper_quality_gate | `Quality_gate_report.md` 与 `_src/round027_czech/stage3/retreat_r06/logs/paper_quality_gate_v1.2.txt` | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，2026-12-31 01:14 生成 |

### 1.1 writing-gate 明细

| 文件 | 字数 | AI 率 | 防御性命中 | AI 腔命中 | 判定 |
|---|---:|---:|---:|---:|---|
| `Manuscript_en_v1.2_JOS.md` | 57,962 | 26.8（low） | 1 | 0 | PASS |
| `Supplementary_Tables_S1_S7_JOS_v1.md` | 15,866 | 44.3（low） | 0 | 0 | PASS |
| `STROBE_checklist_en_v1.2_JOS.md` | 13,684 | 54.8（low） | 3 | 0 | PASS |
| `GateA_proof_Manuscript_en_v1.2_JOS.docx` | 57,442 | 20.7（low） | 1 | 0 | PASS |
| `数字对账_en_v1.2_JOS_2026-12-30.md` | 17,211 | 54.5（low） | 0 | 0 | PASS |
| `门A_逐页目检记录_en_v1.2_JOS_2026-12-31.md` | 4,005 | 54.1（low） | 0 | 0 | PASS |
| `对抗自审_en_v1.2_JOS.md` | 8,584 | 53.9（low） | 1 | 0 | PASS |
| `目标刊推荐_改投_JournalOfOfficialStatistics_20261230.md` | 26,727 | 53.7（low） | 0 | 0 | PASS |
| `创新性评估_JOS_v1_20261230.md` | 6,476 | 46.3（low） | 1 | 0 | FAIL（process_residue 1 处） |
| `退稿处理记录_R-06_20261230.md` | 43,011 | 51.8（low） | 8 | 0 | FAIL（process_residue 5 处） |
| `论证链自检.md` | 20,435 | 48.1（low） | 6 | 0 | FAIL（process_residue 3 处） |
| `AI使用记录.md` | 15,748 | 49.6（low） | 16 | 0 | FAIL（process_residue 16 处） |

- 阻断项：4 件内部工作记录（创新性评估、退稿处理记录、论证链自检、AI使用记录）的阻断项全部为 process_residue，命中为阶段过程用语（创新性评估 L5，退稿处理记录 L58、L59、L90、L156，论证链自检 L31、L54、L57，AI使用记录 L11、L14、L21、L22、L26、L31 至 L35、L38 至 L40），合计 25 处。四件属内部工作记录而非投稿正文，按 writing-gate 的文件用途豁免办理，不改字。投稿正文、补充材料、STROBE 清单、门 A 校样与门 A 记录、数字对账、门 B 记录、目标刊推荐共 8 件均无阻断项与警告项。
- gate_text 退稿处理记录 WARN 1：T6 未完成标记命中 4 次，均为历史记录自述句中的字面引述（L121 与 L176 各两次），不是稿件未完成项，属内部记录用途，保留不改。其余 11 件 gate_text 均 FAIL 0 与 WARN 0，结论可交付。

### 1.2 writing_check 与 paper_quality_gate 说明

- writing_check 对 11 件 Markdown 全部通过（破折号 0，分号 0，省略号 0，AI 腔词无）。`GateA_proof_Manuscript_en_v1.2_JOS.docx` 为二进制校样，writing_check 不适用。其文字与主稿 Markdown 一致，已由 `verify_gate_a_proof_jos_v1_2.py` 65 项断言核验。
- `paper_quality_gate.py` 按 basename 读取阶段 1 的 `创新性评估.md`（实质自评 40/40，达到脚本阈值 ≥34）。本次改投 JOS 的 v1 创新性评估单独在 `创新性评估_JOS_v1_20261230.md`（实质自评 37/40，达到 2026-12-28 用户令改投目标 ≥36/40）。两件均已由 check 脚本核验，历史文件 `创新性评估.md` 未改。

## 二、结构与内容核验

- 330 行，LF 字符 57,962，磁盘字节 58,214。SHA-256 与数字对账、STROBE v1.2、门 A v1.2、门 B v1.2 记录一致。
- 单段摘要 139 词，不超过 JOS 的 150 词上限且无引文。关键词 6 个，不超过 6 个上限。
- 正文 5,983 词（Introduction 790、Data and definitions 435、Audit framework and methods 1,165、Results 2,259、Discussion 1,140、Conclusions 194），7 节。
- 24 条 Chicago 作者年份文献全部被引，含 Journal of Official Statistics 本刊自引 5 条（Ballerini 2025、Smith 2024、Balk 2025、Scholtus 2025、Gootzen 2026，达到 ≥3 条要求），无 JPH 自引残留。
- 正文表 3 幅（Table 1 至 Table 3）与图注 2 条（Figure 1 与 Figure 2）。Supplementary Table S1 至 S7 全部被引。
- 声明区齐全，含单一作者 Author contributions 与 AI use disclosure，匿名主稿不写作者姓名，无模板字段与未完成标记，无中文字符，无旧刊名称残留，无 caused by 因果越界表述。
- 行内与分节结构：摘要、关键词、正文 1 至 6 节、Declarations、Tables、Figure legends、Supplementary material、References 顺序正确，References 位于文末 L282。

## 三、口径核对

- gate_text 口径清单的提示项（样本量、分层与配对口径）已在 `数字对账_en_v1.2_JOS_2026-12-30.md` 127 项断言中逐项覆盖：13 件官方冻结文件与 2 套 Eurostat 基准提取，Table 1 99 格逐格对冻结面板与三个率复算，2015 至 2025 端点与对数分解，DPP 上界与分摊，120 格修订与 Clopper-Pearson 区间，ESAW 三因子恒等式，LFS 分母核对，六窗斜率与 Poisson 区间，v1.2 小修 20 行行内变更专项。
- 数字对账 127 项断言 0 失败 PASS（`check_numbers_en_v1_2_JOS_result.json`）。
- STROBE v1.2 清单 34 子项 Reported 33、Partial 0、Pending 0、N/A 1（6b 无匹配设计与无个体参与者），适用子项覆盖率 33/33 = 100.0%，全部子项 33/34 = 97.1%，达到 95% 门槛。
- 门 A v1.2 校样 65 项断言 0 失败 PASS，31 页 110 dpi 逐页目检 PASS。门 B v1.2 复核 5 家不同厂商（DeepSeek、智谱 GLM-5.3、Moonshot Kimi-K2.6、阿里 Qwen3.6、inclusionAI Ling）均 No P0 remains，P0 清零，v1.1 复评 P1-1 与 13 项 P2 修复全部 RESOLVED，无成立必改项。
- 结构核验由 check 脚本逐项断言：摘要 139 词、关键词 6、正文 5,983 词、24 条文献首现 1 至 24、5 条 JOS 自引、3 表 2 图、7 节、S1 至 S7 全被引、身份 token 0 命中。

## 四、版本边界与单据

- 前序版本冻结：Manuscript_en_v1.2_JOS.md（7665d52d…，未改）、Manuscript_en_v1.1_JOS.md（1749dcaa…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md（9fc52290…）、STROBE v1 至 v1.2、数字对账 v1 至 v1.2、门 A v1 至 v1.2 校样与记录、门 B v1 至 v1.2 记录、Supplementary Tables S1 至 S7、创新性评估 JOS v1、目标刊推荐、Title Page v1 的哈希全部未变。
- 本记录未改稿件与任何冻结文件，paper_quality_gate 只更新 `Quality_gate_report.md`。
- 新版手册两项阶段 3 文件在位并已同步门 C 状态：`论证链自检.md` 与 `AI使用记录.md`。
- 未改原始数据与阶段 2 结果、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。

## 五、结论

门 C 机械检查 12 件 FAIL 0，其中 11 件 WARN 0 与 1 件内部记录用途的 WARN 1，writing-gate 交付与记录层 8 件 PASS 且无阻断项，writing_check 11 件通过，paper_quality_gate PASS 100/100。v1.2 稿件无需改动。下一步公开仓库同步 v1.2 材料并做匿名回读一致核验，随后制作阶段 6 投稿材料（Title Page、Cover Letter、投稿包与检查记录，按 2026-12-30 用户令（四）单一作者 the sole author 兼通讯作者）与终检。
