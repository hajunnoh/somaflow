"""그림을 그린다: python3 build.py 이름...   (이름 없이 실행하면 이름 목록을 보여 준다)
out/<이름>-l.png(PC), -p.png(휴대폰), -s.png(공유용, 글 제목이 들어감)"""
import importlib, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "."); os.makedirs("out", exist_ok=True)
import bodymap, studio_map
from art import CFG, frame
MAPS = {"bodymap": bodymap, "studiomap": studio_map}   # 화면 위 글씨나 카드에 맞춰 크기가 따로인 그림
MODS = ["program_share", "jobs20", "jobs19", "jobs18", "jobs17", "run_pain", "run_map", "gym_map", "knee_sound", "jobs15", "jobs16", "jobs14", "jobs13", "jobs12", "jobs11", "jobs10", "jobs9", "jobs8", "jobs7", "jobs6", "jobs5", "jobs4", "jobs3", "jobs2", "jobs1", "forest_map"]   # 같은 이름이 있으면 앞에 있는 것을 쓴다
JOBS = {}
for m in reversed(MODS): JOBS.update(importlib.import_module(m).JOBS)
if __name__ == "__main__":
    names = sys.argv[1:]
    if not names: print(" ".join(list(JOBS) + list(MAPS))); sys.exit()
    tasks = []
    for n in names:
        if n in MAPS:
            for k, P in (("l", False), ("p", True)):
                svg, w, h = MAPS[n].scene(P); open(f"out/{n}-{k}.svg", "w", encoding="utf-8").write(svg); tasks.append(f"{n}-{k}:{w}x{h}")
            continue
        fn, title = JOBS[n]
        for k, P, t, size in (("l", False, None, "1600x900"), ("p", True, None, "1000x1200"), ("s", False, title, "1200x630")):
            CFG["share"] = bool(t); b, kw = fn(P); kw = dict(kw); extra = kw.pop("share", None) or {}
            open(f"out/{n}-{k}.svg", "w", encoding="utf-8").write(frame(P, b, title=t, **kw, **(extra if t else {}))); tasks.append(f"{n}-{k}:{size}")
    sys.exit(subprocess.run(["node", "render.js"] + tasks).returncode)
