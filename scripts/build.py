#!/usr/bin/env python3
"""Rapt 법적 문서 빌더: content/*.md -> {slug}/index.html

content/terms.md, content/privacy.md 을 수정한 뒤 이 스크립트를 실행하면
terms/index.html, privacy/index.html 이 다시 생성된다. 마크다운은 이 두
문서에서 실제로 쓰는 부분집합만 지원한다: '# ', '## ', '> ' (블록인용),
빈 줄로 구분된 문단, '- ' 목록, 인라인 **굵게**, 인라인 [링크](주소).
"""
import hashlib
import json
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://rapt.kr"
# 링크 미리보기 카드는 언어마다 따로 둔다 — 영문 페이지를 공유했는데 한국어 문장이 박힌 카드가 뜨면 안 된다.
# 2026-12-30에 스토어 표지 2-1(한 줄에 검은 갓)을 가로로 눕힌 그림으로 바꿨다. 만드는 스크립트는 rapt-promo의
# store_redesign_1230/og.py. **그림을 바꾸면 파일 이름도 바꿀 것** — 메신저와 SNS가 주소 기준으로 오래 기억한다(README의
# OG 이미지 항목). 옛 파일(og-v12 등)은 이미 올라간 글의 미리보기를 위해 남겨 둔다. 대체 텍스트는 카드에 적힌 글과 그림을
# 그대로 옮긴다 — 스크린리더와, 그림을 못 불러온 미리보기가 읽는다.
OG_IMAGES = {"ko": "og-lamp-1200x630.png", "en": "og-lamp-en-1200x630.png", "ja": "og-lamp-ja-1200x630.png",
             "zh-Hans": "og-lamp-zh-hans-1200x630.png", "zh-Hant": "og-lamp-zh-hant-1200x630.png", "es": "og-lamp-es-1200x630.png"}
OG_ALTS = {
    "ko": "선 하나로 그린 검은 갓의 스탠드 아래 ‘글쓰기로의 몰입’과 ‘주변이 작아질수록 글이 커집니다’, 왼쪽 아래에 Rapt 워드마크",
    "en": "A black desk lamp drawn in a single line above “Focused Writing” and “The less there is around it, the more the writing grows”, with the Rapt wordmark below",
    "ja": "一本の線で描いた黒い笠のスタンドの下に「執筆に没頭する」と「まわりが静かになるほど、文章は大きくなる」、左下にRaptのワードマーク",
    "zh-Hans": "一条线画成的黑色台灯，灯下写着“沉浸写作”和“四周越安静，文字越辽阔”，左下角是 Rapt 文字标志",
    "zh-Hant": "一條線畫成的黑色檯燈，燈下寫著「沉浸寫作」和「四周越安靜，文字越遼闊」，左下角是 Rapt 文字標誌",
    "es": "Una lámpara negra dibujada con una sola línea sobre “Escribir sin distracción” y “Cuanto menos hay alrededor, más crece el texto”, con el nombre Rapt debajo",
}
OG_LOCALES = {"ko": "ko_KR", "en": "en_US", "ja": "ja_JP", "zh-Hans": "zh_CN", "zh-Hant": "zh_TW", "es": "es_MX"}
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mode import HEAD as MODE_HEAD, mode_html  # noqa: E402  화면 모드 고르기(2027-01-02)

TEMPLATE = (ROOT / "scripts" / "template.html").read_text(encoding="utf-8").replace("{{MODE}}", MODE_HEAD)
LANDING_TEMPLATE = (ROOT / "scripts" / "landing.html").read_text(encoding="utf-8").replace("{{MODE}}", MODE_HEAD)

# slug가 곧 배포 경로다 — {slug}/index.html 로 나간다.
#
# 영문판을 붙일 때는 slug에 "en/" 을 앞세운다(`en/terms` → /en/terms/).
# 언어를 하위 경로로 가르는 이유: GitHub Pages는 정적이라 Accept-Language
# 협상도 서버 리디렉션도 못 한다. 서브도메인은 DNS·인증서가 따로 붙고,
# 쿼리스트링은 검색엔진이 같은 페이지로 본다 — 하위 경로만 남는다.
# 한국어가 루트(/terms/)를 계속 차지하고 영문이 /en/ 아래로 들어간다.
DOCS = [
    # 쓰는 법(2026-12-30, 오너) — 처음 쓰는 분을 위한 한 편. 앱은 다음 판에서 같은 글을 앱 안에 담는다.
    {"slug": "guide", "lang": "ko", "title": "쓰는 법",
     "source": "guide.md", "alt": "en/guide",
     "description": "Rapt 쓰는 법. 메모에 적고, 글로 쓰고, 다듬어 내보내기까지. 2분이면 읽습니다."},
    {"slug": "en/guide", "lang": "en", "title": "Getting Started",
     "source": "en/guide.md", "alt": "guide",
     "description": "Getting started with Rapt: jot a note, write a draft, refine it and send it anywhere. A two-minute read."},
    {"slug": "ja/guide", "lang": "ja", "title": "使い方",
     "source": "ja/guide.md", "alt": "guide",
     "description": "Raptの使い方。メモに書き留め、文章にして、整えて書き出すまで。2分ほどで読めます。"},
    {"slug": "zh-hans/guide", "lang": "zh-Hans", "title": "使用方法",
     "source": "zh-hans/guide.md", "alt": "guide",
     "description": "Rapt 的使用方法。记下笔记，写成文章，打磨之后导出。两分钟读完。"},
    {"slug": "zh-hant/guide", "lang": "zh-Hant", "title": "使用方法",
     "source": "zh-hant/guide.md", "alt": "guide",
     "description": "Rapt 的使用方法。記下筆記，寫成文章，打磨之後匯出。兩分鐘讀完。"},
    {"slug": "es/guide", "lang": "es", "title": "Primeros pasos",
     "source": "es/guide.md", "alt": "guide",
     "description": "Primeros pasos con Rapt: anota una idea, escribe el texto, púlelo y llévalo a donde quieras. Se lee en dos minutos."},

    {"slug": "terms", "lang": "ko", "title": "이용약관",
     "source": "terms.md", "alt": "en/terms"},
    {"slug": "privacy", "lang": "ko", "title": "개인정보처리방침",
     "source": "privacy.md", "alt": "en/privacy"},
    {"slug": "support", "lang": "ko", "title": "지원",
     "source": "support.md", "alt": "en/support"},
    {"slug": "data-deletion", "lang": "ko", "title": "데이터 삭제",
     "source": "data-deletion.md", "alt": "en/data-deletion"},
    {"slug": "licenses", "lang": "ko", "title": "오픈소스 라이선스",
     "source": "licenses.md", "alt": "en/licenses"},

    {"slug": "en/terms", "lang": "en", "title": "Terms of Service",
     "source": "en/terms.md", "alt": "terms"},
    {"slug": "en/privacy", "lang": "en", "title": "Privacy Policy",
     "source": "en/privacy.md", "alt": "privacy"},
    {"slug": "en/support", "lang": "en", "title": "Support",
     "source": "en/support.md", "alt": "support"},
    {"slug": "en/data-deletion", "lang": "en", "title": "Data Deletion",
     "source": "en/data-deletion.md", "alt": "data-deletion"},
    {"slug": "en/licenses", "lang": "en", "title": "Open Source Licenses",
     "source": "en/licenses.md", "alt": "licenses"},

    # 일본어판(2026-12-28) — 일본어 앱이 /ja/ 주소를 연다(Rapt의 Localizable.xcstrings `url.*`).
    {"slug": "ja/terms", "lang": "ja", "title": "利用規約",
     "source": "ja/terms.md", "alt": "terms"},
    {"slug": "ja/privacy", "lang": "ja", "title": "プライバシーポリシー",
     "source": "ja/privacy.md", "alt": "privacy"},
    {"slug": "ja/support", "lang": "ja", "title": "サポート",
     "source": "ja/support.md", "alt": "support"},
    {"slug": "ja/data-deletion", "lang": "ja", "title": "データの削除",
     "source": "ja/data-deletion.md", "alt": "data-deletion"},
    {"slug": "ja/licenses", "lang": "ja", "title": "オープンソースライセンス",
     "source": "ja/licenses.md", "alt": "licenses"},

    # 중국어 간체 · 번체와 스페인어(2026-12-30, 앱 1.4) — 그 말의 앱이 이 주소를 연다(Localizable.xcstrings `url.*`).
    {"slug": "zh-hans/terms", "lang": "zh-Hans", "title": "使用条款",
     "source": "zh-hans/terms.md", "alt": "terms"},
    {"slug": "zh-hans/privacy", "lang": "zh-Hans", "title": "隐私政策",
     "source": "zh-hans/privacy.md", "alt": "privacy"},
    {"slug": "zh-hans/support", "lang": "zh-Hans", "title": "支持",
     "source": "zh-hans/support.md", "alt": "support"},
    {"slug": "zh-hans/data-deletion", "lang": "zh-Hans", "title": "数据删除",
     "source": "zh-hans/data-deletion.md", "alt": "data-deletion"},
    {"slug": "zh-hans/licenses", "lang": "zh-Hans", "title": "开源许可",
     "source": "zh-hans/licenses.md", "alt": "licenses"},
    {"slug": "zh-hant/terms", "lang": "zh-Hant", "title": "使用條款",
     "source": "zh-hant/terms.md", "alt": "terms"},
    {"slug": "zh-hant/privacy", "lang": "zh-Hant", "title": "隱私權政策",
     "source": "zh-hant/privacy.md", "alt": "privacy"},
    {"slug": "zh-hant/support", "lang": "zh-Hant", "title": "支援",
     "source": "zh-hant/support.md", "alt": "support"},
    {"slug": "zh-hant/data-deletion", "lang": "zh-Hant", "title": "資料刪除",
     "source": "zh-hant/data-deletion.md", "alt": "data-deletion"},
    {"slug": "zh-hant/licenses", "lang": "zh-Hant", "title": "開放原始碼授權",
     "source": "zh-hant/licenses.md", "alt": "licenses"},
    {"slug": "es/terms", "lang": "es", "title": "Términos de uso",
     "source": "es/terms.md", "alt": "terms"},
    {"slug": "es/privacy", "lang": "es", "title": "Política de privacidad",
     "source": "es/privacy.md", "alt": "privacy"},
    {"slug": "es/support", "lang": "es", "title": "Soporte",
     "source": "es/support.md", "alt": "support"},
    {"slug": "es/data-deletion", "lang": "es", "title": "Eliminación de datos",
     "source": "es/data-deletion.md", "alt": "data-deletion"},
    {"slug": "es/licenses", "lang": "es", "title": "Licencias de código abierto",
     "source": "es/licenses.md", "alt": "licenses"},
]

