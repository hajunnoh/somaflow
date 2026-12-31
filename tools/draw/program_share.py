"""프로그램 안내 쪽(재활, 체형교정, 시니어, 러닝과 등산, 공덕역 직장인)의 공유 이미지. 그림은 움직임 노트의 것을 그대로 쓰고 제목과 작은 줄만 다르다.
이름이 곧 파일 이름이다: public/images/share-<이름>.jpg"""
import jobs1, jobs6, jobs7, jobs11
def titled(fn, way="대흥역 3번 출구 5분"):
    def scene(P):
        b, kw = fn(P); kw = dict(kw); kw["share"] = {**(kw.get("share") or {}), "sub": "소마플로우 PT 스튜디오 · " + way}
        return b, kw
    return scene
JOBS = {
    "program-rehab": (titled(jobs1.JOBS["injury"][0]), ["마포 재활 PT,", "치료가 끝난 다음부터"]),
    "program-posture": (titled(jobs7.JOBS["pelvicmoves"][0]), ["마포 체형교정 PT,", "모양보다 움직임부터"]),
    "program-senior": (titled(jobs6.JOBS["senior"][0]), ["마포 시니어 PT,", "의자에서 일어나기부터"]),
    "program-running-hiking": (titled(jobs6.JOBS["run"][0]), ["마포 러닝 · 등산 PT,", "오래 달리고 오르는 힘"]),
    "program-after-work": (titled(jobs11.afterwork, "공덕역 1번 출구 10분"), ["공덕역 직장인 PT,", "퇴근하고 걸어서 10분"]),
}
