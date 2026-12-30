#!/usr/bin/env python3
"""Build the static pages from src/ bodies and shared site chrome.

Usage: python3 tools/build.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
GITHUB = "https://github.com/wei208cheng-ui/Weiterdi-tongxuan-zhenjing"

PAGES = [
    {
        "out": "index.html",
        "src": "index-body.html",
        "title": "通玄真經｜道原・精誠療癒讀本・鄭煒達整理",
        "desc": "《通玄真經》卷一〈道原〉全十章、卷二〈精誠〉連載中：原文、白話、深讀、生活運用、修身養心與健康，並附療癒自然風格圖片提示詞。鄭煒達整理。",
        "base": ".",
        "body_class": "page-home",
        "home_href": "index.html",
        "chapters_href": "#chapters",
        "prompts_href": "#visual",
        "nav": "home",
    },
    {
        "out": "chapters/01-youwu-huncheng.html",
        "src": "chapters/01-body.html",
        "title": "有物混成｜通玄真經・道原 第一章",
        "desc": "〈道原〉第一章：道在天地之前，生成萬物而不佔有。原文、白話、深讀、生活運用、修身養心、健康與療癒風格圖片提示詞。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/02-dazhangfu.html",
        "src": "chapters/02-body.html",
        "title": "大丈夫｜通玄真經・道原 第二章",
        "desc": "〈道原〉第二章：以天為蓋、以地為車，無為是不先物為。原文、白話、深讀、生活運用、修身養心與健康。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/03-xuping-qingjing.html",
        "src": "chapters/03-body.html",
        "title": "虛平清靜｜通玄真經・道原 第三章",
        "desc": "〈道原〉第三章：虛者中無載，平者心無累；五藏寧、思慮平。原文、白話、深讀、生活運用與療癒風格圖片提示詞。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/04-zhenren.html",
        "src": "chapters/04-body.html",
        "title": "真人｜通玄真經・道原 第四章",
        "desc": "〈道原〉第四章：聖人忘乎治人，而在乎自理；真人形神相扶，其寢不夢，覺而無憂。原文、白話、深讀與療癒圖片提示詞。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/05-kongzi-wendao.html",
        "src": "chapters/05-body.html",
        "title": "孔子問道｜通玄真經・道原 第五章",
        "desc": "〈道原〉第五章：正汝形，一汝視，天和將至；形若枯木，心若死灰。原文、白話、深讀與療癒圖片提示詞。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/06-rensheng-erjing.html",
        "src": "chapters/06-body.html",
        "title": "人生而靜｜通玄真經・道原 第六章",
        "desc": "〈道原〉第六章：人生而靜，天之性也；不以人易天，以恬養智，以漠合神。原文、白話、深讀與療癒圖片提示詞。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/07-yiwu-fanji.html",
        "src": "chapters/07-body.html",
        "title": "遺物反己｜通玄真經・道原 第七章",
        "desc": "〈道原〉第七章：水之性欲清，沙石穢之；人之性欲平，嗜欲害之。遺物反己，濁而徐清。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/08-shui-weidao.html",
        "src": "chapters/08-body.html",
        "title": "水為道｜通玄真經・道原 第八章",
        "desc": "〈道原〉第八章：天下莫柔弱於水，水為道也；至柔馳騁至堅，無有入於無間。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/09-rouruo-yijing.html",
        "src": "chapters/09-body.html",
        "title": "柔弱以靜｜通玄真經・道原 第九章",
        "desc": "〈道原〉第九章：得道者志弱而事強，心虛而應當；柔弱者生之幹，堅強者死之徒。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "chapters/10-jixie-zhixin.html",
        "src": "chapters/10-body.html",
        "title": "機械之心｜通玄真經・道原 第十章",
        "desc": "〈道原〉第十章：機械之心藏於中，即純白之不粹；古者民童蒙，鑿井而飲，耕田而食。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "chapters",
    },
    {
        "out": "jingcheng/index.html",
        "src": "jingcheng/index-body.html",
        "title": "精誠｜通玄真經・卷二",
        "desc": "《通玄真經》卷二〈精誠〉：精誠形乎內，而外喻於人心；天致其高，地致其厚。卷二連載中。",
        "base": "..",
        "body_class": "page-home",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "../index.html#visual",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/01-tianzhi-qigao.html",
        "src": "jingcheng/01-body.html",
        "title": "天致其高｜通玄真經・精誠 第一章",
        "desc": "〈精誠〉第一章：天致其高，地致其厚；令雖明不能獨行，必待精誠。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/02-shenming.html",
        "src": "jingcheng/02-body.html",
        "title": "神明｜通玄真經・精誠 第二章",
        "desc": "〈精誠〉第二章：天設日月，列星辰，張四時，調陰陽；此謂神明。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/03-quanxing-baozhen.html",
        "src": "jingcheng/03-body.html",
        "title": "全性保真｜通玄真經・精誠 第三章",
        "desc": "〈精誠〉第三章：全性保真，不虧其身；精誠形乎內，而外喻於人心。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/04-ruojing.html",
        "src": "jingcheng/04-body.html",
        "title": "若鏡｜通玄真經・精誠 第四章",
        "desc": "〈精誠〉第四章：聖人若鏡，不將不迎，應而不藏；假不用能成其用。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/05-huangdi-zhizhi.html",
        "src": "jingcheng/05-body.html",
        "title": "黃帝之治｜通玄真經・精誠 第五章",
        "desc": "〈精誠〉第五章：昔黃帝之治天下；不章其功，不揚其名，智故消滅。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/06-daosan-weide.html",
        "src": "jingcheng/06-body.html",
        "title": "道散為德｜通玄真經・精誠 第六章",
        "desc": "〈精誠〉第六章：道散而為德，德溢而為仁義；仁義立而道德廢矣。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/07-shenyue-yanhua.html",
        "src": "jingcheng/07-body.html",
        "title": "神越言華｜通玄真經・精誠 第七章",
        "desc": "〈精誠〉第七章：神越者言華，德蕩者行偽；聖人內脩道術，而不外飾仁義。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
    {
        "out": "jingcheng/08-shengren-zhiyou.html",
        "src": "jingcheng/08-body.html",
        "title": "聖人之游｜通玄真經・精誠 第八章",
        "desc": "〈精誠〉第八章：游心乎太無，不拘於世，不繫於俗；形繫而神泄，故不免於累。",
        "base": "..",
        "body_class": "page-chapter",
        "home_href": "../index.html",
        "chapters_href": "../index.html#chapters",
        "prompts_href": "#prompts",
        "nav": "jingcheng",
    },
]


def volume2_href(page: dict) -> str:
    if page["out"] == "index.html":
        return "jingcheng/index.html"
    if page["out"].startswith("jingcheng/"):
        return "index.html"
    return "../jingcheng/index.html"


def nav_link(href: str, label: str, *, current: bool = False, extra: str = "") -> str:
    classes = []
    if current:
        classes.append("is-current")
    class_attr = f' class="{" ".join(classes)}"' if classes else ""
    aria = ' aria-current="page"' if current else ""
    extra_attr = f" {extra}" if extra else ""
    return f'<a href="{href}"{class_attr}{aria}{extra_attr}>{label}</a>'


def header(page: dict) -> str:
    home_current = page["nav"] == "home"
    chapters_current = page["nav"] == "chapters"
    volume2_current = page["nav"] == "jingcheng"
    v2_href = volume2_href(page)
    return f"""<a class="skip-link" href="#main">跳到主要內容</a>
