#!/usr/bin/env python3
"""앱 화면 이미지(assets/screens)를 손질한다(2026-12-30). 앱 저장소의 tools/web_assets.py로 다시 만든 뒤에 한 번 돌린다.

- 쓰는 화면: 흐린 문단 뒤에 WebP 압축이 남긴 옅은 분홍 네모(바탕과 1~3단계 차이)를 바탕색 하나로 맞춘다.
- 중국어 짜임 · 교정 화면: 바닥에 남은 iOS 홈 막대를 같은 줄의 바로 바깥 색으로 메운다(다른 말의 화면에는 없다).

고친 파일은 손실 없이 저장한다 — 다시 압축하면 얼룩이 돌아온다. 이미 고친 파일은 그대로 둔다.

    python3 scripts/clean_screens.py && python3 scripts/build.py
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

SCREENS = Path(__file__).resolve().parent.parent / "assets" / "screens"


def flatten(pixels):
    """바탕색(가장 많은 색)과 4단계 안쪽으로 다른 점을 바탕색으로."""
    values = pixels.astype(int)
    solid = values[..., 3] > 250
    paper = np.array(Counter(map(tuple, values[solid][:, :3])).most_common(1)[0][0])
    near = solid & (np.abs(values[..., :3] - paper).max(-1) <= 4)
    pixels[near, :3] = paper


def drop_home_bar(pixels, scale):
    """막대가 있는 줄(800px 기준 1708~1729)을 막대 양옆의 색으로 잇는다."""
    top, bottom, left, right = (int(v * scale) for v in (1708, 1729, 236, 564))
    before = pixels[top:bottom, left - 4:left, :3].astype(float).mean(1)
    after = pixels[top:bottom, right:right + 4, :3].astype(float).mean(1)
    fill = np.linspace(0, 1, right - left)[None, :, None]
    new = np.round(before[:, None] * (1 - fill) + after[:, None] * fill)
    if np.abs(pixels[top:bottom, left:right, :3] - new).max() > 12:   # 막대가 있을 때만
        pixels[top:bottom, left:right, :3] = new


def main() -> None:
    for path in sorted(SCREENS.glob("*.webp")):
        pixels = np.array(Image.open(path).convert("RGBA"))
        old = pixels.copy()
        if "writing-" in path.name:
            flatten(pixels)
        elif path.name.startswith("zh-") and ("outline" in path.name or "spellcheck" in path.name):
            drop_home_bar(pixels, 1 if "-800" in path.name else 0.5)
        if (pixels != old).any():
            Image.fromarray(pixels).save(path, lossless=True, quality=75, method=4)
            print(f"{path.name}  {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    sys.exit(main())
