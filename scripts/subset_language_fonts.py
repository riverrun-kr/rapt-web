#!/usr/bin/env python3
"""중국어(간체 · 번체)와 스페인어 페이지의 명조 서브셋을 만든다(2026-12-30, 앱 1.4).

나눔명조에는 중국 한자도, 악센트가 붙은 로마자(á ñ ü)도 없다. 일본어 페이지는 기기의 명조(히라기노)로 말하지만, iPhone의
Safari에는 웹이 부를 수 있는 중국어 명조가 없어 고딕으로 떨어진다. 그래서 앱에 든 것과 같은 본명조에서 그 페이지들이 쓰는
글자만 남겨 직접 서빙한다. 그 말의 페이지를 열 때만 받는다.

    python3 scripts/subset_language_fonts.py && python3 scripts/stamp_assets.py && python3 scripts/build.py

원본(SIL OFL 1.1, assets/fonts/OFL-NotoSerifCJK.txt): https://github.com/notofonts/noto-cjk (Serif/SubsetOTF)
내려받은 원본은 .cache-NotoSerif*.otf로 두고 저장소에는 넣지 않는다.
"""
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mode import LABELS as MODE_LABELS  # noqa: E402
from subset_body_font import ALWAYS, ROOT  # noqa: E402

BASE = "https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/SubsetOTF"
FONTS = ROOT / "assets" / "fonts"
# 폴더 → (원본의 나라 글자, 본문 굵기, 라벨 굵기)
LANGUAGES = {"zh-hans": "SC", "zh-hant": "TC", "es": "KR"}
WEIGHTS = {"Regular": "site", "SemiBold": "labels"}
PUNCTUATION = set("，。、；：？！“”‘’「」『』《》（）…—·–•›→ ¿¡áéíóúüñÁÉÍÓÚÜÑ")
SWITCH_NAMES = "简体中文繁體Español"   # 언어 전환의 이름 — 다른 말의 페이지에서도 자기 글자로 서게 따로 작은 파일로 둔다


def chars(folder: str, labels_only: bool) -> set:
    """원고의 글자에 build.py가 넣는 문구(푸터의 문서 이름, 사업자 정보)를 더한다. 빌드된 페이지를 읽지 않는 것은 build.py가 이
    글꼴 파일을 먼저 찾기 때문이다."""
    out = set(PUNCTUATION) | ALWAYS
    for md in sorted((ROOT / "content" / folder).glob("*.md")):
        for line in md.read_text(encoding="utf-8").splitlines():
            if not labels_only or line.startswith(("#", "TITLE:", "HEAD:")):   # 라벨 파일이 큰 제목도 맡는다
                out |= set(line)
    if not labels_only:
        builder = (ROOT / "scripts" / "build.py").read_text(encoding="utf-8")
        for line in builder.splitlines():
            if f"{folder}/" in line and not line.lstrip().startswith("#"):
                out |= set(line)
        out |= set("".join(next(v for k, v in MODE_LABELS.items() if k.lower() == folder)))   # 화면 모드의 이름
        if folder == "es":   # 중국어 페이지의 한글(상호 · 이름)도 이 파일이 그린다
            korean = re.search(r"BUSINESS = \((.*?)\)\n\n", builder, re.S)[1]
            korean += "".join(md.read_text(encoding="utf-8") for md in ROOT.glob("content/zh-*/*.md"))
            out |= {c for c in korean if "\uac00" <= c <= "\ud7a3"}
    return {c for c in out if c in (" ", "\u00a0") or (c.strip() and ord(c) >= 0x20)}


def source(region: str, weight: str) -> Path:
    cache = ROOT / f".cache-NotoSerif{region}-{weight}.otf"
    if not cache.exists():
        print(f"원본 내려받는 중… NotoSerif{region}-{weight}")
        urllib.request.urlretrieve(f"{BASE}/{region}/NotoSerif{region}-{weight}.otf", cache)
    return cache


def cut(origin: Path, text: set, out: Path) -> None:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    font = TTFont(origin)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.desubroutinize = False
    opts.layout_features = ["kern", "liga", "locl", "ccmp", "mark"]
    subsetter = subset.Subsetter(options=opts)
    subsetter.populate(text="".join(sorted(text)))
    subsetter.subset(font)
    font.flavor = "woff2"
    font.save(out)
    have = set(TTFont(origin).getBestCmap())
    absent = sorted(c for c in text if ord(c) not in have)
    print(f"→ {out.relative_to(ROOT)}  {len(text)}자  {out.stat().st_size / 1024:.1f} KB"
          + (f"  원본에 없는 글자: {' '.join(absent)}" if absent else ""))


def main() -> None:
    for folder, region in LANGUAGES.items():
        for weight, use in WEIGHTS.items():
            cut(source(region, weight), chars(folder, use == "labels"), FONTS / f"NotoSerif{region}-{use}.woff2")
    cut(source("SC", "Regular"), set(SWITCH_NAMES), FONTS / "NotoSerifSC-names.woff2")


if __name__ == "__main__":
    sys.exit(main())
