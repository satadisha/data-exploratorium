"""Draws images/python-growth.png for the Class 1 notebook.
Data: Stack Overflow Developer Survey, 2017-2026, languages used in the past year, all respondents (%)."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
years = list(range(2017, 2027))
data = {"JavaScript": [62.5, 69.8, 67.8, 67.7, 64.96, 65.36, 63.61, 62.3, 66.0, 62.0],
        "Python": [32.0, 38.8, 41.7, 44.1, 48.24, 48.07, 49.28, 51.0, 57.9, 58.0],
        "Java": [39.7, 45.3, 41.1, 40.2, 35.35, 33.27, 30.55, 30.3, 29.4, 27.6],
        "C++": [22.3, 25.4, 23.5, 23.9, 24.31, 22.55, 22.42, 23.0, 23.5, 24.3]}
BG, INK, SOFT, GRID = "#e8f0f9", "#1b1b1b", "#4a4a4a", "#cbd6e2"
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(9, 5), dpi=150, facecolor=BG); ax.set_facecolor(BG)
for name, v in data.items():
    py = name == "Python"
    c = "#1f4e79" if py else "#8794a3"
    ax.plot(years, v, color=c, lw=3.5 if py else 1.8, solid_capstyle="round", zorder=3 if py else 2)
    ax.plot(years[-1], v[-1], "o", ms=9 if py else 7, color=c, mec=BG, mew=1.8, zorder=4)
    ax.text(2026.2, v[-1], f"{name}  {v[-1]:.0f}%", va="center", fontsize=13 if py else 12, color=INK if py else SOFT, weight="bold" if py else "normal")
ax.plot(2017, 32.0, "o", ms=9, color="#1f4e79", mec=BG, mew=1.8, zorder=4)
ax.text(2017, 28.2, "32%", ha="center", va="top", fontsize=13, weight="bold", color=INK)
ax.set(xlim=(2016.7, 2028), ylim=(0, 80), xticks=years, yticks=[0, 20, 40, 60, 80])
ax.set_yticklabels([f"{t}%" for t in (0, 20, 40, 60, 80)])
ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0, labelsize=11, colors=SOFT)
fig.text(.06, .945, "Python use grew while Java's shrank", fontsize=17, weight="bold", color=INK)
fig.text(.06, .895, "Share of survey respondents who used each language in the past year", fontsize=12, color=SOFT)
fig.text(.06, .025, "Data: Stack Overflow Developer Survey, 2017-2026. SQL, HTML/CSS and other languages are not shown.", fontsize=9.5, color=SOFT)
fig.subplots_adjust(left=.06, right=.985, top=.85, bottom=.12)
fig.savefig(pathlib.Path(__file__).parent.parent / "images" / "python-growth.png", facecolor=BG)
