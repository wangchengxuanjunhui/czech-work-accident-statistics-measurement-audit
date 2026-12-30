# 门 A 逐页目检记录（Manuscript_en_v1.1_JOS，R-06，2026-12-30）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.1_JOS.md`（330 行、57,837 字节、SHA-256 `1749dcaabd847d8e7b5941779211b79dc54a114a76f6a57a983fafa4962ecc51`，未改）。v1 基线 `Manuscript_en_v1_JOS.md`（SHA-256 `b440a002…`）未改。
- 门 A 校样：`GateA_proof_Manuscript_en_v1.1_JOS.docx`（816,984 字节、SHA-256 `80e29669…`）与 `GateA_proof_Manuscript_en_v1.1_JOS.pdf`（633,335 字节、SHA-256 `3d2b6b57…`）。构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gate_a_proof_jos_v1_1.py`，元数据 `gate_a_proof_jos_v1_1_meta.json`。
- 图件：`figures_JOS_v1_bw/` 两幅黑白 600 dpi 图（沿用门 A v1 轮产物，未改）。

## 二、v1.1 版式变化与校样修正

- v1.1 相对 v1 的版式相关变化：References 移至正文与补充材料之后的 L282 起，图例与 Panel 标签按门 B v1 P2 去掉加粗标记。
- 首版 v1.1 校样 34 页，出现 2 个近空白页（p26 仅行号 547，p28 仅行号 565）。原因是标题与图前使用独立分页段落，当前页排满时分页段落落到新页再触发分页。
- 修正：在 `build_gate_a_proof_jos_v1_1.py` 中改为标题段落与第二幅图段落设置段前分页 `page_break_before`，不再插入独立分页段落。重建后 32 页，无空白页与近空白页，行号连续 2 至 677 共 676 个，页脚 Page X of 32 每页恰 1 次。每页去空白字符数最小 238（p22 为 Author contributions 三行与页脚）。

## 三、校样版式与独立校验

- 版式：A4，四边 2.54 cm，Times New Roman 12 pt，正文、参考文献与 Note 双倍行距，三线表格单倍行距 8 pt，左缘连续行号，页脚 Page X of Y，图注 9.5 pt，图宽 10.0 cm，每幅图与图注同页。
- 结构：32 页，6 个表对象（Table 1 加 Table 2 的 Panel A 与 B 加 Table 3 的 Panel A 至 C）共 277 个非空单元格，与 Markdown 表格逐格一致。2 幅嵌入图位于 p26 与 p27，与图注同页。摘要、关键词、正文 6 节、Declarations、Tables、Figure legends、Supplementary material、24 条 References 全部在位。
- 双匿名与洁净：作者姓名、邮箱、ORCID、仓库名、单位、城市、旧刊 JPH 与 Title Page 等 11 个身份 token 全文 0 命中，PDF 与 DOCX XML 无中文字符，无残留未清标记，DOCX 核心作者为空、无批注、无修订痕迹。
- 合规待办复核：v1.1 稿 `Author contributions` 与 `AI use disclosure` 仍为双人表述（first author 与 corresponding author）。按 2026-12-30 用户令（四），未投出英文 SCI(E) 稿改为 the sole author 单一作者兼通讯作者，不挂共同作者（早期版本，已移除），该表述须在后续版本声明、Title Page、Cover Letter 与阶段 6 申报统一落实，此处只做门 A 版式校样，未改稿件。
- 独立核验：`verify_gate_a_proof_jos_v1_1.py` 65 项断言 0 失败 PASS（结果 `verify_gate_a_proof_jos_v1_1_result.json`），覆盖源稿与图件哈希未变、输出字节与哈希、32 页、Word 与 PDF 页数一致、行号连续 2 至 677、页脚每页恰 1 次、6 表逐格一致、277 非空单元格、全部段落可在 PDF 检索、20 个结构锚点、表题 3 个与图题 2 个、双匿名 token 全部 0 命中、DOCX 作者空与无批注无修订、DOCX 含 2 幅嵌入图、页脚含 PAGE 与 NUMPAGES 域、无近空白页、无文本越界。

## 四、逐页目检

- 方式：`render_gate_a_pages_jos_v1_1.py` 以 110 dpi 渲染 p001 至 p032 共 32 张 PNG，并拼为 16 张两页版图 `_src/round027_czech/stage3/retreat_r06/gate_a_pages_jos_v1_1/spreads/spread_*.png`，16 张全部 read_image 逐页看完。
- 正文与文献（p1 至 p21）：p1 题名、摘要、关键词与 1. Introduction 起排正常，行号 2 至 25。p2 至 p21 段落首行缩进一致，节标题与子标题层级清晰，无孤行标题，无段中异常空白，无公式溢出，欧文字符 Č、Š、Ů、ř、ě 显示正常。
- Declarations（p21 至 p22）：p21 含 Conclusions 末尾与 Declarations 前五项，p22 仅 Author contributions 三行。该页为 Declarations 末项，Tables 另起一页属投稿版式的正常分页，不构成空白页或版式缺陷。
- 表格（p23 至 p25）：p23 Table 1 九列十一行完整落在页宽内，表头两行折行居中，三线表上下线与表头线在位，Note 紧随其后。p24 Table 2 的 Panel A 与 Panel B 及 Note 完整。p25 Table 3 三个 Panel 与 Note 完整，长表头与长行名折行未截断。无表格跨页丢列，无单元格文字截断，无列宽错位，表题与表体同页。
- 图页（p26 至 p27）：p26 为 Figure legends 标题、Figure 1 黑白图与完整图注同页。p27 为 Figure 2 黑白图与完整图注同页，随后 Supplementary material 小节文字完整。图中 Panel A 至 Panel D 标签、图例、坐标轴、数值标注与虚线均可辨，无文字与线条相压，无图幅裁切。图注文本中数值与虚线说明齐全。
- 文献（p28 至 p32）：References 起于 p28，悬挂缩进统一，欧文变音符与长 URL 折行不越界，24 条文献完整排至 p32 行号 677，文末无残留标记。
- 结论：PASS，32 页全部逐页目检通过，未发现需要改稿的版式问题。

## 五、校验与记录文件

- 图件沿用 v1 轮 `verify_figures_bw_jos_v1_result.json`（154 项 0 失败），门 A 校验结果 `verify_gate_a_proof_jos_v1_1_result.json`（65 项 0 失败），校样元数据 `gate_a_proof_jos_v1_1_meta.json`。
- 本记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS（无阻断项，2 条 advisory 为长句）。
- 未改 `Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。
- 下一步：门 B v1.1 复评（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
