#!/usr/bin/env python3
"""큰 제목(첫 화면의 제목, 기능의 두 줄 제목, 문서 제목)의 서체 서브셋을 만든다(2026-12-30).

스토어 이미지의 제목과 같은 본명조 SemiBold다. 한국어 · 영문은 NotoSerifKR, 일본어는 NotoSerifJP에서 제목이 쓰는 글자만 남긴다.
중국어와 스페인어는 라벨 파일(subset_language_fonts.py)이 같은 굵기라 제목도 거기서 그린다.

    python3 scripts/subset_head_font.py

제목을 고치면 다시 돌린다. 빠진 글자는 build.py가 빌드 끝에 잡아 멈춘다.
원본(SIL OFL 1.1, assets/fonts/OFL-NotoSerifCJK.txt): https://github.com/notofonts/noto-cjk (Serif/SubsetOTF)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subset_body_font import ROOT  # noqa: E402
from subset_language_fonts import FONTS, cut, source  # noqa: E402

ALWAYS = {chr(c) for c in range(0x20, 0x7F)} | set("\u00a0‘’“”—·")


def head_chars(folder: str) -> set:
    """원고의 TITLE · HEAD 줄과 문서 제목(# ). 문서 제목은 build.py의 404에도 하나 있다."""
    out = set()
    for md in sorted((ROOT / "content" / folder).glob("*.md")):
        for line in md.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                out |= set(line[2:])
            elif line.startswith(("TITLE:", "HEAD:")):
                out |= set(line.split(":", 1)[1]) - {"|"}
    if not folder:
        out |= set(re.search(r'"heading": "(.*?)"', (ROOT / "scripts" / "build.py").read_text(encoding="utf-8"))[1])
        # 손으로 쓰는 Threads 중계 화면의 제목
        out |= set(re.search(r"<h1>(.*?)</h1>", (ROOT / "threads-callback" / "index.html").read_text(encoding="utf-8"))[1])
    return {c for c in out if c in (" ", "\u00a0") or c.strip()}


def main() -> None:
    cut(source("KR", "SemiBold"), ALWAYS | head_chars("") | head_chars("en"), FONTS / "NotoSerifKR-heads.woff2")
    cut(source("JP", "SemiBold"), ALWAYS | set("、。「」・ー") | head_chars("ja"), FONTS / "NotoSerifJP-heads.woff2")


if __name__ == "__main__":
    sys.exit(main())
