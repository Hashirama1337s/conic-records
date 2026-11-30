"""Hero figure for the conic-records repository.

Usage:  python figures/make_figures.py [<repo root>]      (default: the folder above this script)
Writes figures/conic-counts.svg next to this script. Every plotted number is read from a transcript shipped in the
repository; nothing is typed in by hand:
  code/656/lattice.out, code/664/lattice664.out, code/704/lattice704.out, code/736/lattice736.out,
  code/660-640/lattice660.out, code/660-640/lattice640.out
        exact conic count of each surface: the line "N = ..." and the census line "#{v : v^2 = -2, v.h = 2} = ..."
        (the script asserts that the two agree)
  code/656/arbcert.out
        656 surface: "(E) conics: N", "(B) ... (all certified > 0)" (every conic is real) and one "indefinite" verdict
        per conic line (every real conic has real points); the script asserts all three
  code/664/ballreal.out           "with real points K" per real structure (largest kept)
  code/736/realpic736.out, code/660-640/realpic660.out, code/660-640/realpic640.out
                                  "real conics with real points: K of M" per real structure (largest kept)
  scores/score_656count.log       the Mukai quartic's count in the calibration run (block "== P2 Mukai",
                                  "vdim (with multiplicity) = ...") for the 800 line
The 704 surface has no real-form transcript (its real model is untested), so it gets no real bar.
"""
import os
import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

BG, BORDER, GRID, AXC, TXT = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2"
CAT = ["#3987e5", "#d95926", "#199e70", "#c98500", "#d55181", "#0ca30c", "#9085e9", "#e66767"]
MUTED = "#5b636c"