# 푸터 문서 목록. 같은 언어 안에서만 이동한다 — 영문 페이지에서 한국어 문서로
# 빠지면 되돌아올 길이 없다. 언어를 건너는 이동은 {{LANG_SWITCH}} 하나가 맡는다.
FOOTER = {
    "ko": [("/guide/", "쓰는 법"),
           ("/support/", "지원"), ("/terms/", "이용약관"),
           ("/privacy/", "개인정보처리방침"), ("/data-deletion/", "데이터 삭제"),
           ("/licenses/", "오픈소스 라이선스")],
    "en": [("/en/guide/", "Getting Started"),
           ("/en/support/", "Support"), ("/en/terms/", "Terms of Service"),
           ("/en/privacy/", "Privacy Policy"),
           ("/en/data-deletion/", "Data Deletion"),
           ("/en/licenses/", "Open Source Licenses")],
    "ja": [("/ja/guide/", "使い方"),
           ("/ja/support/", "サポート"), ("/ja/terms/", "利用規約"),
           ("/ja/privacy/", "プライバシーポリシー"),
           ("/ja/data-deletion/", "データの削除"),
           ("/ja/licenses/", "オープンソースライセンス")],
    "zh-Hans": [("/zh-hans/guide/", "使用方法"),
           ("/zh-hans/support/", "支持"),
           ("/zh-hans/terms/", "使用条款"),
           ("/zh-hans/privacy/", "隐私政策"),
           ("/zh-hans/data-deletion/", "数据删除"),
           ("/zh-hans/licenses/", "开源许可")],
    "zh-Hant": [("/zh-hant/guide/", "使用方法"),
           ("/zh-hant/support/", "支援"),
           ("/zh-hant/terms/", "使用條款"),
           ("/zh-hant/privacy/", "隱私權政策"),
           ("/zh-hant/data-deletion/", "資料刪除"),
           ("/zh-hant/licenses/", "開放原始碼授權")],
    "es": [("/es/guide/", "Primeros pasos"),
           ("/es/support/", "Soporte"),
           ("/es/terms/", "Términos de uso"),
           ("/es/privacy/", "Política de privacidad"),
           ("/es/data-deletion/", "Eliminación de datos"),
           ("/es/licenses/", "Licencias de código abierto")],
}

# 언어 전환 링크에 붙는 라벨 — 항상 **가려는 쪽 언어로** 적는다. 읽지 못하는
# 언어로 쓰인 "English"는 출구가 되지 못한다.
SWITCH_LABEL = {"ko": "한국어", "en": "English", "ja": "日本語",
                "zh-Hans": "简体中文", "zh-Hant": "繁體中文", "es": "Español"}

# 랜딩과 404. 랜딩은 2026-09-23까지 손수 쓴 index.html이었는데, 영문 홈이
# 생기면서 **손으로 관리하는 페이지가 4개**가 될 참이었다. 푸터가 이미 세 곳에서
# 따로 놀고 있었고(404의 푸터엔 사업자 정보가 빠져 있었다) 한 곳 더 늘리는 건
# 시간 문제라, 헤더·푸터·언어 전환을 **코드 한 곳에서 생성**하는 쪽으로 옮겼다.
LANDINGS = [
    # 탭 제목은 무엇인지까지 말한다(2026-10-07, 앱 완성도 점검 21) — 「Rapt」뿐이라
    # 검색 결과·공유 카드(og:title이 같은 값)에서 무슨 페이지인지 알 수 없었다.
    {"slug": "", "lang": "ko", "source": "home.md", "alt": "en",
     "title": "Rapt: 글쓰기로의 몰입",
     # 리드와 같은 문장으로 맞춘다(2026-09-28). 예전 문장("떠오른 순간은…")이
     # 리드가 바뀐 뒤에도 여기와 링크 카드에만 남아, 공유된 카드와 페이지가
     # 다른 말을 하고 있었다.
     "description": "주변이 작아질수록 글이 커집니다. "
                    "메모에서 시작해 글을 완성하는 미니멀 글쓰기 앱, Rapt."},
    {"slug": "en", "lang": "en", "source": "en/home.md", "alt": "",
     "title": "Rapt: Focused Writing",
     "description": "The less there is around it, the more the writing grows. "
                    "A minimal writing app built for focus."},
    {"slug": "ja", "lang": "ja", "source": "ja/home.md", "alt": "",
     "title": "Rapt: 書くことに、没頭する",
     "description": "まわりが静かになるほど、文章は大きくなる。"
                    "書くことに集中するためのミニマルな執筆アプリ、Rapt。"},
    {"slug": "zh-hans", "lang": "zh-Hans", "source": "zh-hans/home.md", "alt": "",
     "title": "Rapt: 沉浸写作",
     "description": "四周越安静，文字越辽阔。一款让人沉浸于写作的极简写作 App。"},
    {"slug": "zh-hant", "lang": "zh-Hant", "source": "zh-hant/home.md", "alt": "",
     "title": "Rapt: 沉浸寫作",
     "description": "四周越安靜，文字越遼闊。一款讓人沉浸於寫作的極簡寫作 App。"},
    {"slug": "es", "lang": "es", "source": "es/home.md", "alt": "",
     "title": "Rapt: escribir sin distracción",
     "description": "Cuanto menos hay alrededor, más crece el texto. "
                    "Una app minimalista para escribir con concentración."},
]

