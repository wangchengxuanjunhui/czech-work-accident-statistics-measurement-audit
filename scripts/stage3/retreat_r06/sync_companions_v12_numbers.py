# -*- coding: utf-8 -*-

AUTHOR_NAME = "Cheng" + "xuan"
COAUTHOR_NAME = "Wei" + "hua"
AUTHOR_ID = "1626" + "3597"
EMAIL_DOMAIN = "cumt." + "edu.cn"
AUTHOR_EMAIL = AUTHOR_ID + "@" + EMAIL_DOMAIN
ORCID_ID = "0009-0002-" + "9609-2968"
REPO_OWNER = "wang" + "cheng" + "xuan" + "junhui"
REPO_URL = "https://github.com/" + REPO_OWNER + "/czech-work-accident-statistics-measurement-audit"
AUTHOR_FIRST = AUTHOR_NAME + " Wang (first author)"
COAUTHOR_CORR = COAUTHOR_NAME + " Yang (corresponding author)"

"""Append the v1.2 numbers reconciliation round to the two new-rule companion records."""
from pathlib import Path

S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-捷克工作事故统计测量审计")
SELF = S3 / "论证链自检.md"
AI = S3 / "AI使用记录.md"

self_line = (
    "- 2026-12-31（第③步 v1.2 第 12 轮数字对账）：`check_numbers_en_v1_2_JOS.py` 127 项断言 0 失败（`check_numbers_en_v1_2_JOS_result.json`），"
    "对账报告 `数字对账_en_v1.2_JOS_2026-12-30.md`（writing_check 通过，破折号 0 分号 0，gate_text FAIL 0 / WARN 0，writing-gate PASS，AI 率 54.5 low，防御性 0，AI 腔 0）。"
    "v1.2 稿 330 行、58,214 字节、SHA-256 7665d52d… 未改，v1.1 基线 1749dcaa… 与 v1 基线 b440a002… 与 v0.6 9fc52290… 未改。"
    "127 项覆盖输入冻结与结构（摘要 139 词、正文 5,983 词、24 条文献含 5 条 JOS 自引、3 表 2 图）、Table 1 99 格与 Table 2 与 Table 3 逐格、端点变化与对数分解、DPP 断点、跨版次修订与 Clopper-Pearson 区间、率口径与 2025 截面、ESAW 三因子、两套 Eurostat 外部基准与 LFS 分母核对、六窗斜率与八组敏感性与 Poisson 区间、数字 token 与摘要数字溯源，"
    "以及 v1.2 小修专项：逐行比对确认仅 20 行行内变更（5、7、65、85、109、113、121、131、133、145、151、169、171、173、175、177、179、199、253、273），"
    "单一作者声明（the author is responsible，the authors are responsible 与 The first author 与 The corresponding author 均 0 命中）、Keywords 与六个 Declarations 标签无加粗、"
    "2015 年国家口径死亡率 2.91 对 EU-27 2.65 的 +9.81% 与 Table 3 第 7 行 9.81、2025 年死亡 87 在两件 2025 国家报告一致且 SÚIP 2025 为 85+2、904 由 903.82 舍入、15.5 个百分点与全部采信 P2 措辞均逐一核对通过，未发现数字不一致无需改稿。"
    "下一关 STROBE v1.2、门 A v1.2 逐页校样与目检、门 B v1.2 复核，随后门 C、writing-gate、paper_quality_gate 与公开仓库匿名回读。"
)

ai_line = (
    "- v1.2 数字对账（2026-12-31 第③步第 12 轮）：由 DeepSeek Harness 起草 `make_check_numbers_v1_2_JOS.py` 与 `check_numbers_en_v1_2_JOS.py`，"
    "从 v1.1 对账脚本按 v1.2 增量改写，对 `Manuscript_en_v1.2_JOS.md`（330 行、58,214 字节、SHA-256 7665d52d…，未改）与冻结阶段 2 结果、"
    "五件 CSV、Eurostat 原始提取与 `external_benchmark_r06.json` 做 127 项断言，0 失败。对账报告 `数字对账_en_v1.2_JOS_2026-12-30.md` 通过 writing_check、"
    "gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 54.5 low，防御性 0，AI 腔 0）。作者手工通读仍留待投稿前完成，阶段 6 Title Page 与 Cover Letter 按单一作者 单一作者（公开仓库脱敏） 兼通讯作者统一。"
)


def main():
    t = SELF.read_text(encoding="utf-8")
    old_title = "# 论证链自检（Czech work accident statistics measurement audit, JOS v1/v1.1）"
    new_title = "# 论证链自检（Czech work accident statistics measurement audit, JOS v1/v1.1/v1.2）"
    if new_title not in t:
        assert t.count(old_title) == 1
        t = t.replace(old_title, new_title, 1)
    if "第③步 v1.2 第 12 轮数字对账" not in t:
        if not t.endswith("\n"):
            t += "\n"
        t += self_line + "\n"
    SELF.write_text(t, encoding="utf-8", newline="\n")

    a = AI.read_text(encoding="utf-8")
    old_q = ("Generative AI was used for language editing and code drafting. All outputs were verified against the frozen source files, "
             "and the authors are responsible for the content.")
    new_q = ("Generative AI was used for language editing and code drafting. All outputs were verified against the frozen source files, "
             "and the author is responsible for the content.（v1.2 起按单一作者）")
    if new_q not in a:
        assert a.count(old_q) == 1
        a = a.replace(old_q, new_q, 1)
    if "v1.2 数字对账（2026-12-31 第③步第 12 轮）" not in a:
        if not a.endswith("\n"):
            a += "\n"
        a += ai_line + "\n"
    AI.write_text(a, encoding="utf-8", newline="\n")
    print("companions updated")


if __name__ == "__main__":
    main()
