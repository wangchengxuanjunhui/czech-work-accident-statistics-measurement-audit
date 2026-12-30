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

from pathlib import Path

PROG = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理车道进度.md")
POOL = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md")

body = (
    "完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "第③步 U4 门禁全链第六项 v1.1 数字对账完成：写 阶段3-B-捷克工作事故统计测量审计/数字对账_en_v1.1_JOS_2026-12-30.md（writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS，AI 率 55.6 low，防御性 0，AI 腔 0），"
    "对账脚本 _src/round027_czech/stage3/retreat_r06/check_numbers_en_v1_1_JOS.py 与结果 check_numbers_en_v1_1_JOS_result.json（116 项断言 0 失败 PASS）。"
    "v1.1 稿 57,837 字节、330 行、SHA-256 1749dcaa… 未改，v1 基线 b440a002… 与 v0.6 9fc52290… 未改。"
    "对账覆盖 Table 1 99 格逐格对冻结面板与三个率逐行复算、端点变化与对数分解三项、反事实 917.2 与 930.9、率比 1.0098 与区间 0.9965-1.0232，"
    "DPP 登记 958,918 与上界分母 5,723.7 与率 765.5 与变化 21.30% 与分摊 5,244.3 与 835.5 与 11.14%，"
    "120 格 2 格修订与 2023 年死亡 78 至 77 与男性 74 至 73 与率 1.64 至 1.62 与 Clopper-Pearson 区间 0.20% 至 5.89%，"
    "904 与 903.82 的 0.18 舍入差与短缺勤 710 至 1,059 至 1,163，"
    "2023 与 2024 ESAW 三因子 0.6144 与 0.5856 与 1.3583 与 1.3788 与 0.9096 与 0.9244 与跨源 35,762 对 35,763 与 35,874 与 NACE 未分配 4,048 与 5,128，"
    "Eurostat 7 国 3 年非致死与致死基准与 2015 跨口径 -44.42% 与低估 2.43 个百分点与 EU-27 缺口 54.88% 与 54.25%，"
    "LFS 3,703.8 与 3,751.2 与隐含分母 3,509,387 与 3,455,657 与 LFS 分母因子 1.2870 与 1.2702 与部分积 0.7193 与 0.6876 与残差 1.0554 与 1.0855，"
    "六窗斜率与八组敏感性与 Poisson 区间，"
    "v1.1 小修新增的 13 件源文件计数与对数效应 +1.23% 与 1.22% 同义与 2020 年 719.81 与 Table 2 反事实行名与 Table 3 表注与旧 JPH 和 v1 旧表述清零，"
    "摘要 138 词与正文 5,907 词与 24 条文献含 5 条 JOS 自引与 3 表 2 图全部通过。"
    "按新规同步 论证链自检.md（22,080 字节、SHA-256 b6e26501…）与 AI使用记录.md（10,903 字节、SHA-256 30acf6b7…），"
    "verify_en_v1_1_jos.py 481 项断言 0 失败，两件 writing_check 通过、gate_text FAIL 0 / WARN 0。"
    "按 2026-12-30 用户令（四）记录待办：未投出英文 SCI(E) 稿作者须改为 单一作者（公开仓库脱敏） 单一作者兼通讯作者，不挂共同作者（公开仓库脱敏），"
    "将在 v1.1 声明、Title Page、Cover Letter 与阶段 6 申报统一落实，当前双匿名主稿未含作者名，本轮未改正文。"
    "未改 Manuscript_en_v1.1_JOS.md（1749dcaa… 未变）、Manuscript_en_v1_JOS.md（b440a002… 未变）、v0.6、原始数据与阶段 2 结果、STROBE v1、补充表、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，"
    "未投稿未上锁，R-06 保持未完成。下一步 STROBE v1.1、门 A v1.1 逐页校样与目检、门 B v1.1 复评。"
)

entry = "- 2026-12-30 23:27 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-06 推进：" + body + "\n"
pool_sub = "  - 2026-12-30 23:27 新版手册已读（2026-12-30），已完成" + body + "\n"

pt = PROG.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第六项 v1.1 数字对账完成" in pt:
    print("progress already has v1.1 numbers round")
else:
    if not pt.endswith("\n"):
        pt += "\n"
    PROG.write_text(pt + entry, encoding="utf-8", newline="\n")
    print("progress appended")

t = POOL.read_text(encoding="utf-8")
if "第③步 U4 门禁全链第六项 v1.1 数字对账完成" in t:
    print("pool already has v1.1 numbers round")
else:
    anchor = "  - 2026-12-30 23:24 新版手册已读（2026-12-30），已完成完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。第③步 U4 门禁全链第五项 v1.1 小修完成"
    pos = t.find(anchor)
    assert pos >= 0, "anchor not found"
    end = t.find("\n", pos)
    assert end > 0
    t = t[:end + 1] + pool_sub + t[end + 1:]
    POOL.write_text(t, encoding="utf-8", newline="\n")
    print("pool updated")