NOT_FOUND = {"lang": "ko", "title": "찾을 수 없는 페이지",
             "heading": "여기엔 아무것도 없어요",
             "body": ["주소를 다시 확인해 주세요.",
                      '<a href="/">Rapt로 돌아가기 →</a>',
                      # 영문 방문자에게도 출구 하나(2026-11-05 검토) — /en/ 아래 없는 주소도 이 404가 받는다.
                      '<span lang="en">Nothing here. <a href="/en/">Back to Rapt →</a></span>',
                      # 일본어도 같은 까닭(2026-12-30) — 일본어 페이지를 연 뒤에도 이 줄이 빠져 있었다.
                      '<span lang="ja">ページが見つかりません。<a href="/ja/">Raptに戻る →</a></span>',
                      '<span lang="zh-Hans">找不到这个页面。<a href="/zh-hans/">返回 Rapt →</a></span>',
                      '<span lang="zh-Hant">找不到這個頁面。<a href="/zh-hant/">返回 Rapt →</a></span>',
                      '<span lang="es">Aquí no hay nada. <a href="/es/">Volver a Rapt →</a></span>']}

# 사업자 정보 — Meta 비즈니스 인증이 "법적 상호가 웹사이트에 없어 이 사이트가
# 그 사업자의 것인지 확인할 수 없다"로 거절한 자리다(2026-09-23). **상호는
# 사업자등록증 표기 그대로 둘 것** — Meta가 문서와 글자로 대조한다.
# 주소 줄은 2026-10-28에 뺐다. 사업장 주소가 자택이고, Meta가 본 것은 상호였다.
# 이 사이트에서는 아무것도 팔지 않으니 주소를 적어야 할 곳도 아니다.
# 사업장 주소를 옮기기 전에는 다시 넣지 말 것.
# 2026-11-05 오너 결정으로 영문 이름의 「goods」와 「대표 김재민」을 뺐다. Meta가 대조한 것은
# 법적 상호 「카인드닷츠」였고(인증 2026-09-23 통과, 앱 Live 2026-11-04) 그 글자는 그대로다.
# 2026-12-30 오너 결정으로 두 번호(사업자등록 · 통신판매업 신고)는 지원 페이지의 「운영자 정보」로 옮겼다 — 이 사이트는
# 파는 곳이 아니라 전자상거래법 제10 · 13조의 표시 의무가 걸리지 않는다고 보았다. **유료 기능을 넣을 때 다시 정할 것**
# (그때는 대표자 · 주소 · 전화번호까지 걸릴 수 있다). 상호는 Meta 앱을 닫기 전에는 빼지 말 것.
BUSINESS = ("카인드닷츠 (KIND_DOTS)")


def home(lang: str) -> str:
    # 주소는 모두 소문자다 — zh-Hans의 페이지는 /zh-hans/ 아래에 선다.
    return "/" if lang == "ko" else f"/{lang.lower()}/"


def path_in(lang: str, ko_path: str) -> str:
    """한국어판 경로(빈 문자열이면 루트) → 그 언어의 주소."""
    return home(lang) + (f"{ko_path}/" if ko_path else "")


def header_html(lang: str, alt: str, wordmark: bool) -> str:
    """상단 바 — 워드마크(왼쪽), 언어 전환과 화면 모드(오른쪽, scripts/mode.py).

    전환 링크가 푸터 맨 아래, 이메일과 사업자 정보 **뒤**에 있어서 페이지에서
    가장 마지막에 보이는 자리였다(오너 지적, 2026-09-23). 위로 올리면서 형식도
    바꿨다: 가려는 쪽 하나만 걸어두면 지금 무슨 언어를 보고 있는지가 안 보이므로
    **둘 다 적고 현재 언어를 잉크로** 둔다 — 앱이 상태를 색이 아니라 형태·농도로
    말하는 것과 같다. 랜딩에는 큰 워드마크가 히어로 안에 있으므로 여기선 뺀다.
    """
    ko_path = re.sub(r"^(en|ja|zh-hans|zh-hant|es)(/|$)", "", alt)
    parts = []
    if wordmark:
        parts.append(f'  <a class="wordmark" href="{home(lang)}">Rapt</a>')
    links = "".join(
        f'<span class="lang-on">{label}</span>' if code == lang else
        f'<a href="{path_in(code, ko_path)}" hreflang="{code}" lang="{code}">{label}</a>'
        for code, label in SWITCH_LABEL.items())
    parts.append(f'  <p class="lang">{links}</p>')
    parts.append(mode_html(lang))
    return '<header class="site-header">\n' + "\n".join(parts) + "\n</header>"


def footer_html(lang: str) -> str:
    def nav_link(href: str, label: str) -> str:
        # 처리방침 링크만 class를 달아 CSS가 잉크로 구분한다(표준 개인정보 보호지침 제20조).
        mark = ' class="privacy"' if href.endswith("privacy/") else ""
        return f'    <a href="{href}"{mark}>{label}</a>'
    nav = "\n".join(nav_link(href, label) for href, label in FOOTER[lang])
    # 영문 페이지에서 한국어 사업자 정보는 한국어로 읽히게(스크린리더·서체 선택).
    business_lang = ' lang="ko"' if lang != "ko" else ""
    return (
        '<footer class="site-footer">\n'
        f'  <a class="wordmark" href="{home(lang)}">Rapt</a>\n'
        f'  <nav class="footer-nav">\n{nav}\n  </nav>\n'
        '  <div class="footer-contact">\n'
        f'    <span class="footer-business"{business_lang}>{BUSINESS}</span>\n'
        '    <a class="footer-mail" href="mailto:support@rapt.kr">support@rapt.kr</a>\n'
        '  </div>\n'
        '</footer>'
    )


def alternates_html(ko_path: str) -> str:
    """ko_path는 한국어판 경로(빈 문자열이면 루트)."""
    return "\n".join(
        [f'<link rel="alternate" hreflang="{code}" href="{SITE}{path_in(code, ko_path)}" />' for code in SWITCH_LABEL]
        + [f'<link rel="alternate" hreflang="x-default" href="{SITE}{path_in("ko", ko_path)}" />'])


def inline(text: str) -> str:
    # 링크를 굵게보다 먼저 — 링크 라벨 안에 **굵게**가 들어와도 순서가 꼬이지 않는다.
    # (이 지원이 없어서 terms.md 3조의 [개인정보처리방침](/privacy/)이 실제 사이트에
    # 마크다운 원문 그대로 노출되고 있었다. 2026-09-11 발견.)
    text = re.sub(r"\[([^\]]+?)\]\(([^)]+?)\)", r'<a href="\2">\1</a>', text)
    # ==강조== → 500자 초과 밑칠. 오너가 원고에서 쓰는 표기 그대로 받는다.
    text = re.sub(r"==(.+?)==", r'<mark class="overflow">\1</mark>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    # 한국어 줄바꿈 다듬기(2026-11-05 검토) — 「~할 수 있다/없다」의 「수」가 줄 끝·머리에 혼자
    # 떨어지지 않게, 가운뎃점이 줄 머리에 와서 글머리표처럼 보이지 않게 붙임 공백(U+00A0)을 쓴다.
    text = re.sub(r"(?<=[가-힣]) 수 (?=[있없])", "\u00a0수\u00a0", text)
    text = text.replace(" · ", "\u00a0· ")
    # 「글로 쓰기」 같은 짧은 이름과 「한 번」도 두 줄로 갈라지지 않게(2026-12-30) — 첫 화면에서 「글로 / 쓰기」,
    # 「한 / 번에」로 끊겼다. 긴 인용(법 이름 등)은 그대로 둔다.
    text = re.sub(r"「([^」]{1,12})」", lambda m: "「" + m[1].replace(" ", "\u00a0") + "」", text)
    # 버튼 이름의 낫표를 작은따옴표로 바꿨다(오너 2026-12-30, 문구 점검 11번) — 한글이 든 짧은 이름에만 건다.
    text = re.sub(r"‘([^’]{0,11}[가-힣][^’]{0,11})’", lambda m: "‘" + (m[1].replace(" ", "\u00a0") if len(m[1]) <= 12 else m[1]) + "’", text)
    text = re.sub(r"(?<![가-힣])한 번(?=[에으\s])", "한\u00a0번", text)
    text = text.replace("열 장까지", "열\u00a0장까지")
    # 닫는 괄호 · 낫표 뒤의 조사가 줄 머리에 혼자 떨어지지 않게(2026-12-30) — 폰에서 「…운영자”) / 가 개발·운영하며」로
    # 끊겼다. 보이지 않는 붙임 글자(U+2060)로 잇는다.
    text = re.sub(r"(?<=[)」”’])(?=[가-힣])", "\u2060", text)
    # 일본어 제목이 낱말 가운데(オープンソー / スライセンス)에서 갈리지 않게 끊을 자리를 알려 준다(site.css의 ja h1과 짝).
    text = text.replace("オープンソースライセンス", "オープンソース<wbr>ライセンス")
    # 영문 아포스트로피는 둥근 것으로 — 나눔명조 라틴의 곧은 ' 는 따옴표처럼 서 있다.
    return re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "\u2019", text)


