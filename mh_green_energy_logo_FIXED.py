"""
M.H GREEN ENERGY SOLUTION - Professional Logo Generator
Solar Powered EV Charging Station Company

Run:  python mh_green_energy_logo_v2.py
Output: mh_green_energy_logo.png  (saved in the same folder as this script)
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyBboxPatch, Circle
import os

OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "mh_green_energy_logo.png")

BG        = "#0a0f0a"
RING_DARK = "#0d1a0d"
GREEN1    = "#00c853"
GREEN2    = "#1b5e20"
SOLAR_BLU = "#1565c0"
SOLAR_BLU2= "#42a5f5"
GOLD      = "#ffa000"
ORANGE    = "#ff6f00"
WHITE     = "#e8f5e9"
GREY_LT   = "#b0bec5"
TEAL      = "#00897b"
AMBER     = "#ffb300"

fig, ax = plt.subplots(figsize=(10, 10), facecolor=BG)
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor(BG)

def arc_text_top(ax, text, radius, start_angle, end_angle, fontsize=11, color=WHITE, fontweight='bold'):
    n = len(text)
    angles = np.linspace(np.radians(start_angle), np.radians(end_angle), n)
    for ch, ang in zip(text, angles):
        x = radius * np.cos(ang)
        y = radius * np.sin(ang)
        ax.text(x, y, ch, ha='center', va='center', fontsize=fontsize, color=color,
                fontweight=fontweight, rotation=np.degrees(ang)-90,
                fontfamily='DejaVu Sans', transform=ax.transData)

def arc_text_bottom(ax, text, radius, start_angle, end_angle, fontsize=11, color=GREEN1, fontweight='bold'):
    n = len(text)
    angles = np.linspace(np.radians(start_angle), np.radians(end_angle), n)
    for ch, ang in zip(text, angles):
        x = radius * np.cos(ang)
        y = radius * np.sin(ang)
        ax.text(x, y, ch, ha='center', va='center', fontsize=fontsize, color=color,
                fontweight=fontweight, rotation=np.degrees(ang)+90,
                fontfamily='DejaVu Sans', transform=ax.transData)

# RINGS
ax.add_patch(Circle((0,0), 0.98, color=GREEN1, alpha=0.08, zorder=0))
ax.add_patch(Circle((0,0), 0.97, fill=False, edgecolor=GREEN1, linewidth=4, zorder=2))
ax.add_patch(Circle((0,0), 0.90, fill=False, edgecolor=GREEN2, linewidth=1.5, zorder=2))
ax.add_patch(Circle((0,0), 0.895, color=RING_DARK, zorder=1))

for deg in np.arange(0, 360, 6):
    ang = np.radians(deg)
    r0 = 0.905
    r1 = 0.932 if deg % 30 == 0 else 0.918
    lw = 1.6 if deg % 30 == 0 else 0.7
    ax.plot([r0*np.cos(ang), r1*np.cos(ang)], [r0*np.sin(ang), r1*np.sin(ang)],
            color=GREEN1, lw=lw, alpha=0.75, zorder=3)

for ri, ai in zip([0.85, 0.70, 0.55], [0.03, 0.04, 0.05]):
    ax.add_patch(Circle((0, 0.05), ri, color=GREEN1, alpha=ai, zorder=0))

# ARC TEXT
arc_text_top(ax, "M.H GREEN ENERGY SOLUTION", radius=0.835,
             start_angle=175, end_angle=5, fontsize=10.5, color=WHITE)
arc_text_bottom(ax, "SOLAR System  &  EVs Chargers", radius=0.835,
                start_angle=197, end_angle=343, fontsize=12.5, color=GREEN1)

for sx, sy in [(-0.88, -0.27), (0.88, -0.27)]:
    outer_r, inner_r = 0.045, 0.020
    base_a = [np.radians(90+i*72) for i in range(5)]
    pts = []
    for j in range(5):
        pts.append((sx+outer_r*np.cos(base_a[j]), sy+outer_r*np.sin(base_a[j])))
        ia = base_a[j]+np.radians(36)
        pts.append((sx+inner_r*np.cos(ia), sy+inner_r*np.sin(ia)))
    ax.add_patch(plt.Polygon(pts, closed=True, color=GREEN1, zorder=5))

# SUN
sun_cx, sun_cy, sun_r = 0.0, 0.60, 0.115
for deg in np.arange(0, 360, 22.5):
    ra = np.radians(deg)
    r0, r1 = sun_r+0.010, sun_r+0.048
    ax.plot([sun_cx+r0*np.cos(ra), sun_cx+r1*np.cos(ra)],
            [sun_cy+r0*np.sin(ra), sun_cy+r1*np.sin(ra)],
            color=AMBER, lw=3.0, solid_capstyle='round', zorder=6)
ax.add_patch(Circle((sun_cx, sun_cy), sun_r+0.028, color=GOLD, alpha=0.18, zorder=5))
ax.add_patch(Circle((sun_cx, sun_cy), sun_r, color=ORANGE, zorder=6))
ax.add_patch(Circle((sun_cx, sun_cy), sun_r*0.72, color=AMBER, zorder=7))

# HOUSE
house_pts = np.array([[-0.44,-0.26],[0.12,-0.26],[0.12,-0.02],[-0.02,0.20],[-0.44,-0.02]])
ax.add_patch(plt.Polygon(house_pts, closed=True, facecolor="#0d1a0d",
                          edgecolor=SOLAR_BLU2, linewidth=1.4, zorder=8))

def draw_panels(ax, ox, oy, cols, rows, w, h, tilt=0, fc=SOLAR_BLU, ec=SOLAR_BLU2, zorder=9):
    for r in range(rows):
        for c in range(cols):
            x0 = ox+c*w+r*tilt; y0 = oy+r*h
            pts = [[x0,y0],[x0+w,y0],[x0+w+tilt,y0+h],[x0+tilt,y0+h]]
            ax.add_patch(plt.Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=0.6, zorder=zorder))
            for f in [0.33, 0.66]:
                ax.plot([x0+f*w, x0+f*w+tilt],[y0,y0+h], color=ec, lw=0.4, alpha=0.6, zorder=zorder+1)
            ax.plot([x0+tilt/2,x0+w+tilt/2],[y0+h/2,y0+h/2], color=ec, lw=0.4, alpha=0.6, zorder=zorder+1)

draw_panels(ax, ox=-0.41, oy=-0.02, cols=4, rows=3, w=0.112, h=0.065, tilt=-0.025,
            fc=SOLAR_BLU, ec=SOLAR_BLU2, zorder=9)


ax.add_patch(FancyBboxPatch((-0.23,-0.21), 0.10, 0.10, boxstyle="square,pad=0.005",
                              facecolor="#1a2a1a", edgecolor=SOLAR_BLU2, lw=1.0, zorder=10))
ax.plot([-0.18,-0.18],[-0.21,-0.11], color=SOLAR_BLU2, lw=0.8, zorder=11)
ax.plot([-0.23,-0.13],[-0.16,-0.16], color=SOLAR_BLU2, lw=0.8, zorder=11)

# EV CAR
cx, cy = -0.10, 0.25
ax.add_patch(FancyBboxPatch((cx-0.21,cy-0.07), 0.40, 0.105, boxstyle="round,pad=0.016",
                              facecolor="#1b2b1b", edgecolor=GREEN1, linewidth=1.5, zorder=11))
ax.add_patch(FancyBboxPatch((cx-0.12,cy+0.035), 0.24, 0.095, boxstyle="round,pad=0.012",
                              facecolor="#0d1a0d", edgecolor=GREEN1, linewidth=1.2, zorder=11))
for wx0, wx1 in [(cx-0.10, cx-0.015),(cx+0.015, cx+0.10)]:
    ax.fill([wx0,wx1,wx1,wx0],[cy+0.038,cy+0.038,cy+0.122,cy+0.122], color="#0a1a0a", alpha=0.85, zorder=12)
for wx in [cx-0.11, cx+0.11]:
    ax.add_patch(Circle((wx,cy-0.07), 0.046, color="#111", zorder=12))
    ax.add_patch(Circle((wx,cy-0.07), 0.026, color=GREY_LT, zorder=13))
    ax.add_patch(Circle((wx,cy-0.07), 0.010, color="#333", zorder=14))
ax.fill([cx+0.18,cx+0.21,cx+0.21,cx+0.18],[cy+0.00,cy+0.00,cy+0.042,cy+0.030], color=AMBER, zorder=12)
ax.fill([cx-0.21,cx-0.18,cx-0.18,cx-0.21],[cy+0.00,cy+0.00,cy+0.030,cy+0.042], color="#e53935", zorder=12)
ax.text(cx-0.02, cy+0.012, "EVs", ha='center', va='center', fontsize=6.5,
        color=GREEN1, fontweight='bold', fontfamily='DejaVu Sans', zorder=13)

# EVs CHARGER
ch_x, ch_y = 0.28, 0.09
ax.plot([ch_x,ch_x],[ch_y,ch_y+0.30], color=GREEN2, lw=4.5, solid_capstyle='round', zorder=10)
ax.add_patch(FancyBboxPatch((ch_x-0.052,ch_y+0.17), 0.104, 0.115, boxstyle="round,pad=0.008",
                              facecolor=GREEN2, edgecolor=GREEN1, linewidth=1.5, zorder=11))
bolt_pts = np.array([
    [ch_x+0.008,ch_y+0.270],[ch_x-0.016,ch_y+0.232],
    [ch_x+0.006,ch_y+0.232],[ch_x-0.013,ch_y+0.195],
    [ch_x+0.020,ch_y+0.230],[ch_x+0.003,ch_y+0.230],
])
ax.add_patch(plt.Polygon(bolt_pts, closed=True, color=AMBER, zorder=13))
ax.plot([cx+0.21,ch_x-0.052],[cy+0.010,ch_y+0.215],
        color=GREEN1, lw=1.8, ls='--', dash_capstyle='round', alpha=0.85, zorder=10)

# PYLON
px, pb, pt2 = 0.65, -0.28, 0.26
pm = (pb+pt2)/2
for x0,y0,x1,y1 in [(px-0.03,pt2,px+0.03,pt2),(px-0.03,pt2,px,pm),(px+0.03,pt2,px,pm),
                     (px,pm,px,pb),(px,pm,px-0.05,pb),(px,pm,px+0.05,pb)]:
    ax.plot([x0,x1],[y0,y1], color=GREY_LT, lw=2.2, zorder=8)
for arm_y in [pt2, pm]:
    ax.plot([px-0.08,px+0.08],[arm_y,arm_y], color=GREY_LT, lw=1.8, zorder=8)
for anc_x in [px-0.08, px+0.08]:
    dest_x = anc_x+(-0.10 if anc_x < px else 0.10)
    t = np.linspace(0,1,40)
    wx = anc_x+(dest_x-anc_x)*t
    wy = pt2-0.038*np.sin(np.pi*t)
    ax.plot(wx, wy, color=GREY_LT, lw=1.0, alpha=0.7, zorder=8)
for ix in [px-0.08, px+0.08]:
    ax.add_patch(Circle((ix,pt2), 0.009, color="#555", zorder=9))

# LARGE LIGHTNING BOLT
big_bolt = np.array([[-0.37,-0.12],[-0.47,-0.32],[-0.35,-0.32],
                      [-0.44,-0.55],[-0.25,-0.32],[-0.37,-0.32]])
ax.add_patch(plt.Polygon(big_bolt, closed=True, facecolor=ORANGE, edgecolor=AMBER, linewidth=1.2, zorder=12))

# ENERGY ARCS
for r, a in [(0.52,0.20),(0.58,0.12)]:
    ax.add_patch(Arc((0,0.05), 2*r, 2*r, angle=0, theta1=200, theta2=340,
                      color=GREEN1, lw=1.2, alpha=a, zorder=5))

# TAGLINE
ax.text(0, -0.66, "CLEAN ENERGY  \u00b7  SMART FUTURE",
        ha='center', va='center', fontsize=7.2, color=TEAL, fontweight='bold',
        fontfamily='DejaVu Sans', alpha=0.92, zorder=14)

plt.tight_layout(pad=0)
plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches='tight', facecolor=BG, edgecolor='none')
print(f"\n Logo saved to:\n   {OUTPUT_PATH}\n")
plt.show()
