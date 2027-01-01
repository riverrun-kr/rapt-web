"""화면 모드 고르기(2027-01-02, 오너) — 상단 바 오른쪽 끝의 버튼 하나와 고르는 셋.

앱의 「화면 모드」와 같은 것이다. 낱말은 앱의 `Localizable.xcstrings`와 글자까지 같고, 순서(라이트 → 다크 → 기기 설정)와
아이콘(해 · 달 · 반원 — 지금 고른 것)도 앱을 따른다(`Rapt/RaptPlatformChrome.swift`의 RaptColorSchemePreference).

고른 값은 브라우저의 localStorage(`rapt-mode`)에만 둔다. 기기 설정을 고르면 지운다 — **개인정보처리방침 9항이 이 동작을
그대로 적고 있다.** 저장하는 것을 바꾸면 방침부터 고친다.
"""

# 언어 → (버튼의 이름, 라이트, 다크, 기기 설정)
LABELS = {
    "ko": ("화면 모드", "라이트 모드", "다크 모드", "기기 설정"),
    "en": ("Appearance", "Light", "Dark", "System"),
    "ja": ("外観モード", "ライト", "ダーク", "システムに合わせる"),
    "zh-Hans": ("外观", "浅色", "深色", "跟随系统"),
    "zh-Hant": ("外觀", "淺色", "深色", "跟隨系統"),
    "es": ("Apariencia", "Claro", "Oscuro", "Sistema"),
}

ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">'
    '<g class="sun"><circle cx="8" cy="8" r="3" />'
    '<path d="M8 .9v1.6M8 13.5v1.6M.9 8h1.6M13.5 8h1.6M2.98 2.98l1.13 1.13M11.89 11.89l1.13 1.13M2.98 13.02l1.13-1.13M11.89 4.11l1.13-1.13" /></g>'
    '<path class="moon" d="M13.6 9.9A6.1 6.1 0 0 1 6.1 2.4 6.1 6.1 0 1 0 13.6 9.9Z" />'
    '<g class="half"><circle cx="8" cy="8" r="6.1" /><path class="fill" d="M8 1.9a6.1 6.1 0 0 0 0 12.2Z" /></g>'
    '</svg>'
)


def mode_html(lang: str) -> str:
    name, *options = LABELS[lang]
    buttons = "".join(f'<button type="button" value="{value}" aria-pressed="{"false" if value else "true"}">{label}</button>'
                      for value, label in zip(("light", "dark", ""), options))
    return (f'  <details class="mode"><summary aria-label="{name}" title="{name}">{ICON}</summary>'
            f'<div role="group" aria-label="{name}">{buttons}</div></details>')


# <head>에서 CSS보다 먼저 돈다 — 고른 모드와 다른 색이 한 번 번쩍이지 않게. 색은 site.css의 [data-mode]가 맡고, 여기서는
# media로 갈라 둔 것(앱 화면 <source>, theme-color)을 고른 쪽으로 돌린다. 페이지를 읽는 동안에는 요소가 생기는 대로 돌려
# 다른 쪽 그림이 먼저 보이지 않는다(첫 화면의 한 장은 브라우저가 미리 받아, 기기와 다른 모드를 고른 사람은 두 벌을 받는다).
# 자바스크립트를 끄면 버튼을 감추고 지금까지처럼 기기 설정을 따른다.
HEAD = """<script>
(function () {
  var root = document.documentElement, key = "rapt-mode", mode = read();
  function read() {
    try { var saved = localStorage.getItem(key); } catch (e) {}
    return saved === "light" || saved === "dark" ? saved : "";
  }
  function paint() {
    if (mode) root.setAttribute("data-mode", mode); else root.removeAttribute("data-mode");
    document.querySelectorAll('[media*="prefers-color-scheme"], [data-media]').forEach(function (el) {
      var own = el.getAttribute("data-media") || el.getAttribute("media");
      var now = !mode ? own : own.indexOf(mode) > 0 ? "all" : "not all";
      el.setAttribute("data-media", own);
      if (el.getAttribute("media") !== now) el.setAttribute("media", now);
    });
    document.querySelectorAll(".mode button").forEach(function (b) { b.setAttribute("aria-pressed", b.value === mode); });
  }
  paint();
  var watch = new MutationObserver(paint);
  if (mode) watch.observe(root, { childList: true, subtree: true });
  document.addEventListener("DOMContentLoaded", function () {
    watch.disconnect();
    paint();
    var box = document.querySelector(".mode"), face = box.querySelector("summary");
    box.addEventListener("click", function (e) {
      var pick = e.target.closest("button");
      if (!pick) return;
      mode = pick.value;
      try { if (mode) localStorage.setItem(key, mode); else localStorage.removeItem(key); } catch (e) {}
      paint();
      box.open = false;
      face.focus();
    });
    box.addEventListener("keydown", function (e) { if (e.key === "Escape" && box.open) { box.open = false; face.focus(); } });
    box.addEventListener("focusout", function (e) { if (e.relatedTarget && !box.contains(e.relatedTarget)) box.open = false; });
    document.addEventListener("pointerdown", function (e) { if (!box.contains(e.target)) box.open = false; });
  });
  addEventListener("storage", function (e) { if (e.key === key || e.key === null) { mode = read(); paint(); } });
  addEventListener("pageshow", function (e) { if (e.persisted) { mode = read(); paint(); } });
})();
</script>
<noscript><style>.mode { display: none; }</style></noscript>"""