def strip_comments(html: str) -> str:
    """템플릿의 주석은 고치는 사람을 위한 것이라 페이지로 내보내지 않는다(2026-12-30). 그동안 첫 화면의 소스에
    「출시 교체 지점」 같은 내부 메모가 그대로 실려 누구나 볼 수 있었다."""
    return re.sub(r"[ \t]*<!--.*?-->\n?", "", html, flags=re.S)


def render_body(md_text: str) -> str:
    lines = md_text.splitlines()
    html = []
    i = 0
    para_buf = []

    def flush_para():
        if para_buf:
            html.append("<p>" + inline(" ".join(para_buf)) + "</p>")
            para_buf.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith("# "):
            flush_para()
            html.append(f"<h1>{inline(line[2:].strip())}</h1>")
        elif line.startswith("## "):
            flush_para()
            html.append(f"<h2>{inline(line[3:].strip())}</h2>")
        elif line.startswith(">"):
            flush_para()
            quote_paras, cur = [], []
            while i < len(lines) and lines[i].startswith(">"):
                content = lines[i][1:].strip()
                if content:
                    cur.append(content)
                else:
                    if cur:
                        quote_paras.append(" ".join(cur))
                    cur = []
                i += 1
            if cur:
                quote_paras.append(" ".join(cur))
            inner = "".join(f"<p>{inline(p)}</p>" for p in quote_paras)
            html.append(f'<blockquote class="note">{inner}</blockquote>')
            continue
        elif line.startswith("- "):
            # 목록. 이 지원이 없어서 support.md의 항목들이 '-'를 글자로 달고
            # 한 문단으로 뭉쳐 나왔다(2026-09-18 발견, 인라인 링크와 같은 누락).
            flush_para()
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(inline(lines[i][2:].strip()))
                i += 1
            html.append("<ul>" + "".join(f"<li>{it}</li>" for it in items) + "</ul>")
            continue
        elif line.strip() == "":
            flush_para()
        else:
            para_buf.append(line.strip())
        i += 1
    flush_para()
    return "\n".join(html)


# 출시 전·후 구간 표시(2026-10-04). 출시일에 바뀌어야 하는 문서 문구 — 약관·방침
# 머리말의 시행일, 지원 페이지의 얼리 사용자 공지 — 를 미리 써 두고 LAUNCHED가
# 고르게 한다. 표시는 한 줄을 통째로 차지해야 한다.
LAUNCH_MARK = re.compile(r"^<!-- (/?)(launch|prelaunch) -->\s*$")


def apply_launch(md_text: str, source: str) -> str:
    """`<!-- prelaunch -->`…`<!-- /prelaunch -->`는 출시 전에만, `<!-- launch -->`…
    `<!-- /launch -->`는 출시 뒤에만 남긴다. 표시 줄 자체는 지워지므로, 인용(>)이
    표시를 사이에 두고 이어져도 하나로 붙는다. 출시 뒤 구간의 `{{LAUNCH_DATE}}`는
    LAUNCH_DATE로 바뀐다.

    짝이 안 맞거나 닫히지 않은 표시는 **빌드를 멈춘다** — 출시 전 문구가 출시 뒤에
    조용히 남거나 공지가 조용히 빠지는 게 이 장치에서 가장 나쁜 실패라서다.
    """
    out, open_block = [], None
    for number, line in enumerate(md_text.splitlines(), 1):
        mark = LAUNCH_MARK.match(line)
        if mark:
            closing, name = mark.group(1) == "/", mark.group(2)
            if closing != (open_block is not None) or (closing and name != open_block):
                raise SystemExit(f"{source}:{number} — 출시 구간 표시의 짝이 안 맞는다: {line.strip()}")
            open_block = None if closing else name
            continue
        if open_block == ("prelaunch" if LAUNCHED else "launch"):
            continue
        out.append(line)
    if open_block:
        raise SystemExit(f"{source} — <!-- {open_block} -->가 닫히지 않았다")
    text = "\n".join(out) + ("\n" if md_text.endswith("\n") else "")
    if LAUNCHED:
        return text.replace("{{LAUNCH_DATE}}", LAUNCH_DATE)
    if "{{LAUNCH_DATE}}" in text:
        raise SystemExit(f"{source} — 출시 뒤 구간 밖에 {{{{LAUNCH_DATE}}}}가 있다")
    return text


SPANISH_MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")


def date_words(day: date, lang: str) -> str:
    return {"ko": f"{day.year}년 {day.month}월 {day.day}일", "ja": f"{day.year}年{day.month}月{day.day}日",
            "zh-Hans": f" {day.year} 年 {day.month} 月 {day.day} 日", "zh-Hant": f" {day.year} 年 {day.month} 月 {day.day} 日",
            "es": f"{day.day} de {SPANISH_MONTHS[day.month - 1]} de {day.year}"}.get(lang, f"{day:%B} {day.day}, {day.year}")


def apply_dates(text: str, lang: str, source: str) -> str:
    """약관 · 방침 새 판의 날짜 — 게시하는 날(POSTED) 하나에서 셈한다. 방침은 7일 뒤(14항), 약관은 30일 뒤(9조 — 불리한 변경)다.
    게시일이 비어 있으면 빌드를 멈춘다: 빈 날짜가 게시되는 것이 가장 나쁜 실패다. 초안을 눈으로 볼 때만 `--draft`."""
    if VISITS_POSTED:
        day = date.fromisoformat(VISITS_POSTED) + timedelta(days=7)
        text = text.replace("{{VISITS_FROM_TEXT}}", date_words(day, lang))
    elif "{{VISITS_FROM_TEXT}}" in text:
        raise SystemExit(f"{source} — 방침을 고쳐 올리는 날(VISITS_POSTED)을 'YYYY-MM-DD'로 채울 것")
    text = text.replace("{{REVISED}}", MODE_POSTED).replace("{{MODE_FROM_TEXT}}", date_words(date.fromisoformat(MODE_POSTED), lang))
    if not re.search(r"\{\{(POSTED|(TERMS|POLICY)_FROM(_TEXT)?)\}\}", text):
        return text
    if not POSTED:
        if "--draft" not in sys.argv:
            raise SystemExit(f"{source} — 게시일(POSTED)을 'YYYY-MM-DD'로 채울 것. 초안만 보려면 --draft")
        blank = {"ko": ("(게시일)", "(게시 {}일 뒤)"), "en": ("(posting date)", "({} days after posting)"),
                 "ja": ("（掲載日）", "（掲載の{}日後）"), "zh-Hans": ("（发布日）", "（发布 {} 天后）"),
                 "zh-Hant": ("（發布日）", "（發布 {} 天後）"), "es": ("(fecha de publicación)", "({} días después de publicarse)")}[lang]
        for name, days in (("TERMS_FROM", 30), ("POLICY_FROM", 7)):
            text = text.replace("{{%s}}" % name, blank[1].format(days)).replace("{{%s_TEXT}}" % name, blank[1].format(days))
        return text.replace("{{POSTED}}", blank[0])
    posted = date.fromisoformat(POSTED)
    for name, days in (("TERMS_FROM", 30), ("POLICY_FROM", 7)):
        day = posted + timedelta(days=days)
        text = text.replace("{{%s}}" % name, day.isoformat()).replace("{{%s_TEXT}}" % name, date_words(day, lang))
    return text.replace("{{POSTED}}", POSTED)