def style():
    plt.rcParams.update({
        "svg.fonttype": "none", "svg.hashsalt": "conic-records-figures",
        "font.family": "sans-serif", "font.sans-serif": ["Segoe UI", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 14, "axes.labelsize": 14, "xtick.labelsize": 12.5, "ytick.labelsize": 13.5,
        "legend.fontsize": 12.5, "figure.facecolor": "none", "axes.facecolor": BG, "axes.edgecolor": AXC,
        "axes.labelcolor": TXT, "xtick.color": AXC, "ytick.color": AXC, "text.color": TXT,
        "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2.0,
    })


def frame(fig):
    w, h = fig.get_size_inches()
    fig.patches.append(FancyBboxPatch((0.03, 0.03), w - 0.06, h - 0.06, boxstyle="round,pad=0,rounding_size=0.18",
                                      transform=fig.dpi_scale_trans, fc=BG, ec=BORDER, lw=1.5, zorder=-100))


def read(root, rel):
    return open(os.path.join(root, rel), encoding="utf-8-sig", errors="replace").read()


def exact_count(root, rel):
    t = read(root, rel)
    n1 = int(re.search(r"^N = (\d+)", t, re.M).group(1))
    n2 = int(re.search(r"#\{v : v\^2 = -2, v\.h = 2\} = (\d+)", t).group(1))
    assert n1 == n2, (rel, n1, n2)
    assert "LATTICE_DONE" in t, rel
    return n1


def real_656(root):
    t = read(root, "code/656/arbcert.out")
    n = int(re.search(r"^\(E\) conics: (\d+)", t, re.M).group(1))
    assert re.search(r"^\(B\) min d_j at real embedding: .*\(all certified > 0\)", t, re.M)
    lines = re.findall(r"^orbit \d+ conic (?:rep|res) .*$", t, re.M)
    assert lines and all(l.rstrip().endswith("indefinite") for l in lines), "a conic without real points"
    return n


def real_max(root, rel, pattern):
    vals = [int(m) for m in re.findall(pattern, read(root, rel))]
    assert vals, rel
    return max(vals)


def mukai(root):
    t = read(root, "scores/score_656count.log")
    block = t.split("== P2 Mukai", 1)[1].split("\n== ", 1)[0]
    return int(re.search(r"vdim \(with multiplicity\) = (\d+)", block).group(1))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(here)
    WITH = r"real conics with real points: (\d+) of \d+"
    rows = [  # (label, exact count, best real count or None)
        ("656 surface", exact_count(root, "code/656/lattice.out"), real_656(root)),
        ("664 surface", exact_count(root, "code/664/lattice664.out"),
         real_max(root, "code/664/ballreal.out", r"with real points (\d+)")),
        ("704 surface", exact_count(root, "code/704/lattice704.out"), None),
        ("736 surface", exact_count(root, "code/736/lattice736.out"), real_max(root, "code/736/realpic736.out", WITH)),
        ("660 surface", exact_count(root, "code/660-640/lattice660.out"),
         real_max(root, "code/660-640/realpic660.out", WITH)),
        ("640 surface", exact_count(root, "code/660-640/lattice640.out"),
         real_max(root, "code/660-640/realpic640.out", WITH)),
    ]
    ceiling = mukai(root)
    for lab, n, r in rows:
        print("%s: %d conics, best real form %s with real points" % (lab, n, "untested" if r is None else r))
    print("Mukai quartic (calibration run):", ceiling)

    style()
    fig = plt.figure(figsize=(12.5, 6.2))
    frame(fig)
    fig.text(0.03, 0.925, "%d conics, and every one of them real" % rows[0][1], fontsize=18, weight="bold")
    fig.text(0.03, 0.865, "Exact conic count of each of the six surfaces, and the most real conics with real points "
             "on any real form we computed", fontsize=12.5, color=AXC)
    fig.legend(handles=[Patch(color=CAT[0], label="all conics (over the complex numbers), exact"),
                        Patch(color=CAT[1], label="real conics with real points, best real form found")],
               loc="upper left", bbox_to_anchor=(0.135, 0.835), ncol=2, frameon=False, labelcolor=TXT,
               handlelength=1.4, columnspacing=2.0)
    ax = fig.add_axes([0.14, 0.14, 0.70, 0.62])
    ys = list(range(len(rows)))[::-1]
    h = 0.36
    for y, (lab, n, r) in zip(ys, rows):
        ax.barh(y + h / 2 + 0.02, n, height=h, color=CAT[0], zorder=3)
        ax.text(n + 8, y + h / 2 + 0.02, "%d" % n, va="center", ha="left", fontsize=12.5, color=TXT)
        if r is None:
            ax.text(8, y - h / 2 - 0.02, "real model untested", va="center", ha="left", fontsize=12, color=AXC,
                    style="italic")
        elif r == n:
            ax.barh(y - h / 2 - 0.02, r, height=h, color=CAT[1], zorder=3)
            ax.text(12, y - h / 2 - 0.02, "all %d real, all with real points" % r, va="center", ha="left",
                    fontsize=12.5, color="#ffffff", weight="bold", zorder=5)
            ax.text(r + 8, y - h / 2 - 0.02, "%d" % r, va="center", ha="left", fontsize=12.5, color=TXT)
        else:
            ax.barh(y - h / 2 - 0.02, r, height=h, color=CAT[1], zorder=3)
            ax.text(r + 8, y - h / 2 - 0.02, "%d" % r, va="center", ha="left", fontsize=12.5, color=TXT)
    ax.axvline(ceiling, color=TXT, lw=1.5, ls=(0, (4, 3)), zorder=4)
    ax.text(ceiling + 12, (ys[0] + ys[-1]) / 2, "%d:\nthe most\nany smooth\nquartic\ncan hold\n(Degtyarev)" % ceiling,
            ha="left", va="center", fontsize=12, color=TXT, linespacing=1.3)
    ax.set_yticks(ys)
    ax.set_yticklabels([r[0] for r in rows])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, ceiling)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.spines["right"].set_visible(False)
    ax.set_xlabel("number of conics on the surface")
    ax.grid(axis="y", visible=False)
    ax.set_clip_on(False)
    out = os.path.join(here, "conic-counts.svg")
    fig.savefig(out, format="svg", dpi=200, metadata={"Date": None, "Creator": None})
    plt.close(fig)
    print("wrote figures/conic-counts.svg")


if __name__ == "__main__":
    main()
