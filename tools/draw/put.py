"""그린 그림을 홈페이지 파일로 저장한다: python3 put.py 이름...   (이름 없이 실행하면 어느 글의 어느 그림인지 보여 준다)
public/images/에 PC용(<파일>.webp, <파일>-960.webp)과 휴대폰용(<파일>-mobile.webp), 공유용(share-<글>.jpg)을 만든다.
이미 올린 그림을 바꿀 때는 파일 이름을 새로 짓거나 주소 끝의 ?v= 숫자를 올린다. 방문자 화면에 이전 그림이 일주일까지 남기 때문이다."""
import os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "..", "public", "images", "")
# 이름: (글 폴더, 파일 이름, 글의 공유 이미지로도 쓰는가)
NAMES = {
    "forest": ("mapo-line6-forest-walks", "daeheung-line6-forest-map", True),
    "shoulder": ("frozen-shoulder-exercise", "frozen-shoulder-three-stages", True),
    "downhill": ("downhill-hiking-knee", "downhill-hiking-knee-4-weeks", True),
    "barefoot": ("barefoot-walking-start", "barefoot-walking-4-weeks", True),
    "newyear": ("new-year-exercise-habit", "new-year-exercise-4-weeks", True),
    "injury": ("exercise-after-injury-surgery", "after-injury-four-steps", True),
    "stenosis": ("spinal-stenosis-walking", "spinal-stenosis-walk-and-rest", True),
    "sleep": ("sleep-light-rhythm", "sleep-day-light-order", True),
    "ankle": ("ankle-sprain-balance", "ankle-sprain-walking-surfaces", True),
    "disc": ("herniated-disc-exercise", "herniated-disc-symptom-signals", True),
    "winter": ("winter-walking", "winter-walking-daylight", True),
    "steps": ("how-many-steps-a-day", "daily-steps-curve", True),
    "plantar": ("plantar-fasciitis-exercise", "plantar-fasciitis-morning-stretch", True),
    "desk": ("desk-worker-neck-shoulder", "desk-neck-shoulder-exercises", True),
    "tests": ("pain-with-normal-tests", "chronic-pain-four-roots", True),
    "protein": ("protein-real-food", "protein-in-korean-meals", True),
    "pelvic": ("pelvic-tilt-asymmetry", "leg-length-difference-trees", True),
    "bones": ("osteoporosis-exercise", "osteoporosis-tree-in-the-wind", True),
    "knee": ("knee-discomfort-lower-body", "squat-progression-for-knees", True),
    "back": ("back-pain-before-pt", "back-pain-exercise-steps", True),
    "senior": ("strength-training-after-60", "chair-exercises-for-seniors", True),
    "run": ("running-strength-training", "strength-moves-for-runners", True),
    "lift": ("osteoporosis-exercise", "osteoporosis-hip-hinge-lift", False),
    "sarco": ("strength-training-after-60", "sarcopenia-home-check", False),
    "discmoves": ("herniated-disc-exercise", "herniated-disc-relief-positions", False),
    "shouldermoves": ("frozen-shoulder-exercise", "frozen-shoulder-exercises-by-stage", False),
    "stenosismoves": ("spinal-stenosis-walking", "spinal-stenosis-home-exercises", False),
    "pelvicmoves": ("pelvic-tilt-asymmetry", "hip-exercises-for-pelvis", False),
    "anklemoves": ("ankle-sprain-balance", "ankle-balance-8-weeks", False),
    "plantarmoves": ("plantar-fasciitis-exercise", "plantar-fasciitis-stretches", False),
    "neckweek": ("desk-worker-neck-shoulder", "neck-shoulder-weekly-exercises", False),
    "icewalk": ("winter-walking", "how-to-walk-on-ice", False),
    "stepdown": ("downhill-hiking-knee", "step-down-exercise-knee", False),
    "downwalk": ("downhill-hiking-knee", "how-to-walk-downhill", False),
    "armlift": ("rounded-shoulder-upper-back", "rounded-shoulder-arm-raise", True),
    "roundmoves": ("rounded-shoulder-upper-back", "rounded-shoulder-exercises", False),
    "midlife": ("strength-training-40s-50s", "strength-moves-40s-50s", True),
    "neckdisc": ("neck-disc-exercise", "neck-disc-exercises", True),
    "hip": ("hip-pain-exercise", "hip-pain-exercises", True),
    "cuff": ("rotator-cuff-exercise", "rotator-cuff-exercises", True),
    "restday": ("exercise-when-sick-or-tired", "rest-or-move-winter-path", True),
    "runcourse": ("mapo-running-course", "mapo-running-course-map", True),
    "half": ("first-half-marathon-12-weeks", "first-half-marathon-12-weeks", True),
    "somatic": ("somatic-exercise", "somatic-exercise-feel-move-build", True),
    "gyms": ("mapo-public-gyms", "mapo-public-gyms-map", True),
    "sound": ("knee-cracking-sound", "knee-sound-three-places", True),
    "stiff": ("stiff-neck-upper-back", "stiff-neck-first-three-days", True),
    "scale": ("exercise-no-weight-loss", "same-weight-three-signs", True),
    "runpain": ("running-knee-shin-pain", "running-pain-spots", True),
    "dinner": ("walk-after-dinner", "walk-after-dinner-ten-minutes", True),
    "elbow": ("tennis-elbow-exercise", "tennis-elbow-water-jug-exercise", True),
    "sprain": ("back-sprain-first-two-weeks", "back-sprain-first-days-to-two-weeks", True),
    "lifts": ("squat-deadlift-back-pain", "squat-deadlift-back-pain-three-changes", True),
    "sore": ("muscle-soreness-after-workout", "muscle-soreness-what-to-do", True),
    "bp": ("high-blood-pressure-strength-training", "high-blood-pressure-exercise-order", True),
    "sco": ("scoliosis-exercise", "scoliosis-three-exercises", True),
    "cramp": ("calf-cramp-at-night", "calf-cramp-stretch-stand", True),
    "breath": ("running-breathing-side-stitch", "running-breathing-three-steps", True),
    "ham": ("hamstring-strain-recovery", "hamstring-strain-three-steps", True),
    "wrist": ("wrist-pain-desk-phone", "wrist-pain-three-steps", True),
    "sugar": ("diabetes-strength-walking", "diabetes-walk-and-strength", True),
    "bodymap": ("(글 목록)", "find-by-body-part", False),
    "studiomap": ("(오시는 길)", "daeheung-gongdeok-station-to-somaflow-map", False),
}
if __name__ == "__main__":
    if not sys.argv[1:]:
        for k, (a, f, s) in NAMES.items(): print(f"{k:15s} {a:32s} {f}" + ("  + 공유 이미지" if s else ""))
    for k in sys.argv[1:]:
        o = lambda x: Image.open(os.path.join(HERE, "out", f"{k}-{x}.png")).convert("RGB")
        if k.startswith("program-"):   # 프로그램 안내 쪽은 공유 이미지만 (program_share.py)
            o("s").save(D + f"share-{k}.jpg", quality=88, optimize=True, progressive=True); print(k, "→", f"share-{k}.jpg"); continue
        a, f, share = NAMES[k]
        big = o("l"); big.save(D + f + ".webp", quality=86, method=6); big.resize((960, round(960 * big.height / big.width)), Image.LANCZOS).save(D + f + "-960.webp", quality=84, method=6)
        o("p").save(D + f + "-mobile.webp", quality=86, method=6)
        if share: o("s").save(D + f"share-{a}.jpg", quality=88, optimize=True, progressive=True)
        print(k, "→", f, [os.path.getsize(D + f + e) // 1024 for e in (".webp", "-960.webp", "-mobile.webp")], "KB")