def build_doc(doc: dict) -> None:
    src = ROOT / "content" / doc["source"]
    md_text = apply_launch(src.read_text(encoding="utf-8"), doc["source"])
    md_text = apply_dates(md_text, doc["lang"], doc["source"])
    body_html = render_body(md_text)

    lang = doc["lang"]
    ko_path = doc["slug"] if lang == "ko" else doc["alt"]

    out_dir = ROOT / doc["slug"]
    out_dir.mkdir(parents=True, exist_ok=True)
    page = (
        TEMPLATE
        .replace("{{TITLE}}", f'{doc["title"]} · Rapt')
        .replace("{{DESCRIPTION}}", doc.get("description", f'Rapt {doc["title"]}'))
        .replace("{{PATH}}", doc["slug"] + "/")
        .replace("{{LANG}}", lang)
        .replace("{{ALTERNATES}}", alternates_html(ko_path))
        .replace("{{HEADER}}", header_html(lang, doc["alt"], wordmark=True))
        .replace("{{FOOTER}}", footer_html(lang))
        .replace("{{BODY}}", body_html)
    )
    page = head_preload(body_preload(og_meta(page, lang), lang), lang)
    (out_dir / "index.html").write_text(count_opens(page), encoding="utf-8")
    print(f"wrote {out_dir / 'index.html'}")


# 출시 스위치(출시 교체 지점 ①, scripts/landing.html). **출시 당일 True로 바꾸고**
# build.py → 배포. 그 전에는 이 주소가 스토어에 없는 페이지라 링크를 걸지 않는다 —
# 앱의 SyncStatusView.macAppStoreURL과 같은 판단이다(죽은 링크를 심지 않는다).
# 번호는 App Store Connect의 Apple ID(오너, 2026-09-30). iPhone과 Mac이 한 번들 ID
# (한 앱 레코드)라 주소도 하나다.
LAUNCHED = True
APP_STORE_URL = "https://apps.apple.com/app/id6815147495"
# 나라를 박지 않은 주소는 iPhone·Mac에서는 방문자의 스토어로 열리지만, 데스크톱 브라우저에서는
# 미국 스토어 웹 페이지로 간다(2026-11-05 검토 A6). 한국어 페이지는 한국 스토어로 못 박는다.
# 영문 페이지는 그대로 둔다 — 판매 지역이 EU를 뺀 전부라 미국 스토어에도 있다.
STORE_URLS = {"ko": APP_STORE_URL.replace("/app/", "/kr/app/"), "en": APP_STORE_URL,
              "ja": APP_STORE_URL.replace("/app/", "/jp/app/"),
              "zh-Hans": APP_STORE_URL.replace("/app/", "/cn/app/"), "zh-Hant": APP_STORE_URL.replace("/app/", "/tw/app/"),
              "es": APP_STORE_URL.replace("/app/", "/mx/app/")}
# 출시일 — LAUNCHED와 **함께** 채운다("YYYY-MM-DD", 2026-10-04). 약관·방침 머리말의
# 시행일이 되고, 지원 페이지의 얼리 사용자 공지도 이때 같이 나간다(apply_launch).
# LAUNCHED가 True인데 비어 있으면 빌드가 멈춘다.
LAUNCH_DATE = "2026-11-06"
# 약관 · 방침의 이번 판을 게시하는 날(apply_dates). 게시하는 그날 채운다.
POSTED = "2026-12-30"

# 웹사이트가 열린 횟수 세기(2026-12-31, 오너 결정). 방침 1 · 4 · 5 · 9항이 이 동작을 설명한다.
# - VISITS_POSTED: 방침에 이 내용을 올리는 날. 7일 뒤부터 적용된다고 적힌다. 1.3판 방침의 날짜(POSTED)는 건드리지 않는다.
# - COUNT_OPENS: 적용일이 되기 전에는 **켜지 말 것**. 켜기 전에 집계 창구(rapt-api 저장소 visits/)를 먼저 올린다.
#   로그인 중계 화면(threads-callback)과 404에는 넣지 않는다.
VISITS_POSTED = "2027-01-01"
# 화면 모드 고르기를 올리는 날(2027-01-02, 오너). 방침의 최종 개정일이자, 9항의 새 문장(고른 모드를 브라우저에 저장한다)이
# 적용되는 날이다. 다른 날짜들(POSTED · VISITS_POSTED)은 그대로 둔다.
MODE_POSTED = "2027-01-02"
COUNT_OPENS = False
COUNT_URL = "https://rapt-visits.pages.dev/open"
COUNT_SCRIPT = """<script>
(function () {
  if (location.hostname !== "rapt.kr" || !navigator.sendBeacon) return;
  if (navigator.webdriver || /bot|crawl|spider|headless/i.test(navigator.userAgent)) return;
  var entry = performance.getEntriesByType("navigation")[0];
  if (entry && entry.type !== "navigate") return;
  var from = "";
  try { from = new URL(document.referrer).hostname; } catch (e) {}
  function send() {
    if (document.visibilityState !== "visible") return;
    document.removeEventListener("visibilitychange", send);
    navigator.sendBeacon("%s", JSON.stringify({ page: location.pathname, from: from }));
  }
  document.addEventListener("visibilitychange", send);
  send();
})();
</script>
""" % COUNT_URL


def count_opens(html: str) -> str:
    """열린 횟수 세기. 새로 고침과 뒤로 가기는 세지 않고, 뒤에서 열린 탭은 화면에 보일 때 센다."""
    if not COUNT_OPENS:
        return html
    if date.today() < date.fromisoformat(VISITS_POSTED) + timedelta(days=7):
        raise SystemExit("방침의 적용일 전에는 열린 횟수를 세지 않는다(COUNT_OPENS)")
    return html.replace("</body>", COUNT_SCRIPT + "</body>")

# ── 랜딩 ─────────────────────────────────────────────────────────
#
# 2026-12-30 재설계 — 스토어 이미지의 새 표지(오너가 고른 2-1 「한 줄에 검은 갓」)에 맞췄다. 페이지 전체를 **선 하나**가
# 잇는다: 스탠드의 갓을 매단 선이 왼쪽 여백을 따라 끝까지 내려가고, 마지막에 꺾여 책 한 쪽의 테두리를 그리며 끝난다.
#
#   스탠드 · 제목 · 배지 + 쓰는 화면 → 기능 셋(두 줄 제목 + 화면) → 작은 기능 넷 → 책 한 쪽 → 맺음 인용
#
# 그 전 판(2026-09-28, 가운데 축과 화면 다섯 장의 무대)은 git 기록에 있다.
#
# 원고(home.md)와의 계약:
#   TITLE: 첫 줄 / TITLE: 둘째 줄    첫 화면의 큰 제목(스토어 표지와 같은 말)
#   LEDE: 문장                      제목 아래 한 문장(여러 줄 = 좁은 화면에서도 거기서 줄을 바꾼다)
#   HERO_SHOT: 이름 | 대체 텍스트    제목 옆 화면,  HERO_LABEL: 그 화면 아래 한 줄
#   OPENING: 라벨                   이 라벨의 절은 첫 화면의 소개 문장이 된다
#   QUOTE: 문장 / QUOTE_BY: 출처     맺음 자리의 인용
#   ## 라벨 아래 HEAD: 앞줄 | 뒷줄   두 줄 제목(스토어 이미지의 제목과 같은 말). 화면이나 카드가 있는 절에만 쓴다
#   ## 라벨 아래 SHOT: 이름 | 대체 텍스트   그 기능의 화면
#   ## 라벨 아래 CARD: 이름 | 대체 텍스트   선이 테두리를 그리는 책 한 쪽(assets/cards) — 하나뿐이고 맨 끝에 선다
#   HEAD가 없는 절은 작은 칸이 된다.
#
# 화면 파일은 앱 저장소의 `tools/web_assets.py`가 스크린샷 원본에서 만든다
# (`assets/screens/<이름>-<light|dark>-<400|800>.webp`). 배색은 <picture>의
# media가 방문자 설정을 따라 고른다 — 사이트 CSS가 prefers-color-scheme만
# 보므로 정확히 같은 조건이다. URL에는 내용 해시를 여기서 직접 붙인다 — 이
# 마크업은 템플릿이 아니라 여기서 생성되므로 stamp_assets.py가 볼 수 없다.
SCREEN_DIR = "/assets/screens"
# 원본은 전부 6.9인치(1320×2868). 800px 폭이면 높이 1738 — width/height를
# 박아둬야 이미지가 오기 전에 자리가 잡혀 글이 밀려 내려가지 않는다.
SCREEN_WH = (800, 1738)
# 그려지는 폭은 site.css의 .phone과 맞춘다(어느 화면에서나 300px, 더 좁은 폰에서는 줄어든다).
PHONE_SIZES = "300px"
CARD_DIR = "/assets/cards"


