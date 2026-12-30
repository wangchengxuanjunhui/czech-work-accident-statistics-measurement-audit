# -*- coding: utf-8 -*-
"""Record the R-06 step 3 U4 round: Gate C mechanical check, writing-gate and paper_quality_gate (v1.2)."""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = ROOT / "阶段3-B-捷克工作事故统计测量审计"
R06 = ROOT / "_src" / "round027_czech" / "stage3" / "retreat_r06"
LOGS = R06 / "logs"
REC = S3 / "退稿处理记录_R-06_20261230.md"
POOL = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"
GATEC_REC = S3 / "门C_机械检查记录_en_v1.2_JOS_2026-12-31.md"
MS = S3 / "Manuscript_en_v1.2_JOS.md"
STROBE = S3 / "STROBE_checklist_en_v1.2_JOS.md"
PY = sys.executable
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"


def h(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr


assert h(MS) == "7665d52d069b5856d73e9a20b6633d79aed3a26ab5ae7a028adf658d1f78e97d"
assert h(STROBE) == "05659fc77f05d6e68d1b6e41f7c4ca974a3d5d7dbda154e9c5049057c273e3e3"
assert GATEC_REC.exists()

stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

# ---- 1) gate the Gate C record itself ----
rc_wc, out_wc, err_wc = run([PY, "-X", "utf8", WRITING_CHECK, str(GATEC_REC)])
(LOGS / "writing_check_gateC_record_v1.2_JOS.txt").write_text(
    out_wc + ("\n[stderr]\n" + err_wc if err_wc.strip() else ""), encoding="utf-8")
rc_gt, out_gt, err_gt = run([PY, "-X", "utf8", GATE_TEXT, str(GATEC_REC)])
(LOGS / "gate_text_gateC_record_v1.2_JOS.txt").write_text(
    out_gt + ("\n[stderr]\n" + err_gt if err_gt.strip() else ""), encoding="utf-8")
rc_wg, out_wg, err_wg = run([PY, "-X", "utf8", WRITING_GATE, str(GATEC_REC)])
(LOGS / "writing_gate_gateC_record_v1.2_JOS.txt").write_text(
    out_wg + ("\n[stderr]\n" + err_wg if err_wg.strip() else ""), encoding="utf-8")
assert rc_wc == 0 and "结论: 通过" in out_wc, out_wc
assert rc_gt == 0 and "FAIL 0 / WARN 0" in out_gt, out_gt
assert "判定: **PASS**" in out_wg or "判定: **PASS_WITH_WARN**" in out_wg, out_wg[:500]
assert "存在" not in [l for l in out_wg.splitlines() if "判定:" in l][0], [l for l in out_wg.splitlines() if "判定:" in l]
ai_rec = [l for l in out_wg.splitlines() if "AI 率:" in l][0]
wc_chars = [l for l in out_wc.splitlines() if l.startswith("字数")][0]
print("gateC record self-gate:", wc_chars, ai_rec, [l for l in out_wg.splitlines() if "判定:" in l][0])

GC_BYTES = GATEC_REC.stat().st_size
GC_SHA = h(GATEC_REC)
SELF_BYTES = SELF.stat().st_size
SELF_SHA = h(SELF)
AI_BYTES = AI.stat().st_size
AI_SHA = h(AI)

# ---- 2) append section to retreat record ----
rec = REC.read_text(encoding="utf-8")
if "## 二十、第③步 U4 门禁全链第十五项 门 C 机械检查、writing-gate 与 paper_quality_gate 复核（2026-12-31 01:18）" not in rec:
    section = f"""

## 二十、第③步 U4 门禁全链第十五项 门 C 机械检查、writing-gate 与 paper_quality_gate 复核（{stamp}）

- 新版手册已读（2026-12-30）：完整重读 `论文流水线/00_运行手册.md` 第十节与第十二节及 `论文流水线/论文逻辑与AI使用自检_20261230.md`。
- 记录与脚本：写 `阶段3-B-捷克工作事故统计测量审计/门C_机械检查记录_en_v1.2_JOS_2026-12-31.md`（{GC_BYTES:,} 字节，SHA-256 `{GC_SHA[:8]}`…），运行脚本 `_src/round027_czech/stage3/retreat_r06/run_gateC_v1_2_JOS.py`，校验脚本 `check_gateC_en_v1_2_JOS.py`，汇总 `gateC_v1_2_JOS_summary.json`，日志在 `_src/round027_czech/stage3/retreat_r06/logs/`。
- 四项检查：gate_text 对 12 件（v1.2 稿、Supplementary Tables S1 至 S7、STROBE v1.2、Gate A v1.2 校样 DOCX、数字对账 v1.2、门 A 记录 v1.2、门 B 记录 v1.2、创新性评估 JOS v1、目标刊推荐 JOS、退稿处理记录 R-06、论证链自检、AI使用记录）均 FAIL 0，其中 11 件 WARN 0，退稿处理记录 WARN 1 为内部历史记录引述的 4 处未完成标记字样。writing-gate 交付与记录层 8 件 PASS 且无阻断项（v1.2 稿 AI 率 26.8 low、补充表 44.3、STROBE 54.8、门 A 校样 20.7、数字对账 54.5、门 A 记录 54.1、门 B 记录 53.9、目标刊推荐 53.7），4 件内部工作记录（创新性评估 1 处、退稿处理记录 5 处、论证链自检 3 处、AI使用记录 16 处，合计 25 处）阻断项全部为 process_residue，按文件用途豁免。writing_check 11 件 Markdown 全部通过（破折号 0 分号 0 省略号 0 AI 腔词无）。paper_quality_gate PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30，2026-12-31 01:14 生成，Quality_gate_report.md 已更新）。
- 结构核验：v1.2 稿 330 行、LF 字符 57,962、磁盘字节 58,214、SHA-256 7665d52d… 未改，单段摘要 139 词，关键词 6，正文 5,983 词（Introduction 790、Data and definitions 435、Audit framework and methods 1,165、Results 2,259、Discussion 1,140、Conclusions 194），7 节，24 条 Chicago 作者年份文献按首现 1 至 24 全被引且含 5 条 JOS 本刊自引（Ballerini 2025、Smith 2024、Balk 2025、Scholtus 2025、Gootzen 2026），3 表 2 图，S1 至 S7 全被引，声明区为单一作者表述且匿名主稿身份 token 0 命中，无中文字符与旧刊残留。
- 关联核验：数字对账 v1.2 127 项断言 0 失败，STROBE v1.2 106 项断言 0 失败（Reported 33、N/A 1、适用覆盖率 33/33 = 100.0%、全部 33/34 = 97.1%），门 A v1.2 校样 65 项断言 0 失败（31 页逐页目检 PASS），门 B v1.2 复核 5 家不同厂商均 No P0 remains 且无成立必改项，verify_en_v1_2_jos.py 522 项断言 0 失败，check_gateC_en_v1_2_JOS.py 全项 PASS。
- 新规两项文件同步：论证链自检.md（{SELF_BYTES:,} 字节，SHA-256 `{SELF_SHA[:8]}`…）与 AI使用记录.md（{AI_BYTES:,} 字节，SHA-256 `{AI_SHA[:8]}`…）均已写入门 C 已过状态，两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。
- 版本边界：未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）、Manuscript_en_v1.1_JOS.md（1749dcaa…）、Manuscript_en_v1_JOS.md（b440a002…）、Manuscript_draft_v0.6.md（9fc52290…）、STROBE v1 至 v1.2、数字对账 v1 至 v1.2、门 A v1 至 v1.2 校样、门 B v1 至 v1.2 记录、Supplementary Tables S1 至 S7、创新性评估 JOS v1、目标刊推荐、Title Page v1、原始数据与阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。下一步公开仓库同步 v1.2 材料并做匿名回读一致核验，随后阶段 6 投稿材料与终检。
"""
    REC.write_text(rec.rstrip() + section, encoding="utf-8")
    print("record updated")
else:
    print("record already updated")

# ---- 3) task pool ----
pool = POOL.read_text(encoding="utf-8")
marker = "- [ ] R-07"
idx = pool.index(marker)
bullet = (
    f"- {stamp[:10]} {stamp[11:]} 新版手册已读（2026-12-30），已完成完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第十五项 门 C 机械检查、writing-gate 与 paper_quality_gate 复核完成（Journal of Official Statistics 标准）："
    f"写 门C_机械检查记录_en_v1.2_JOS_2026-12-31.md（{GC_BYTES:,} 字节，SHA-256 {GC_SHA[:8]}…），运行与校验脚本 run_gateC_v1_2_JOS.py 与 check_gateC_en_v1_2_JOS.py。"
    "gate_text 12 件均 FAIL 0（11 件 WARN 0，退稿处理记录 WARN 1 为内部记录历史引述）。writing-gate 交付与记录层 8 件 PASS 且无阻断项，"
    "4 件内部工作记录（创新性评估、退稿处理记录、论证链自检、AI使用记录）阻断项全部为 process_residue 合计 25 处，按文件用途豁免。"
    "writing_check 11 件 Markdown 全部通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（2026-12-31 01:14）。"
    "结构复核 v1.2 稿 330 行、LF 字符 57,962、磁盘字节 58,214、SHA-256 7665d52d… 未变，摘要 139 词，关键词 6，正文 5,983 词（790/435/1,165/2,259/1,140/194），"
    "24 条文献按首现 1 至 24 全被引含 5 条 JOS 本刊自引，3 表 2 图，S1 至 S7 全被引，单一作者声明在位，匿名稿身份 token 0 命中。"
    "verify_en_v1_2_jos.py 522 项 0 失败，数字对账 v1.2 127 项 0 失败，STROBE v1.2 33/34 = 97.1%，门 A v1.2 65 项 0 失败，门 B v1.2 5 家 P0 清零。"
    f"同步更新 论证链自检.md（{SELF_BYTES:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI_BYTES:,} 字节、SHA-256 {AI_SHA[:8]}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
    "未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）与 v1.1 与 v1 基线、v0.6、原始数据与阶段 2 结果、STROBE、门 A 校样、门 B 记录、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。"
    "下一步公开仓库同步 v1.2 材料并匿名回读一致核验，随后阶段 6 投稿材料与终检。\n\n"
)
if "第③步 U4 门禁全链第十五项 门 C 机械检查" not in pool:
    pool = pool[:idx] + bullet + pool[idx:]
    POOL.write_text(pool, encoding="utf-8")
    print("pool updated")
else:
    print("pool already updated")

# ---- 4) progress ----
prog = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第十五项 门 C 机械检查" not in prog:
    line = (
        f"- {stamp} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
        "第③步 U4 门禁全链第十五项 门 C 机械检查、writing-gate 与 paper_quality_gate 复核完成（Journal of Official Statistics 标准）："
        f"写 门C_机械检查记录_en_v1.2_JOS_2026-12-31.md（{GC_BYTES:,} 字节，SHA-256 {GC_SHA[:8]}…），运行与校验脚本 run_gateC_v1_2_JOS.py 与 check_gateC_en_v1_2_JOS.py，日志在 _src/round027_czech/stage3/retreat_r06/logs/。"
        "四项检查：gate_text 对 12 件均 FAIL 0，其中 11 件 WARN 0，退稿处理记录 WARN 1 为内部历史记录引述的 4 处未完成标记字样。"
        "writing-gate 交付与记录层 8 件 PASS 且无阻断项（v1.2 稿 AI 率 26.8 low、补充表 44.3、STROBE 54.8、门 A 校样 20.7、数字对账 54.5、门 A 记录 54.1、门 B 记录 53.9、目标刊推荐 53.7），"
        "4 件内部工作记录阻断项均为 process_residue（创新性评估 1、退稿处理记录 5、论证链自检 3、AI使用记录 16，合计 25 处），按用途豁免。"
        "writing_check 11 件 Markdown 通过（破折号 0 分号 0 省略号 0），paper_quality_gate PASS 100/100（创新性 40 与学术性 30 与论文质量 30，2026-12-31 01:14 生成）。"
        "结构核验 v1.2 稿 330 行、LF 字符 57,962、磁盘字节 58,214、SHA-256 7665d52d… 未改，摘要 139 词，关键词 6，正文 5,983 词（790/435/1,165/2,259/1,140/194），7 节，"
        "24 条文献按首现 1 至 24 全被引含 5 条 JOS 本刊自引，3 表 2 图，S1 至 S7 全被引，单一作者声明在位，匿名稿身份 token 0 命中。"
        "关联核验 verify_en_v1_2_jos.py 522 项 0 失败，数字对账 v1.2 127 项 0 失败，STROBE v1.2 106 项 0 失败且 33/34 = 97.1%，门 A v1.2 65 项 0 失败，门 B v1.2 5 家 P0 清零。"
        f"按新规同步 论证链自检.md（{SELF_BYTES:,} 字节、SHA-256 {SELF_SHA[:8]}…）与 AI使用记录.md（{AI_BYTES:,} 字节、SHA-256 {AI_SHA[:8]}…），两件 writing_check 通过、gate_text FAIL 0 与 WARN 0。"
        "未改 Manuscript_en_v1.2_JOS.md（7665d52d… 未变）、Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）、Manuscript_en_v1_JOS.md（b440a002… 未变）、v0.6、原始数据与阶段 2 结果、STROBE、门 A 校样、门 B 记录、补充材料、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-06 保持未完成。"
        "下一步公开仓库同步 v1.2 材料并匿名回读一致核验，随后阶段 6 投稿材料与终检。\n"
    )
    PROG.write_text(prog.rstrip() + "\n\n" + line, encoding="utf-8")
    print("progress updated")
else:
    print("progress already updated")

print(json.dumps({"gateC_record": {"bytes": GC_BYTES, "sha256": GC_SHA},
                  "self_check": {"bytes": SELF_BYTES, "sha256": SELF_SHA},
                  "ai_record": {"bytes": AI_BYTES, "sha256": AI_SHA}}, ensure_ascii=False))