<header class="site-header">
  <div class="reading-progress" aria-hidden="true"><span data-reading-progress></span></div>
  <div class="nav-wrap wrap">
    <a class="brand" href="{page['home_href']}">
      <span class="brand-mark" aria-hidden="true">道</span>
      <span class="brand-text">
        <strong>通玄真經</strong>
        <small>道原・精誠</small>
      </span>
    </a>
    <nav class="nav-links" aria-label="主導覽">
      {nav_link(page['home_href'], '首頁', current=home_current)}
      {nav_link(page['chapters_href'], '卷一', current=chapters_current, extra='data-mobile-hide')}
      {nav_link(v2_href, '卷二', current=volume2_current, extra='data-mobile-hide')}
      {nav_link(page['prompts_href'], '圖片提示詞')}
      <a class="nav-github" href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub <span aria-hidden="true">↗</span></a>
    </nav>
  </div>
</header>"""


def footer(page: dict) -> str:
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <span class="brand-mark" aria-hidden="true">道</span>
      <div>
        <strong>通玄真經</strong>
        <p>先把文言讀懂，再把日子過慢。</p>
      </div>
    </div>
    <div class="footer-col">
      <h3>閱讀</h3>
      <div class="footer-links">
        <a href="{page['home_href']}">首頁</a>
        <a href="{page['chapters_href']}">卷一 道原</a>
        <a href="{volume2_href(page)}">卷二 精誠</a>
        <a href="{page['prompts_href']}">圖片提示詞</a>
        <a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub 專案</a>
      </div>
    </div>
    <div class="footer-col footer-meta">
      <p class="author">整理：鄭煒達</p>
      <p>原文：《通玄真經》卷一〈道原〉、卷二〈精誠〉。白話、深讀、生活運用與圖片提示詞為學習整理。</p>
      <p>本站為經典閱讀與生活反思，不構成醫療建議。</p>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© 2026 鄭煒達整理</span>
    <span>願你在每一次呼吸裡，回到自己的源頭。</span>
  </div>
</footer>"""


def page_html(page: dict) -> str:
    body = (SRC / page["src"]).read_text(encoding="utf-8")
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <title>{page['title']}</title>
  <meta name="description" content="{page['desc']}">
  <meta name="author" content="鄭煒達">
  <meta name="theme-color" content="#F7F2E7">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="zh_TW">
  <meta property="og:title" content="{page['title']}">
  <meta property="og:description" content="{page['desc']}">
  <link rel="icon" href="{page['base']}/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{page['base']}/assets/style.css">
  <script src="{page['base']}/assets/app.js" defer></script>
</head>
<body id="top" class="{page['body_class']}">
{header(page)}
{body}
{footer(page)}
</body>
</html>
"""


def main() -> None:
    for page in PAGES:
        source = SRC / page["src"]
        if not source.exists():
            raise SystemExit(f"Missing source: {source}")
        out = ROOT / page["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_html(page), encoding="utf-8")
        print(f"built {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