def asset_url(path: str) -> str:
    data = (ROOT / path.lstrip("/")).read_bytes()
    return f"{path}?v={hashlib.sha256(data).hexdigest()[:10]}"


def split_spec(spec: str) -> tuple:
    name, _, alt = (part.strip() for part in spec.partition("|"))
    if not alt:
        raise SystemExit(f"화면 '{name}'에 대체 텍스트가 없다 — `이름 | 설명` 꼴로 쓸 것")
    return name, alt


def phone_html(spec: str, caption: str = "", first: bool = False) -> str:
    """앱 화면 한 장. 기기 틀 없이 옅은 선으로만 가장자리를 세운다(site.css .phone)."""
    name, alt = split_spec(spec)

    def srcset(scheme: str) -> str:
        urls = []
        for w in (400, 800):
            path = f"{SCREEN_DIR}/{name}-{scheme}-{w}.webp"
            if not (ROOT / path.lstrip("/")).exists():
                # 조용히 깨진 이미지를 내보내느니 빌드를 멈춘다.
                raise SystemExit(f"{path}가 없다 — 앱 저장소에서 tools/web_assets.py를 먼저 돌릴 것")
            urls.append(f"{asset_url(path)} {w}w")
        return ", ".join(urls)

    loading = "" if first else ' loading="lazy"'   # 첫 화면의 한 장만 바로 받는다
    return (
        f'<figure class="phone">'
        f'<picture>'
        f'<source media="(prefers-color-scheme: dark)" srcset="{srcset("dark")}" sizes="{PHONE_SIZES}" />'
        f'<img src="{asset_url(f"{SCREEN_DIR}/{name}-light-800.webp")}" srcset="{srcset("light")}" '
        f'sizes="{PHONE_SIZES}" width="{SCREEN_WH[0]}" height="{SCREEN_WH[1]}" alt="{alt}"{loading} decoding="async" />'
        f'</picture>'
        + (f'<figcaption>{inline(caption)}</figcaption>' if caption else "")
        + '</figure>'
    )


def card_html(spec: str) -> str:
    """책 한 쪽 — 이미지로 저장한 진짜 결과물이다. 테두리는 이미지가 아니라 페이지의 선이 그린다(site.css .page)."""
    name, alt = split_spec(spec)
    path = f"{CARD_DIR}/{name}-900.webp"
    if not (ROOT / path.lstrip("/")).exists():
        raise SystemExit(f"{path}가 없다")
    return (f'<figure class="page"><img src="{asset_url(path)}" width="900" height="1125" alt="{alt}" '
            f'loading="lazy" decoding="async" /></figure>')


def head_html(spec: str) -> str:
    """두 줄 제목 — 앞줄은 흐리게, 뒷줄은 잉크로(스토어 이미지와 같다). 두 줄 사이의 띄어쓰기는 소리로 읽을 때를 위한 것이다."""
    first, _, second = (part.strip() for part in spec.partition("|"))
    if not second:
        raise SystemExit(f"HEAD는 `앞줄 | 뒷줄` 꼴로 쓸 것: {spec}")
    return f'<h2 class="head"><span class="far">{inline(first)}</span> <span>{inline(second)}</span></h2>'


def parse_landing(md_text: str):
    """랜딩 원고 → (머리 값들, 절 목록). 절은 {label, paras, head, shot, card}.

    형식은 두 부분이다. 머리는 `KEY: 값` 줄(TITLE · LEDE · QUOTE · NOTICE는 여러 줄 = 여러 행),
    그 아래는 문서와 같은 `## 라벨` + 문단. 앞의 일반 마크다운으로는 큰 제목 · 배지 · 플랫폼 표기를
    표현할 방법이 없어서 머리만 따로 뒀다.
    """
    def paragraphs(lines):
        """빈 줄로 갈린 덩어리를 문단 목록으로. 설명이 길어지면 한 덩어리로
        쏟아내는 대신 문단을 나눌 수 있어야 한다(오너 요청, 2026-09-23).

        문단 안의 원고 줄바꿈은 "\n"으로 남겨 둔다 — 소개 문장만 그 줄을 구절의 끝으로 쓴다."""
        out, cur = [], []
        for line in lines:
            if line.strip():
                cur.append(line.strip())
            elif cur:
                out.append("\n".join(cur))
                cur = []
        if cur:
            out.append("\n".join(cur))
        return out

    meta, items, item, buf = {"TITLE": [], "LEDE": []}, [], None, []
    for line in md_text.splitlines():
        key = line.split(":", 1)[0]
        if line.startswith("## "):
            if item:
                item["paras"] = paragraphs(buf)
            item, buf = {"label": line[3:].strip(), "head": "", "shot": "", "card": ""}, []
            items.append(item)
        elif item is not None and ":" in line and key in ("HEAD", "SHOT", "CARD"):
            item[key.lower()] = line.split(":", 1)[1].strip()
        elif item is not None:
            buf.append(line)
        elif ":" in line and key.isupper():
            value = line.split(":", 1)[1].strip()
            # 여러 줄 = 여러 행. 마디마다 직접 끊는다 — 브라우저에 맡기면 "주변이 아무리 / 고요해도"처럼
            # 구절 한가운데서 갈렸다.
            if key in ("TITLE", "LEDE", "QUOTE", "NOTICE"):
                meta.setdefault(key, []).append(value)
            else:
                meta[key] = value
    if item:
        item["paras"] = paragraphs(buf)
    return meta, items


# App Store 배지 — Apple 공식 배지를 그대로 쓴다(2026-11-05 검토 A6, 오너 결정 ①).
# 그 전에는 잉크 캡슐에 "Download on the App Store"를 직접 적었는데, 배지 문구를 손으로
# 만든 셈이라 Apple 마케팅 가이드라인(공식 아트워크만, 고치거나 번역하지 않는다)에 어긋났고,
# 12px 글자·높이 30px이라 폰에서 누르기도 작았다.
#
# 가이드라인(developer.apple.com/app-store/marketing/guidelines, 2026-11-05 원문 확인):
# - 화면에서 높이 40px 이상, 둘레에 높이의 1/4 이상 빈 자리, 페이지와 같은 언어의 배지.
# - **검은 배지가 기본**이고 흰 배지는 검은 배지가 무거워 보일 때의 대안이다. 그래서 다크에서도
#   검은 배지를 쓴다 — 다크 바탕에서는 흰 배지가 페이지에서 가장 밝은 덩어리가 돼 오히려
#   무거웠고(촬영 비교), 검은 배지의 회색 테두리는 아트워크의 일부라 어두운 바탕에서도 선다.
# - **한 화면(layout)에 배지는 하나.** 그래서 맺음의 받기는 배지가 아니라 글 링크다(build_landing).
# 원본(assets/badges/): https://tools.applemediaservices.com/api/badges/
#   download-on-the-app-store/black/{ko-kr|en-us}
BADGE_HEIGHT = 44
BADGE_ART = {  # 언어 → (높이 40일 때 너비 = SVG viewBox, 배지에 적힌 문구 그대로 = 대체 텍스트)
    "ko": (129.70071, "App Store에서 다운로드 하기"),
    "en": (119.66407, "Download on the App Store"),
    "ja": (108.85157, "App Storeからダウンロード"),
    "zh-Hans": (108.85157, "App Store 下载"),
    "zh-Hant": (108.85157, "App Store 下載"),
    "es": (119.66407, "Descárgalo en el App Store"),
}


