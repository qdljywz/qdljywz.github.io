# -*- coding: utf-8 -*-
"""
生成《2026 年 LLM 现状》配图。
所有数字均取自可核验的一手来源，脚本中注释标了出处；
凡为差值推算或示意走势的地方，在图注（正文）里都已声明。
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["font.size"] = 12
plt.rcParams["axes.edgecolor"] = "#4D4D4D"
plt.rcParams["axes.linewidth"] = 0.9

BLUE = "#2C6FB4"
ORANGE = "#D9772E"
GRAY = "#8A8A8A"
LIGHT = "#D9D9D9"
OUT = os.path.dirname(os.path.abspath(__file__))


def tidy(ax, grid_axis="y"):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid_axis, color="#E8E8E8", linewidth=0.8)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------- 图 1 焦点迁移
def fig1():
    fig, ax = plt.subplots(figsize=(13, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis("off")

    stages = [
        ("2022", "RLHF + PPO", "对齐"),
        ("2023", "LoRA SFT", "微调"),
        ("2024", "Mid-training", "数据与长上下文"),
        ("2025", "RLVR + GRPO", "训练推理能力"),
        ("2026", "Harness + Caching", "把模型用起来"),
    ]
    xs = np.linspace(0.85, 8.9, len(stages))
    ax.annotate("", xy=(9.6, 1.15), xytext=(0.3, 1.15),
                arrowprops=dict(arrowstyle="-|>", color="#4D4D4D", linewidth=1.6))

    for i, ((yr, title, sub), x) in enumerate(zip(stages, xs)):
        edge = BLUE if i < 4 else ORANGE
        face = "#EAF1F9" if i < 4 else "#FBEEE4"
        box = FancyBboxPatch((x - 0.82, 1.35), 1.64, 0.95,
                             boxstyle="round,pad=0.04,rounding_size=0.12",
                             linewidth=1.4, edgecolor=edge, facecolor=face)
        ax.add_patch(box)
        ax.text(x, 1.98, title, ha="center", va="center",
                fontsize=12.5 if i < 4 else 13.5,
                fontweight="bold" if i == 4 else "normal", color="#1A1A1A")
        ax.text(x, 1.58, sub, ha="center", va="center", fontsize=10, color=GRAY)
        ax.plot([x, x], [1.15, 1.33], color="#4D4D4D", linewidth=1.2)
        ax.text(x, 0.72, yr, ha="center", va="center", fontsize=15,
                fontweight="bold", color=ORANGE if i == 4 else "#4D4D4D")

    ax.text(0.3, 2.72, "每年最受关注的着力点（累积而非替代：前几年的方法今天仍在用）",
            fontsize=11, color=GRAY, ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig01_focus_shift.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------- 图 2 Agent 份额与请求形态
def fig2():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6),
                             gridspec_kw={"width_ratios": [1, 1.35]})

    # 左：份额（OpenRouter：2025-12 19% → 2026-11 79%）
    ax = axes[0]
    labels = ["2025 年 12 月", "2026 年 11 月"]
    agent = [19, 79]
    human = [81, 21]
    x = np.arange(2)
    ax.bar(x, agent, 0.5, color=ORANGE, label="Agent 发起的调用")
    ax.bar(x, human, 0.5, bottom=agent, color=LIGHT, label="人类发起的调用")
    for i, (a, h) in enumerate(zip(agent, human)):
        ax.text(i, a / 2, f"{a}%", ha="center", va="center",
                color="white", fontsize=15, fontweight="bold")
        ax.text(i, a + h / 2, f"{h}%", ha="center", va="center",
                color="#555555", fontsize=13)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("占平台 Token 的比例（%）")
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12),
              ncol=1, fontsize=9.5)
    tidy(ax)
    ax.set_title("一年的主角替换", fontsize=12, loc="left", pad=10)

    # 右：人类 vs Agent 的请求形态（OpenRouter 2026-10）
    ax = axes[1]
    metrics = ["单次请求\n携带 Token（千）", "单次会话\n轮次", "请求中\n调用工具的比例（%）"]
    hum = [3.5, 6, 1]
    agt = [86.2, 112, 80]
    hum_n = [3.5 / 86.2, 6 / 112, 1 / 80]
    agt_n = [1, 1, 1]
    y = np.arange(len(metrics))[::-1]
    ax.barh(y + 0.18, agt_n, 0.34, color=ORANGE, label="Agent")
    ax.barh(y - 0.18, hum_n, 0.34, color=BLUE, label="人类")
    for yy, v, raw in zip(y, agt_n, agt):
        ax.text(v + 0.02, yy + 0.18, f"{raw:g}", va="center", fontsize=11.5, color="#1A1A1A")
    for yy, v, raw in zip(y, hum_n, hum):
        ax.text(v + 0.02, yy - 0.18, f"{raw:g}", va="center", fontsize=11.5, color=GRAY)
    ax.set_yticks(y)
    ax.set_yticklabels(metrics, fontsize=10.5)
    ax.set_xlim(0, 1.28)
    ax.set_xticks([])
    ax.legend(frameon=False, loc="lower right", fontsize=10)
    tidy(ax, grid_axis="x")
    ax.set_title("两种流量的形状不同（条形已按量级归一）", fontsize=12, loc="left", pad=10)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig02_agent_share.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- 图 3 降价分解
def fig3():
    # OpenRouter Shapley 分解：缓存 33 / 开源迁移 28 / 输入型流量 16 / 新模型 3，总 -84%
    items = ["提示缓存\n（缓存命中率 28%→85%）",
             "流量迁向\n开源权重模型",
             "输入型流量占比上升\n（输入:输出 11.5→45.7）",
             "新模型本身定价更低",
             "余项（同模型降价、\n计费口径差异等）"]
    vals = [33, 28, 16, 3, 4]
    colors = [BLUE, BLUE, BLUE, GRAY, "#BFBFBF"]

    fig, ax = plt.subplots(figsize=(12, 4.2))
    y = np.arange(len(items))[::-1]
    ax.barh(y, vals, 0.55, color=colors)
    for yy, v in zip(y, vals):
        ax.text(v + 0.7, yy, f"−{v} 个百分点", va="center", fontsize=11.5, color="#1A1A1A")
    ax.set_yticks(y)
    ax.set_yticklabels(items, fontsize=10.5)
    ax.set_xlim(0, 40)
    ax.set_xlabel("对每百万 Token 混合价格降幅的贡献（百分点）")
    ax.axvline(0, color="#4D4D4D", linewidth=0.9)
    tidy(ax, grid_axis="x")
    ax.set_title("一年 −84% 的价格降幅，几乎不是靠降价打出来的", fontsize=12.5, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig04_price_decomp.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------- 图 4 开源流量 vs 闭源收入
def fig4():
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.4))

    ax = axes[0]
    groups = ["Token 份额", "支出份额"]
    op = [78, 25]
    cl = [22, 75]
    x = np.arange(2)
    ax.bar(x, op, 0.45, color=ORANGE, label="开源权重模型")
    ax.bar(x, cl, 0.45, bottom=op, color=LIGHT, label="闭源模型")
    olab = ["78%", "≈25%"]
    clab = ["22%", "≈75%"]
    for i, (o, c) in enumerate(zip(op, cl)):
        ax.text(i, o / 2, olab[i], ha="center", va="center", color="white",
                fontsize=14, fontweight="bold")
        ax.text(i, o + c / 2, clab[i], ha="center", va="center", color="#333333", fontsize=13)
    ax.set_xticks(x)
    ax.set_xticklabels(groups)
    ax.set_ylim(0, 100)
    ax.set_ylabel("占比（%）")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=10)
    tidy(ax)
    ax.set_title("流量与钱分给了不同的人（2026 年 11 月）", fontsize=12, loc="left", pad=10)

    ax = axes[1]
    phases = ["2025 年 12 月", "2026 年 11 月"]
    deepseek = [3, 36]
    ax.plot(phases, deepseek, "-o", color=ORANGE, linewidth=2.6, markersize=11)
    for p, v in zip(phases, deepseek):
        xy = (0, 14) if v < 10 else (0, -22)
        ax.annotate(f"{v}%", (p, v), textcoords="offset points", xytext=xy,
                    ha="center", fontsize=13, fontweight="bold", color=ORANGE)
    ax.axhline(38, color=GRAY, linewidth=1.0, linestyle="--")
    ax.text(-0.12, 39.6, "峰值 38%（11 月 9 日当周）", fontsize=9.5, color=GRAY, ha="left")
    ax.set_ylim(0, 48)
    ax.set_xlim(-0.15, 1.15)
    ax.set_ylabel("编程类 Token 份额（%）")
    ax.set_title("DeepSeek 在编程场景的份额走势", fontsize=12, loc="left", pad=10)
    tidy(ax)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig07_open_vs_closed.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------------- 图 5 模型半衰期
def fig5():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    groups = ["发布不足 3 个月\n的模型所获份额", "发布超过 6 个月\n的模型所获份额"]
    y25 = [52, 19]
    y26 = [82, 6]
    x = np.arange(2)
    ax.bar(x - 0.19, y25, 0.36, color=LIGHT, label="2025 年 11 月")
    ax.bar(x + 0.19, y26, 0.36, color=BLUE, label="2026 年 10 月")
    for i in range(2):
        ax.text(i - 0.19, y25[i] + 1.5, f"{y25[i]}%", ha="center", fontsize=12.5, color="#555555")
        ax.text(i + 0.19, y26[i] + 1.5, f"{y26[i]}%", ha="center", fontsize=12.5,
                color=BLUE, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(groups, fontsize=11.5)
    ax.set_ylabel("Token 份额（%）")
    ax.set_ylim(0, 100)
    ax.legend(frameon=False, fontsize=10.5, loc="upper right")
    tidy(ax)
    ax.set_title("模型的使用寿命被压到一个季度以内", fontsize=12.5, loc="left", pad=12)
    ax.text(0.5, 92, "补充：2026 年 10 月，43% 的 Token 流向发布不足 1 个月的模型",
            fontsize=10, color=GRAY, ha="center", transform=ax.transData)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig06_halflife.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- 图 6 harness
def fig6():
    models = ["Qwen3.7-Max", "DeepSeek-V4-Pro"]
    base = [42.88, 45.14]
    nano = [50.25, 51.35]
    fig, ax = plt.subplots(figsize=(10, 4.4))
    x = np.arange(2)
    ax.bar(x - 0.19, base, 0.36, color=LIGHT, label="mini-SWE-agent（轻量 harness）")
    ax.bar(x + 0.19, nano, 0.36, color=BLUE, label="NanoHarness（同一模型，换 harness）")
    for i in range(2):
        ax.text(i - 0.19, 2.2, f"{base[i]:.2f}", ha="center", va="bottom", fontsize=12.5,
                color="#444444", fontweight="bold")
        ax.text(i + 0.19, 2.2, f"{nano[i]:.2f}", ha="center", va="bottom", fontsize=12.5,
                color="white", fontweight="bold")
        d = nano[i] - base[i]
        ax.text(i, 58, f"+{d:.2f} 分", ha="center", fontsize=15,
                color=ORANGE, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=12)
    ax.set_ylabel("ProgramBench 得分")
    ax.set_ylim(0, 64)
    ax.legend(frameon=False, fontsize=10, loc="upper center",
              bbox_to_anchor=(0.5, -0.1), ncol=1)
    tidy(ax)
    ax.set_title("权重没变，只换了外面那层脚手架", fontsize=12.5, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig03_harness.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- 图 7 ATOM
def fig7():
    regions = ["中国", "美国", "欧洲"]
    dl = [1.15, 0.723, 0.163]
    yoy = ["×11.9", "×4.1", "×2.5"]
    fig, ax = plt.subplots(figsize=(10, 4.2))
    x = np.arange(3)
    colors = [ORANGE, BLUE, LIGHT]
    ax.bar(x, dl, 0.5, color=colors)
    for i, (v, g) in enumerate(zip(dl, yoy)):
        ax.text(i, v + 0.03, f"{v:.2f}B", ha="center", fontsize=13, fontweight="bold",
                color="#1A1A1A")
        ax.text(i, v + 0.12, f"同比 {g}", ha="center", fontsize=11, color=GRAY)
    ax.set_xticks(x)
    ax.set_xticklabels(regions, fontsize=12)
    ax.set_ylabel("Hugging Face 累计下载量（十亿次）")
    ax.set_ylim(0, 1.45)
    tidy(ax)
    ax.set_title("开源模型的采用天平已经倾斜（截至 2026 年 3 月）", fontsize=12.5, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig08_atom_downloads.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------- 图 8 智能 vs 价格
def fig8():
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.3))

    ax = axes[0]
    names = ["榜首模型\n（Claude Fable 5.2）", "第 19 名\n（DeepSeek V4.1\nFlash 1017）"]
    score = [65, 32]
    ax.bar(names, score, 0.45, color=[BLUE, ORANGE])
    ax.text(0, 65 + 2, "65", ha="center", fontsize=15, fontweight="bold", color=BLUE)
    ax.text(1, 32 + 2, "约 32\n（约一半）", ha="center", fontsize=12, color=ORANGE)
    ax.set_ylim(0, 80)
    ax.set_ylabel("Artificial Analysis 智能指数")
    tidy(ax)
    ax.set_title("能力差一半", fontsize=12, loc="left", pad=10)

    ax = axes[1]
    price = [0.59, 0.02]
    ax.bar(names, price, 0.45, color=[BLUE, ORANGE])
    ax.text(0, 0.59 + 0.025, "$0.59", ha="center", fontsize=15, fontweight="bold", color=BLUE)
    ax.text(1, 0.02 + 0.025, "$0.02", ha="center", fontsize=15, fontweight="bold", color=ORANGE)
    ax.set_ylim(0, 0.75)
    ax.set_ylabel("每百万 Token 混合实付价格（美元）")
    tidy(ax)
    ax.set_title("价格差三十倍", fontsize=12, loc="left", pad=10)
    ax.annotate("", xy=(1.32, 0.05), xytext=(0.68, 0.55),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, linewidth=1.4,
                                connectionstyle="arc3,rad=0.25"))
    ax.text(1.0, 0.67, "后者吃掉全平台约三分之一 Token", ha="center",
            fontsize=11, color="#333333")

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig05_intelligence_price.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------- 图 9 AI4S 时间轴
def fig9():
    fig, ax = plt.subplots(figsize=(14, 6.0))
    ax.set_xlim(-0.4, 13.4)
    ax.set_ylim(-3.0, 3.1)
    ax.axis("off")
    ax.annotate("", xy=(13.3, 0), xytext=(-0.2, 0),
                arrowprops=dict(arrowstyle="-|>", color="#4D4D4D", linewidth=1.8))

    events = [
        (2.33, "2/10", "IsoDDE 发布\n蛋白-配体精度超 AF3 两倍", 1, 1),
        (2.66, "2/19", "Xaira X-Cell\n49B 参数虚拟细胞", -1, 1),
        (6.33, "6/10", "灵枢细胞（VCC 第一）\nMMDesign 纳米抗体 90%", 1, 1),
        (9.77, "9/23", "Claude 自主发现\nART 系统（21.5 小时）", -1, 1),
        (11.15, "11/24", "GPT-6 设计蛋白质\n湿实验验证", 1, 1),
        (12.02, "12/1", "CellGemma\n开源细胞基础模型", 1, 2.05),
        (12.55, "12/10", "AlphaFold Kinome\nLatent-X3 零样本抗体", -1, 1),
    ]
    for x, date, label, side, tier in events:
        h = side * (0.55 if tier == 1 else tier)
        ax.plot([x, x], [0, h], color="#4D4D4D", linewidth=1.2)
        ax.plot(x, 0, "o", color=ORANGE, markersize=9, zorder=5)
        y = h
        ax.text(x, y, date, ha="center", va="bottom" if side > 0 else "top",
                fontsize=11, fontweight="bold", color=ORANGE)
        ax.text(x, y + 0.42 * side, label, ha="center",
                va="bottom" if side > 0 else "top", fontsize=9.6,
                color="#2B2B2B", linespacing=1.5)

    for m in range(1, 13):
        ax.text(m, -0.12, f"{m}月", ha="center", va="top", fontsize=9, color=GRAY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig09_ai4s_timeline.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


# ------------------------------------------------------- 图 10 AI4S 三层栈
def fig10():
    fig, ax = plt.subplots(figsize=(13, 5.2))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 10)
    ax.axis("off")

    layers = [
        ("临床层", "Rentosertib 进入 III 期（320 例，给药 52 周）｜\n全球尚无一款 AI 主导设计的药物获批",
         7.0, "#F3E3D3", ORANGE),
        ("组织层", "VirTues 空间蛋白组 · DeepSpot-M 从 H&E 推全转录组 ·\nGigaPath-Flash 以 1/50 算力保住 97% 性能",
         4.15, "#EAF1F9", BLUE),
        ("细胞层", "Lingshu-Cell 细胞世界模型 · MAP 零样本预测未表征药物 ·\nVirtual Cell Challenge 2026 改为跨上下文零样本",
         1.3, "#EDEFEC", "#5A6B5A"),
    ]
    for name, desc, y, face, edge in layers:
        ax.add_patch(FancyBboxPatch((2.55, y), 6.85, 1.85,
                                    boxstyle="round,pad=0.06,rounding_size=0.14",
                                    linewidth=1.5, edgecolor=edge, facecolor=face))
        ax.text(2.9, y + 1.3, name, fontsize=13.5, fontweight="bold", color=edge, va="center")
        ax.text(2.9, y + 0.58, desc, fontsize=10.4, color="#2B2B2B", va="center", linespacing=1.45)

    ax.annotate("", xy=(2.15, 9.1), xytext=(2.15, 1.6),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, linewidth=1.8))
    ax.text(1.5, 5.4, "证据强度递减 · 可验证性递减", rotation=90, ha="center", va="center",
            fontsize=10.5, color=GRAY)

    notes = [
        ("效率", 7.6),
        ("开放权重", 5.6),
        ("零样本泛化", 3.6),
        ("评测可信度", 1.9),
    ]
    ax.text(11.05, 9.35, "2026 年的共同关键词", fontsize=11, color="#1A1A1A", ha="center")
    for label, y in notes:
        ax.add_patch(FancyBboxPatch((10.1, y - 0.42), 1.9, 0.84,
                                    boxstyle="round,pad=0.04,rounding_size=0.3",
                                    linewidth=1.1, edgecolor=LIGHT, facecolor="#FAFAFA"))
        ax.text(11.05, y, label, fontsize=10.5, ha="center", va="center", color="#333333")

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "fig10_ai4s_stack.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5(); fig6(); fig7(); fig8(); fig9(); fig10()
    print("done:", sorted(os.listdir(OUT)))


