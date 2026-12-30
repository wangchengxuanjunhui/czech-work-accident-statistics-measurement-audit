# 门 A 逐页目检记录（Manuscript_en_v1.2_JOS，R-06，2026-12-31）

> 公开仓库脱敏副本（2026-12-31）：作者姓名、邮箱、ORCID 与仓库所有者串以占位符替换，原始记录保留在作者本机阶段 3 目录，本副本仅供复现核查。

> 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。

## 一、对象与冻结输入

- 稿件：`阶段3-B-捷克工作事故统计测量审计/Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 `7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d`，未改）。v1.1 基线 `Manuscript_en_v1.1_JOS.md`（SHA-256 `1749dcaa…`）与 v1 基线 `Manuscript_en_v1_JOS.md`（`b440a002…`）未改。
- 门 A 校样：`GateA_proof_Manuscript_en_v1.2_JOS.docx`（817,033 字节、SHA-256 `31c0ca3e…`）与 `GateA_proof_Manuscript_en_v1.2_JOS.pdf`（632,644 字节、SHA-256 `4cccec4a…`），31 页。构建脚本 `_src/round027_czech/stage3/retreat_r06/build_gate_a_proof_jos_v1_2.py`，元数据 `gate_a_proof_jos_v1_2_meta.json`。
- 图件：`figures_JOS_v1_bw/` 两幅黑白 600 dpi 图沿用门 A v1 轮产物，哈希与 v1.1 校样元数据一致（Figure 1 445,126 字节、`4d8fa410…`，Figure 2 372,053 字节、`2dd3b294…`）。

## 二、v1.2 版式变化与校样结果

- v1.2 相对 v1.1 的版式与文本变化：Keywords 与六个 Declarations 标签取消加粗并补句点，单一作者声明替代双角色表述，摘要 139 词，Table 1 表注改 rounds from 903.82，Table 3 Panel B 第 7 行 2015 年补 9.81，L131 补 2.91 对 2.65 的 +9.81%，正文与摘要若干处按门 B v1.1 采信 P2 改写。
- 校样 31 页，无空白页与近空白页，每页去空白字符数最小 941（p31 末页文献），行号连续 2 至 680 共 679 个，页脚 Page X of 31 每页恰 1 次。
- 与 v1.1 的 32 页相比减少 1 页，原因是 Declarations 末项 Author contributions 不再独占一页，v1.2 全部六项声明排入 p21 行号 496 至 509，Tables 按设计另起 p22。

## 三、校样版式与独立校验

- 版式：A4，四边 2.54 cm，Times New Roman 12 pt，正文、参考文献与 Note 双倍行距，三线表格单倍行距 8 pt，左缘连续行号，页脚 Page X of Y，图注 9.5 pt，图宽 10.0 cm，每幅图与图注同页。
- 结构：31 页，6 个表对象（Table 1 加 Table 2 的 Panel A 与 B 加 Table 3 的 Panel A 至 C）共 277 个非空单元格，与 Markdown 表格逐格一致。2 幅嵌入图位于 p25 与 p26，与图注同页。摘要、关键词、正文 6 节、Declarations、Tables、Figure legends、Supplementary material、24 条 References 全部在位。
- 双匿名与洁净：作者姓名、邮箱、ORCID、仓库名、单位、城市、旧刊 JPH 与 Title Page 等 11 个身份 token 全文 0 命中，PDF 与 DOCX XML 无中文字符，无残留未清标记，DOCX 核心作者为空、无批注、无修订痕迹。
- 合规复核：v1.2 稿 Author contributions 与 AI use disclosure 已改为单一作者表述（the author is responsible 与 The author designed the audit），匿名稿不写姓名。阶段 6 的 Title Page 与 Cover Letter 仍须按 2026-12-30 用户令（四）由 the sole author 单一作者兼通讯作者统一，此处只做门 A 版式校样，未改稿件。
- 独立核验：`verify_gate_a_proof_jos_v1_2.py` 65 项断言 0 失败 PASS（结果 `verify_gate_a_proof_jos_v1_2_result.json`），覆盖源稿与图件哈希未变、输出字节与哈希、31 页、Word 与 PDF 页数一致、行号连续 2 至 680、页脚每页恰 1 次、6 表逐格一致、277 非空单元格、全部段落可在 PDF 检索、20 个结构锚点、表题 3 个与图题 2 个、双匿名 token 全部 0 命中、DOCX 作者空与无批注无修订、DOCX 含 2 幅嵌入图、页脚含 PAGE 与 NUMPAGES 域、无近空白页、无文本越界。

## 四、逐页目检

- 方式：`render_gate_a_pages_jos_v1_2.py` 以 110 dpi 渲染 p001 至 p031 共 31 张 PNG，并拼为 16 张两页版图 `_src/round027_czech/stage3/retreat_r06/gate_a_pages_jos_v1_2/spreads/spread_*.png`，16 张全部 read_image 逐页看完。
- 正文（p1 至 p21）：p1 题名、摘要、关键词与 1. Introduction 起排正常，行号 2 至 25。p2 至 p21 段落首行缩进一致，节标题与子标题层级清晰，无孤行标题，无段中异常空白，无公式溢出，欧文字符 Č、Š、Ů、ř、ě 显示正常。
- Declarations（p21）：p21 含 Conclusions 末尾与 Declarations 全部六项（Ethics approval、Funding、Competing interests、Data availability、AI use disclosure、Author contributions），标签为普通字体加句点，单一作者表述正确，行号至 509，无跨页孤项。
- 表格（p22 至 p24）：p22 为 Tables 标题、Table 1 九列十一行与表注，表头两行折行居中，三线表上下线与表头线在位，表体与表注同页。p23 为 Table 2 的 Panel A 与 Panel B 及 Note。p24 为 Table 3 三个 Panel 与 Note，Panel A 标题折行到第二行，单独单词 countries 属正常换行，Panel B 第 7 行 2015 年 9.81 在位，长表头与长行名折行未截断。无表格跨页丢列，无单元格文字截断，无列宽错位，表题与表体同页。
- 图页（p25 至 p26）：p25 为 Figure legends 标题、Figure 1 黑白图与完整图注同页，图注 (D) 含 illustrative prorated variant 说明。p26 为 Figure 2 黑白图与完整图注同页，随后 Supplementary material 小节文字完整。图中 Panel 标签、图例、坐标轴与数值标注均可辨，无文字与线条相压，无图幅裁切。
- 文献（p27 至 p31）：References 起于 p27，悬挂缩进统一，欧文变音符与长 URL 折行不越界，24 条文献完整排至 p31 行号 680，文末无残留标记。
- 结论：PASS，31 页全部逐页目检通过，未发现需要改稿的版式问题。

## 五、校验与记录文件

- 图件沿用 v1 轮 `verify_figures_bw_jos_v1_result.json`（154 项 0 失败），门 A 校验结果 `verify_gate_a_proof_jos_v1_2_result.json`（65 项 0 失败），校样元数据 `gate_a_proof_jos_v1_2_meta.json`。
- 本记录 writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate PASS。
- 未改 `Manuscript_en_v1.2_JOS.md`（7665d52d… 未变）、`Manuscript_en_v1.1_JOS.md`（1749dcaa… 未变）、`Manuscript_en_v1_JOS.md`（b440a002… 未变）、`Manuscript_draft_v0.6.md`、原始数据与阶段 2 结果、补充材料、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-06 保持未完成。
- 下一步：门 B v1.2 复核（至少 2 家含至少 1 家 v1 首轮未参与厂商），随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。