def store_badge(lang: str) -> str:
    width, alt = BADGE_ART[lang]
    return (
        f'<a class="store-badge" href="{STORE_URLS[lang]}">'
        f'<img src="{asset_url(f"/assets/badges/app-store-{lang.lower()}-black.svg")}" alt="{alt}" '
        f'width="{round(width * BADGE_HEIGHT / 40)}" height="{BADGE_HEIGHT}" /></a>'
    )


def badge_html(meta: dict, lang: str) -> str:
    """출시 전에는 테두리만 있는 상태 배지(앱의 "상태는 형태로 말한다"), 출시 뒤에는
    Apple 공식 App Store 배지."""
    if LAUNCHED:
        return store_badge(lang)
    return f'<div class="status">{meta.get("BADGE", "")}</div>'


def structured_data_html(page: dict) -> str:
    """사이트 이름 구조화 데이터(2026-11-05 검토 D6). Google은 홈(도메인 루트)의 WebSite
    데이터로 검색 결과에 붙는 사이트 이름을 정한다 — 하위 경로(/en/)는 사이트 이름을 따로
    갖지 못해서 루트에만 둔다. 앱 정보(SoftwareApplication)는 넣지 않는다: 평점이나 리뷰가
    필수 항목이라, 없이 넣으면 Search Console에 오류로 쌓이기만 한다."""
    if page["slug"]:
        return ""
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": "Rapt", "url": f"{SITE}/"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def app_banner_html() -> str:
    """Safari 스마트 앱 배너(출시 교체 지점 ⑦, 2026-10-07 앱 완성도 점검 21). iPhone에서
    랜딩을 열면 맨 위에 앱 설치 줄이 붙어 한 번에 스토어로 간다. 배지 링크와 같은 이유로
    출시 뒤에만 켠다 — 스토어에 없는 앱을 가리키면 배너가 뜨지 않거나 빈 화면으로 간다."""
    if not LAUNCHED:
        return ""
    app_id = APP_STORE_URL.rsplit("/id", 1)[1]
    return f'<meta name="apple-itunes-app" content="app-id={app_id}" />\n'


# 본문 서체 미리 받기 — 나눔명조를 쓰지 않는 말의 페이지는 자기 서체를 받는다(scripts/subset_language_fonts.py).
PRELOAD = {"zh-Hans": "NotoSerifSC-site.woff2", "zh-Hant": "NotoSerifTC-site.woff2", "es": "NotoSerifKR-site.woff2"}


def body_preload(html: str, lang: str) -> str:
    if lang not in PRELOAD:
        return html
    return re.sub(r"/assets/fonts/NanumMyeongjo-Regular-site\.woff2\?v=[0-9a-f]+", asset_url(f"/assets/fonts/{PRELOAD[lang]}"), html)


# 큰 제목의 서체(본명조 SemiBold, scripts/subset_head_font.py) — 첫 화면의 제목이라 같이 미리 받는다. 중국어 · 스페인어는 라벨 파일이 제목도 맡는다.
HEAD_FONT = {"ko": "NotoSerifKR-heads.woff2", "en": "NotoSerifKR-heads.woff2", "ja": "NotoSerifJP-heads.woff2",
             "zh-Hans": "NotoSerifSC-labels.woff2", "zh-Hant": "NotoSerifTC-labels.woff2", "es": "NotoSerifKR-labels.woff2"}


def head_preload(html: str, lang: str) -> str:
    return html.replace("{{HEAD_FONT}}", asset_url(f"/assets/fonts/{HEAD_FONT[lang]}"))


def og_meta(html: str, lang: str) -> str:
    """링크 미리보기 카드와 그 대체 텍스트 · 언어."""
    return (html.replace("{{OG_IMAGE}}", OG_IMAGES[lang])
                .replace("{{OG_IMAGE_ALT}}", OG_ALTS[lang])
                .replace("{{OG_LOCALE}}", OG_LOCALES[lang]))


def paras_html(paras: list) -> str:
    return "".join(f"<p>{inline(p.replace(chr(10), ' '))}</p>" for p in paras)


def phrases_html(paras: list) -> str:
    """원고의 한 줄 = 한 구절. 구절마다 줄을 바꾼다 — 브라우저에 맡기면 구절 한가운데서 갈렸다."""
    return "".join("<p>" + " ".join(f'<span class="phrase">{inline(l)}</span>' for l in p.split("\n")) + "</p>" for p in paras)


def sections_html(meta: dict, items: list) -> dict:
    """절 목록 → 자리마다의 마크업(about · features · cells · finale · closing)."""
    out = {"about": "", "features": [], "cells": [], "finale": ""}
    for item in items:
        label, paras = item["label"], item["paras"]
        if label == meta.get("OPENING"):
            out["about"] = phrases_html(paras)
        elif item["card"]:
            out["finale"] = (f'<section class="finale">\n    <div class="say">{head_html(item["head"])}{paras_html(paras)}</div>\n'
                             f'    {card_html(item["card"])}\n  </section>')
        elif item["shot"]:
            out["features"].append(f'  <section class="feature">\n    <div class="say">{head_html(item["head"])}{paras_html(paras)}</div>\n'
                                   f'    {phone_html(item["shot"])}\n  </section>')
        else:
            out["cells"].append(f'    <div class="cell"><h2>{inline(label)}</h2>{paras_html(paras)}</div>')
    for name, found in (("OPENING", out["about"]), ("CARD", out["finale"])):
        if not found:
            raise SystemExit(f"{name} 절이 원고에 없다")
    # 맺음 인용 — 인용문과 출처를 한 덩어리로 묶는 표준 마크업(figure > blockquote + figcaption)이라 스크린리더가
    # "인용"으로 읽고, 출처가 본문으로 흘러나가지 않는다.
    marks = meta.get("QUOTE_MARKS", "“”")   # 일본어 원고는 「」
    out["closing"] = (f'<figure class="epigraph"><blockquote><p>{marks[0]}{"<br />".join(inline(q) for q in meta["QUOTE"])}{marks[1]}</p></blockquote>'
                      f'<figcaption>— {inline(meta["QUOTE_BY"])}</figcaption></figure>')
    return out


