# Merge the look sandboxes back into the main bridge folder, by owned files.
# Backs up main first (backup/bridge_<time>/), copies each sandbox's owned files, reports which owned files are
# missing or unchanged. Usage: python scripts/bridge_merge.py [cam,world,mat,char,post]
# Run from the Remotion project root, or set NIRMOTION_PROJECT to its path.
import filecmp, os, shutil, sys, time

ROOT = os.path.abspath(os.environ.get("NIRMOTION_PROJECT", os.getcwd()))
MAIN = os.path.join(ROOT, "src", "videos", "bridge")
OWN = {  # round 2 ownership (round 1: world also owned paint/build, post owned grade)
    "cam": ["story.ts"],
    "world": ["world.ts", "lights.ts", "shade.ts", "grade.ts"],
    "mat": ["paint.ts", "build.ts"],
    "char": ["toon.ts", "cast.ts", "cardshade.ts"],
    "post": ["ink.ts", "Bridge.tsx", "lensblur.ts"],
}

if not os.path.isdir(MAIN):
    sys.exit(f"bridge_merge: main folder not found: {MAIN}\nRun from the Remotion project root, or set NIRMOTION_PROJECT.")

which = sys.argv[1].split(",") if len(sys.argv) > 1 else list(OWN)
unknown = [b for b in which if b not in OWN]
if unknown:
    sys.exit(f"bridge_merge: unknown sandbox(es) {unknown}; choose from {list(OWN)}")

bak = os.path.join(ROOT, "backup", time.strftime("bridge_%Y%m%d_%H%M%S"))
shutil.copytree(MAIN, bak)
print("backup ->", bak)
for box in which:
    src = os.path.join(ROOT, "src", "videos", f"bridge_{box}")
    for f in OWN[box]:
        a, b = os.path.join(src, f), os.path.join(MAIN, f)
        if not os.path.exists(a):
            print(f"  {box}: {f} not in sandbox (skipped)")
            continue
        if os.path.exists(b) and filecmp.cmp(a, b, shallow=False):
            print(f"  {box}: {f} unchanged")
            continue
        shutil.copy2(a, b)
        print(f"  {box}: {f} -> main")