def build_landing(page: dict) -> None:
    md_text = (ROOT / "content" / page["source"]).read_text(encoding="utf-8")
    meta, items = parse_landing(md_text)
    parts = sections_html(meta, items)
    # 중국어 · 일본어는 줄이 바뀌는 자리에 띄어쓰기가 없다.
    gap = "" if page["lang"] in ("ja", "zh-Hans", "zh-Hant") else " "

    out = ROOT / page["slug"] / "index.html" if page["slug"] else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    html = (
        LANDING_TEMPLATE
        .replace("{{TITLE}}", page["title"])
        .replace("{{DESCRIPTION}}", page["description"])
        .replace("{{APP_BANNER}}\n", app_banner_html())
        .replace("{{STRUCTURED_DATA}}\n", structured_data_html(page))
        .replace("{{PATH}}", page["slug"] + "/" if page["slug"] else "")
        .replace("{{LANG}}", page["lang"])
        .replace("{{ALTERNATES}}", alternates_html(""))
        .replace("{{HEADER}}", header_html(page["lang"], page["alt"], wordmark=True))
        .replace("{{FOOTER}}", footer_html(page["lang"]))
        .replace("{{HEADLINE}}", gap.join(f'<span class="phrase">{inline(t)}</span>' for t in meta["TITLE"]))
        .replace("{{LEDE}}", gap.join(f'<span class="phrase">{inline(t)}</span>' for t in meta["LEDE"]))
        .replace("{{ABOUT}}", parts["about"])
        .replace("{{BADGE}}", badge_html(meta, page["lang"]))
        .replace("{{PLATFORMS}}", meta.get("PLATFORMS", ""))
        # 그 언어의 앱이 아직 없을 때의 안내(2026-12-29, 일본어 — 앱보다 웹을 먼저 연다). 없으면 줄째 비운다.
        .replace("    {{NOTICE}}\n", (
            f'    <p class="notice">{"<br />".join(inline(n) for n in meta["NOTICE"])}</p>\n'
            if meta.get("NOTICE") else ""))
        .replace("{{HERO}}", phone_html(meta["HERO_SHOT"], meta["HERO_LABEL"], first=True))
        .replace("{{FEATURES}}", "\n".join(parts["features"]))
        .replace("{{CELLS}}", "\n".join(parts["cells"]))
        .replace("{{FINALE}}", parts["finale"])
        .replace("{{CLOSING}}", parts["closing"])
        # 맺음 인용 아래에 받기 링크를 한 번 더 둔다 — 페이지 끝까지 읽은 사람이 맨 위로
        # 돌아가지 않아도 되게(2026-11-05 검토 A6). 배지는 한 화면에 하나뿐이라(위 BADGE_ART
        # 주석) 여기는 글 링크이고, 문구는 원고의 DOWNLOAD. 출시 전에는 비운다.
        .replace("  {{CLOSING_LINK}}\n", (
            f'  <p class="get"><a href="{STORE_URLS[page["lang"]]}">{meta["DOWNLOAD"]}</a></p>\n'
            if LAUNCHED else ""))
    )
    html = head_preload(body_preload(strip_comments(og_meta(html, page["lang"])), page["lang"]), page["lang"])
    out.write_text(count_opens(html), encoding="utf-8")
    print(f"wrote {out}")


def build_404() -> None:
    """404도 같은 템플릿으로 찍는다 — 손으로 쓰던 동안 푸터가 실제로 드리프트했다
    (사업자 정보가 빠져 있었다). 색인 대상이 아니라 sitemap에는 넣지 않는다."""
    body = f'<h1>{NOT_FOUND["heading"]}</h1>\n' + "\n".join(
        f"<p>{line}</p>" for line in NOT_FOUND["body"])
    page = (
        TEMPLATE
        .replace("{{TITLE}}", f'{NOT_FOUND["title"]} · Rapt')
        .replace("{{DESCRIPTION}}", NOT_FOUND["title"])
        .replace("{{PATH}}", "404.html")
        .replace("{{LANG}}", NOT_FOUND["lang"])
        .replace("{{ALTERNATES}}", "")
        .replace("{{HEADER}}", header_html(NOT_FOUND["lang"], "en", wordmark=True))
        .replace("{{FOOTER}}", footer_html(NOT_FOUND["lang"]))
        .replace("{{BODY}}", body)
    )
    page = head_preload(og_meta(page, NOT_FOUND["lang"]), NOT_FOUND["lang"])
    # 404는 자기 주소가 없다 — canonical 대신 검색 제외(2026-11-05 검토).
    page = page.replace('<link rel="canonical" href="https://rapt.kr/404.html" />',
                        '<meta name="robots" content="noindex" />')
    (ROOT / "404.html").write_text(page, encoding="utf-8")
    print(f"wrote {ROOT / '404.html'}")


def last_modified(path: Path) -> str:
    """sitemap의 lastmod — 파일의 마지막 커밋 날짜, 아직 안 올렸으면 오늘.

    손으로 관리하던 값이라 매번 빠졌다(9/22 변경이 9/18 날짜를 달고 있었다).
    파일 mtime은 clone하면 체크아웃 시각으로 뭉개지니 git을 근거로 삼고,
    아직 커밋 안 된 수정이 있으면 오늘 — 어차피 오늘 커밋해서 배포한다.
    git이 없는 환경(내려받은 zip 등)에서도 죽지 않게 오늘로 떨어뜨린다.
    """
    rel = str(path.relative_to(ROOT))
    try:
        dirty = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", rel], cwd=ROOT
        ).returncode != 0
        if dirty:
            return date.today().isoformat()
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", rel],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip()
        return out or date.today().isoformat()
    except (OSError, subprocess.SubprocessError):
        return date.today().isoformat()


def build_sitemap() -> None:
    """sitemap.xml — DOCS에서 그대로 뽑는다.

    페이지를 더하면 DOCS 한 줄로 끝나고 sitemap은 따라온다. /threads-callback/
    은 OAuth 중계라 noindex이므로 여기 없다(일부러).
    """
    entries = [(ROOT / "content" / p["source"],
                p["slug"] + "/" if p["slug"] else "") for p in LANDINGS]
    entries += [(ROOT / "content" / doc["source"], doc["slug"] + "/") for doc in DOCS]

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        "<!-- scripts/build.py가 생성한다 — 직접 고치지 말 것.",
        "     /threads-callback/ 은 noindex(OAuth 중계)라 일부러 뺀다. -->",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for source, path in entries:
        lines += [
            "  <url>",
            f"    <loc>{SITE}/{path}</loc>",
            f"    <lastmod>{last_modified(source)}</lastmod>",
            "  </url>",
        ]
    lines.append("</urlset>")

    out = ROOT / "sitemap.xml"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out}")


BODY_FONT = ROOT / "assets" / "fonts" / "NanumMyeongjo-Regular-site.woff2"


def check_body_font() -> None:
    """빌드된 페이지의 글자가 본문 서체 서브셋에 다 있는지 본다(2026-11-05). 빠진 글자는
    대체 서체로 떨어져 그 글자만 모양이 튄다. 걸리면 subset_body_font.py → stamp_assets.py →
    build.py 순서로 다시 돌린다."""
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        print("경고: fontTools가 없어 본문 서체 검사를 건너뛴다")
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from subset_body_font import CACHE, site_chars  # 서브셋과 같은 기준으로 글자를 모은다
    covered = set(TTFont(BODY_FONT).getBestCmap())
    missing = {c for c in site_chars() if ord(c) not in covered}
    if CACHE.exists():   # 원본 서체에도 없는 글자(이모지 등)는 어차피 대체 서체가 그린다
        have = set(TTFont(CACHE).getBestCmap())
        missing = {c for c in missing if ord(c) in have}
    else:
        missing = {c for c in missing if c.isascii() or "\uac00" <= c <= "\ud7a3"}
    if missing:
        raise SystemExit("본문 서체 서브셋에 없는 글자: " + " ".join(sorted(missing)) +
                         "\n→ python3 scripts/subset_body_font.py → stamp_assets.py → build.py")


def check_head_font() -> None:
    """큰 제목의 글자가 제목 서체에 다 있는지 — 빠지면 그 글자만 다른 서체의 가짜 굵기로 선다(2026-12-30)."""
    try:
        from fontTools.ttLib import TTFont
    except ImportError:
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from subset_head_font import head_chars
    for lang, font in HEAD_FONT.items():
        have = set(TTFont(ROOT / "assets" / "fonts" / font).getBestCmap())
        missing = sorted(c for c in head_chars("" if lang == "ko" else lang.lower()) if ord(c) not in have)
        if missing:
            raise SystemExit(f"제목 서체({font})에 없는 글자: {' '.join(missing)}\n→ README의 「글을 고친 뒤」 순서대로 서체를 다시 만들 것")


def main() -> None:
    if LAUNCHED and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", LAUNCH_DATE):
        raise SystemExit("LAUNCHED = True면 LAUNCH_DATE도 'YYYY-MM-DD'로 채울 것 — 약관·방침의 시행일이 된다")
    for page in LANDINGS:
        build_landing(page)
    for doc in DOCS:
        build_doc(doc)
    build_404()
    build_sitemap()
    check_body_font()
    check_head_font()


if __name__ == "__main__":
    sys.exit(main())
