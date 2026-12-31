#!/usr/bin/env python3
"""
2027 Maratonu — Sıfır-Bağımlılık Minimalist EN/TR Statik Blog Üreteci.
Markdown kaynaklarını (icerik/blog/<slug>/{tr.md,en.md}) ve 53 haftalık yol haritasını
şık, hızlı, erişilebilir, XSS-güvenli statik HTML + RSS çıktısına derler.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import math
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from xml.sax.saxutils import escape as xml_escape

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from araclar.plan_data import WEEKS

SITE_ORIGIN = "https://akgunmustafa.github.io"
GITHUB_REPO_URL = "https://github.com/akgunmustafa/2027"

SAFE_URL_RE = re.compile(r"^(?:https?://|/(?![/\\])|#)", re.IGNORECASE)
HR_RE = re.compile(r"^([-*_])\1{2,}$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
INLINE_TOKEN_RE = re.compile(
    r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))"
)


@dataclass(frozen=True)
class PostLang:
    title: str
    date: str
    week: str
    quarter: str
    tags: tuple[str, ...]
    summary: str
    status: str
    body_md: str
    body_html: str
    reading_minutes: int


@dataclass(frozen=True)
class BlogPost:
    slug: str
    date: str
    week: str
    quarter: str
    tr: PostLang
    en: PostLang


def normalize_base_url(base_url: str) -> str:
    cleaned = base_url.strip()
    if not cleaned or cleaned == "/":
        return ""
    if not cleaned.startswith("/"):
        cleaned = "/" + cleaned
    return cleaned.rstrip("/")


def _url(base: str, path: str) -> str:
    norm_path = path if path.startswith("/") else "/" + path
    return f"{base}{norm_path}"


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    lines = raw.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}, raw
    meta: dict[str, str] = {}
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            meta[k.strip().lower()] = v.strip()
    if end_idx is None:
        return {}, raw
    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body


def _render_inline(text: str) -> str:
    parts: list[str] = []
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            parts.append(html.escape(text[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("`") and tok.endswith("`"):
            parts.append(f"<code>{html.escape(tok[1:-1])}</code>")
        elif tok.startswith("**") and tok.endswith("**"):
            parts.append(f"<strong>{html.escape(tok[2:-2])}</strong>")
        elif tok.startswith("*") and tok.endswith("*"):
            parts.append(f"<em>{html.escape(tok[1:-1])}</em>")
        elif tok.startswith("["):
            close_lbl = tok.find("](")
            label = tok[1:close_lbl]
            href = tok[close_lbl + 2 : -1].strip()
            if SAFE_URL_RE.match(href):
                safe_href = html.escape(href, quote=True)
                ext = ' target="_blank" rel="noopener noreferrer"' if href.startswith("http") else ""
                parts.append(f'<a href="{safe_href}"{ext}>{html.escape(label)}</a>')
            else:
                parts.append(html.escape(label))
        pos = m.end()
    if pos < len(text):
        parts.append(html.escape(text[pos:]))
    return "".join(parts)


def render_markdown(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = html.escape(stripped[3:].strip() or "text")
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            escaped_code = html.escape("\n".join(code_lines))
            out.append(
                f'<div class="code-wrap"><div class="code-bar"><span>{lang}</span>'
                f'<button type="button" class="copy-btn" data-copy>Copy</button></div>'
                f'<pre><code class="lang-{lang}">{escaped_code}</code></pre></div>'
            )
            continue

        # Horizontal rule
        if HR_RE.match(stripped):
            out.append("<hr>")
            i += 1
            continue

        # Headings h1..h6
        h_match = HEADING_RE.match(stripped)
        if h_match:
            lvl = len(h_match.group(1))
            out.append(f"<h{lvl}>{_render_inline(h_match.group(2).strip())}</h{lvl}>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            q_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{_render_inline(' '.join(q_lines))}</p></blockquote>")
            continue

        # Markdown table
        if (
            "|" in stripped
            and i + 1 < n
            and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip())
        ):
            def _split_row(row: str) -> list[str]:
                r = row.strip()
                if r.startswith("|"):
                    r = r[1:]
                if r.endswith("|"):
                    r = r[:-1]
                return [c.strip() for c in r.split("|")]

            headers = _split_row(lines[i])
            i += 2
            body_rows: list[list[str]] = []
            while i < n and "|" in lines[i].strip() and lines[i].strip():
                body_rows.append(_split_row(lines[i]))
                i += 1
            th_html = "".join(f"<th>{_render_inline(h)}</th>" for h in headers)
            tr_html = "".join(
                "<tr>" + "".join(f"<td>{_render_inline(c)}</td>" for c in row) + "</tr>"
                for row in body_rows
            )
            out.append(f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>')
            continue

        # Unordered list
        if re.match(r"^[-*+]\s+", stripped):
            items: list[str] = []
            while i < n and re.match(r"^[-*+]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*+]\s+", "", lines[i].strip()))
                i += 1
            out.append("<ul>" + "".join(f"<li>{_render_inline(it)}</li>" for it in items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join(f"<li>{_render_inline(it)}</li>" for it in items) + "</ol>")
            continue

        # Paragraph
        p_lines: list[str] = []
        while i < n:
            cur = lines[i].strip()
            if (
                not cur
                or cur.startswith("```")
                or cur.startswith(">")
                or HR_RE.match(cur)
                or HEADING_RE.match(cur)
                or re.match(r"^([-*+]|\d+\.)\s+", cur)
            ):
                break
            p_lines.append(cur)
            i += 1
        if not p_lines:
            p_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out)


def _load_lang(path: Path) -> PostLang | None:
    if not path.is_file():
        return None
    meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
    if not meta.get("title") or not meta.get("date") or not meta.get("quarter"):
        return None
    tags = tuple(t.strip() for t in meta.get("tags", "").split(",") if t.strip())
    words = len(body.split())
    mins = max(1, math.ceil(words / 190))
    return PostLang(
        title=meta["title"],
        date=meta["date"],
        week=meta.get("week", "W00"),
        quarter=meta["quarter"].upper(),
        tags=tags,
        summary=meta.get("summary", ""),
        status=meta.get("status", "draft").lower(),
        body_md=body,
        body_html=render_markdown(body),
        reading_minutes=mins,
    )


def load_published_posts(blog_root: Path, include_drafts: bool = False) -> list[BlogPost]:
    if not blog_root.is_dir():
        return []
    posts: list[BlogPost] = []
    for post_dir in sorted(p for p in blog_root.iterdir() if p.is_dir()):
        tr = _load_lang(post_dir / "tr.md")
        en = _load_lang(post_dir / "en.md")
        if tr is None or en is None:
            continue
        if not include_drafts and (tr.status != "published" or en.status != "published"):
            continue
        posts.append(
            BlogPost(
                slug=post_dir.name,
                date=tr.date,
                week=tr.week,
                quarter=tr.quarter,
                tr=tr,
                en=en,
            )
        )
    posts.sort(key=lambda p: (p.date, p.slug), reverse=True)
    return posts


STYLE_CSS = """\
:root {
  --bg: #fafaf9;
  --surface: #ffffff;
  --surface-2: #f4f4f2;
  --ink: #18181b;
  --muted: #52525b;
  --border: #e4e4e7;
  --accent: #0f766e;
  --accent-soft: #ccfbf1;
  --code-bg: #111827;
  --code-ink: #e5e7eb;
  --radius: 10px;
}
[data-theme="dark"] {
  --bg: #0b0f14;
  --surface: #121821;
  --surface-2: #19212c;
  --ink: #e5e7eb;
  --muted: #9ca3af;
  --border: #253041;
  --accent: #2dd4bf;
  --accent-soft: #134e4a;
  --code-bg: #090d12;
  --code-ink: #e5e7eb;
}
* { box-sizing: border-box; }
html { font-size: 16px; scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  line-height: 1.72;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 780px; margin: 0 auto; padding: 0 1.25rem; }
header.site-header {
  position: sticky; top: 0; z-index: 20;
  backdrop-filter: blur(10px);
  background: color-mix(in srgb, var(--bg) 88%, transparent);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 1rem; min-height: 64px;
}
.brand {
  font-weight: 700; letter-spacing: -0.02em; color: var(--ink);
  display: flex; align-items: center; gap: 0.5rem;
}
.brand-dot {
  width: 9px; height: 9px; border-radius: 50%; background: var(--accent); display: inline-block;
}
nav.nav { display: flex; align-items: center; gap: 0.85rem; flex-wrap: wrap; font-size: 0.92rem; }
nav.nav a { color: var(--muted); font-weight: 500; }
nav.nav a.active, nav.nav a:hover { color: var(--ink); text-decoration: none; }
.pill-btn {
  border: 1px solid var(--border); background: var(--surface); color: var(--ink);
  border-radius: 999px; padding: 0.28rem 0.72rem; font-size: 0.82rem; font-weight: 600;
  cursor: pointer; display: inline-flex; align-items: center; gap: 0.35rem;
}
.pill-btn:hover { border-color: var(--accent); color: var(--accent); text-decoration: none; }
main { padding: 2.5rem 0 4rem; }
.hero { padding-bottom: 1.75rem; border-bottom: 1px solid var(--border); margin-bottom: 2rem; }
.hero h1 { font-size: clamp(1.7rem, 3.2vw, 2.2rem); line-height: 1.2; letter-spacing: -0.03em; margin: 0 0 0.75rem; }
.hero p { color: var(--muted); margin: 0; max-width: 64ch; font-size: 1.02rem; }
.filters { display: flex; gap: 0.45rem; flex-wrap: wrap; margin: 0 0 1.5rem; }
.filter-btn {
  border: 1px solid var(--border); background: var(--surface); color: var(--muted);
  border-radius: 999px; padding: 0.25rem 0.75rem; font-size: 0.82rem; font-weight: 600; cursor: pointer;
}
.filter-btn.active { background: var(--accent); border-color: var(--accent); color: #ffffff; }
[data-theme="dark"] .filter-btn.active { color: #052e2b; }
.post-list { display: flex; flex-direction: column; gap: 1rem; }
.post-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 1.25rem 1.4rem; transition: border-color 0.15s ease, transform 0.15s ease;
}
.post-card:hover { border-color: var(--accent); transform: translateY(-1px); }
.meta {
  display: flex; align-items: center; gap: 0.55rem; flex-wrap: wrap;
  font-size: 0.82rem; color: var(--muted); margin-bottom: 0.45rem;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}
.badge {
  background: var(--surface-2); border: 1px solid var(--border); color: var(--ink);
  border-radius: 6px; padding: 0.08rem 0.45rem; font-size: 0.76rem; font-weight: 600;
}
.post-card h2 { margin: 0 0 0.4rem; font-size: 1.22rem; line-height: 1.35; letter-spacing: -0.015em; }
.post-card h2 a { color: var(--ink); }
.post-card h2 a:hover { color: var(--accent); text-decoration: none; }
.post-card p { margin: 0; color: var(--muted); font-size: 0.95rem; }
article.prose h1 { font-size: clamp(1.65rem, 3vw, 2.15rem); line-height: 1.22; letter-spacing: -0.03em; margin: 0.3rem 0 0.9rem; }
article.prose h2 { font-size: 1.35rem; margin: 2rem 0 0.7rem; letter-spacing: -0.02em; }
article.prose h3 { font-size: 1.1rem; margin: 1.5rem 0 0.5rem; }
article.prose p, article.prose ul, article.prose ol { margin: 0 0 1.05rem; }
article.prose li { margin-bottom: 0.35rem; }
article.prose blockquote {
  margin: 1.25rem 0; padding: 0.75rem 1rem; border-left: 3px solid var(--accent);
  background: var(--surface-2); border-radius: 0 var(--radius) var(--radius) 0; color: var(--muted);
}
article.prose blockquote p { margin: 0; }
article.prose code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.88em; background: var(--surface-2); padding: 0.14rem 0.36rem; border-radius: 5px;
}
.code-wrap {
  margin: 1.25rem 0; border-radius: var(--radius); overflow: hidden; border: 1px solid var(--border);
  background: var(--code-bg);
}
.code-bar {
  display: flex; justify-content: space-between; align-items: center;
  padding: 0.4rem 0.85rem; background: rgba(255,255,255,0.04);
  color: #9ca3af; font-size: 0.76rem; font-family: ui-monospace, SFMono-Regular, monospace;
}
.copy-btn {
  background: transparent; border: 1px solid #374151; color: #d1d5db;
  border-radius: 6px; padding: 0.14rem 0.5rem; font-size: 0.72rem; cursor: pointer;
}
.copy-btn:hover { border-color: var(--accent); color: var(--accent); }
.code-wrap pre { margin: 0; padding: 1rem; overflow-x: auto; color: var(--code-ink); line-height: 1.55; }
.code-wrap pre code { background: transparent; padding: 0; font-size: 0.86rem; color: inherit; }
.table-wrap { overflow-x: auto; margin: 1.25rem 0; border: 1px solid var(--border); border-radius: var(--radius); }
table { width: 100%; border-collapse: collapse; font-size: 0.9rem; background: var(--surface); }
th, td { text-align: left; padding: 0.65rem 0.85rem; border-bottom: 1px solid var(--border); vertical-align: top; }
th { background: var(--surface-2); font-weight: 600; }
tr:last-child td { border-bottom: none; }
.quarter-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 2rem; }
.quarter-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.15rem 1.25rem;
}
.quarter-card h3 { margin: 0.35rem 0 0.45rem; font-size: 1.04rem; }
.quarter-card p { margin: 0; color: var(--muted); font-size: 0.9rem; }
footer.site-footer {
  border-top: 1px solid var(--border); padding: 1.75rem 0 2.5rem;
  color: var(--muted); font-size: 0.86rem;
}
.footer-inner { display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap; }
.empty-state {
  padding: 2rem; border: 1px dashed var(--border); border-radius: var(--radius);
  color: var(--muted); text-align: center;
}
"""

APP_JS = """\
(() => {
  const root = document.documentElement;
  const saved = localStorage.getItem("theme-2027");
  if (saved) {
    root.setAttribute("data-theme", saved);
  } else if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
    root.setAttribute("data-theme", "dark");
  }
  const tBtn = document.querySelector("[data-theme-toggle]");
  if (tBtn) {
    tBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("theme-2027", next);
    });
  }
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const code = btn.closest(".code-wrap")?.querySelector("pre code")?.textContent || "";
      navigator.clipboard?.writeText(code).then(() => {
        const orig = btn.textContent;
        btn.textContent = "Copied";
        setTimeout(() => { btn.textContent = orig; }, 1200);
      });
    });
  });
  const filterBtns = document.querySelectorAll("[data-quarter-filter]");
  const cards = document.querySelectorAll("[data-post-quarter]");
  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const q = btn.getAttribute("data-quarter-filter");
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      cards.forEach((c) => {
        c.style.display = (q === "ALL" || c.getAttribute("data-post-quarter") === q) ? "" : "none";
      });
    });
  });
})();
"""


def _layout(
    *,
    lang: str,
    page_title: str,
    description: str,
    base: str,
    active_nav: str,
    alt_url: str,
    content_html: str,
) -> str:
    other_lang = "TR" if lang == "en" else "EN"
    nav_posts = "Journal" if lang == "en" else "Yazılar"
    nav_roadmap = "Roadmap" if lang == "en" else "Yol Haritası"
    theme_lbl = "Theme" if lang == "en" else "Tema"
    footer_note = (
        "Mustafa Akgün · 2027 Systems & Infrastructure Engineering Marathon"
        if lang == "en"
        else "Mustafa Akgün · 2027 Sistem & Altyapı Mühendisliği Maratonu"
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="alternate" hreflang="{other_lang.lower()}" href="{html.escape(alt_url, quote=True)}">
  <link rel="alternate" type="application/rss+xml" title="RSS ({lang.upper()})" href="{_url(base, f'/{lang}/rss.xml')}">
  <link rel="stylesheet" href="{_url(base, '/assets/style.css')}">
</head>
<body>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{_url(base, f'/{lang}/')}"><span class="brand-dot"></span>2027.log</a>
      <nav class="nav">
        <a href="{_url(base, f'/{lang}/')}" class="{'active' if active_nav == 'home' else ''}">{nav_posts}</a>
        <a href="{_url(base, f'/{lang}/roadmap/')}" class="{'active' if active_nav == 'roadmap' else ''}">{nav_roadmap}</a>
        <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a class="pill-btn" href="{html.escape(alt_url, quote=True)}">{other_lang}</a>
        <button type="button" class="pill-btn" data-theme-toggle>{theme_lbl}</button>
      </nav>
    </div>
  </header>
  <main class="wrap">
    {content_html}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-inner">
      <span>{html.escape(footer_note)}</span>
      <span><a href="{_url(base, f'/{lang}/rss.xml')}">RSS</a> · <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener noreferrer">akgunmustafa/2027</a></span>
    </div>
  </footer>
  <script src="{_url(base, '/assets/app.js')}" defer></script>
</body>
</html>
"""


def _render_index(lang: str, posts: list[BlogPost], base: str) -> str:
    if lang == "en":
        hero_h = "2027 Systems & Infrastructure Engineering Log"
        hero_p = (
            "52 weeks of deep Linux administration, enterprise Proxmox VE virtualization, "
            "networking & firewalls, OpenTofu + Ansible automation, and production security — built and documented in public."
        )
        all_lbl = "All"
        empty_msg = "No published bilingual articles yet. First post arrives soon."
        read_suffix = "min read"
    else:
        hero_h = "2027 Sistem & Altyapı Mühendisliği Günlüğü"
        hero_p = (
            "52 hafta boyunca derin Linux yönetimi, kurumsal Proxmox VE sanallaştırma, "
            "ağ & firewall mimarisi, OpenTofu + Ansible otomasyonu ve üretim güvenliği — açıkta inşa ve dokümantasyon."
        )
        all_lbl = "Tümü"
        empty_msg = "Henüz yayınlanmış çift dilli yazı yok. İlk yazı yakında burada."
        read_suffix = "dk okuma"

    cards: list[str] = []
    for p in posts:
        pl = p.en if lang == "en" else p.tr
        href = _url(base, f"/{lang}/posts/{p.slug}/")
        tags_html = "".join(f'<span class="badge">#{html.escape(t)}</span>' for t in pl.tags[:4])
        cards.append(
            f'<article class="post-card" data-post-quarter="{html.escape(p.quarter)}">'
            f'<div class="meta"><span>{html.escape(p.date)}</span><span class="badge">{html.escape(p.quarter)} · {html.escape(p.week)}</span>'
            f'<span>{pl.reading_minutes} {read_suffix}</span>{tags_html}</div>'
            f'<h2><a href="{href}">{html.escape(pl.title)}</a></h2>'
            f'<p>{html.escape(pl.summary)}</p>'
            f"</article>"
        )

    list_html = (
        f'<div class="post-list">{"".join(cards)}</div>'
        if cards
        else f'<div class="empty-state">{html.escape(empty_msg)}</div>'
    )
    filters_html = (
        '<div class="filters">'
        f'<button type="button" class="filter-btn active" data-quarter-filter="ALL">{all_lbl}</button>'
        '<button type="button" class="filter-btn" data-quarter-filter="Q0">Q0</button>'
        '<button type="button" class="filter-btn" data-quarter-filter="Q1">Q1</button>'
        '<button type="button" class="filter-btn" data-quarter-filter="Q2">Q2</button>'
        '<button type="button" class="filter-btn" data-quarter-filter="Q3">Q3</button>'
        '<button type="button" class="filter-btn" data-quarter-filter="Q4">Q4</button>'
        "</div>"
    )
    content = (
        f'<section class="hero"><h1>{html.escape(hero_h)}</h1><p>{html.escape(hero_p)}</p></section>'
        f"{filters_html}{list_html}"
    )
    other = "tr" if lang == "en" else "en"
    return _layout(
        lang=lang,
        page_title=f"2027.log — {hero_h}",
        description=hero_p,
        base=base,
        active_nav="home",
        alt_url=_url(base, f"/{other}/"),
        content_html=content,
    )


def _render_post(lang: str, post: BlogPost, base: str) -> str:
    pl = post.en if lang == "en" else post.tr
    other = "tr" if lang == "en" else "en"
    read_suffix = "min read" if lang == "en" else "dk okuma"
    back_lbl = "← All posts" if lang == "en" else "← Tüm yazılar"
    tags_html = "".join(f'<span class="badge">#{html.escape(t)}</span>' for t in pl.tags)
    content = (
        f'<p><a href="{_url(base, f"/{lang}/")}">{back_lbl}</a></p>'
        f'<article class="prose">'
        f'<div class="meta"><span>{html.escape(pl.date)}</span><span class="badge">{html.escape(pl.quarter)} · {html.escape(pl.week)}</span>'
        f'<span>{pl.reading_minutes} {read_suffix}</span>{tags_html}</div>'
        f"<h1>{html.escape(pl.title)}</h1>"
        f"{pl.body_html}"
        f"</article>"
    )
    return _layout(
        lang=lang,
        page_title=f"{pl.title} — 2027.log",
        description=pl.summary or pl.title,
        base=base,
        active_nav="home",
        alt_url=_url(base, f"/{other}/posts/{post.slug}/"),
        content_html=content,
    )


def _render_roadmap(lang: str, base: str) -> str:
    other = "tr" if lang == "en" else "en"
    if lang == "en":
        title = "2027 53-Week Roadmap & 4 Flagship Labs"
        intro = "One sequential backbone per quarter, backed by exam-grade Linux/Ansible checklists and public infrastructure labs."
        quarters = [
            ("Q1 · W03–W13", "Hardened Linux & Network Break-Fix", "RHEL/Rocky 10 (EX200 v10), SELinux, LVM, nftables/firewalld, VLAN/LACP, tcpdump — 15 Break-Fix scenarios."),
            ("Q2 · W14–W26", "Enterprise Proxmox VE & VMware Migration", "Nested 3-node Proxmox HA, Corosync, ZFS/Ceph, SDN, PBS, OVA/VMDK & ESXi migration + DR failover."),
            ("Q3 · W27–W39", "One-Command Datacenter (IaC & Observability)", "OpenTofu, Packer, Ansible (ansible-navigator/EE, EX294), FreeIPA, Prometheus/Grafana/Loki, CI/CD."),
            ("Q4 · W40–W52", "Isolated Prod Security Showcase & Validation", "Automated CIS hardening, WireGuard → Home SIEM, rebuild-from-zero DR drill, and market validation."),
        ]
        headers = ("Week", "Dates", "Mode", "Focus", "Deliverable")
    else:
        title = "2027 53 Haftalık Yol Haritası & 4 Amiral Lab"
        intro = "Her çeyrekte tek ana omurga, arka planda EX200/EX294 kontrol listeleri ve kamuya açık 4 üretim-seviyesi altyapı projesi."
        quarters = [
            ("Q1 · W03–W13", "Sertleştirilmiş Linux & Ağ Break-Fix Labı", "RHEL/Rocky 10 (EX200 v10), SELinux, LVM, nftables/firewalld, VLAN/LACP, tcpdump — 15 arıza senaryosu."),
            ("Q2 · W14–W26", "Kurumsal Proxmox VE & VMware Göçü", "3-node nested Proxmox HA, Corosync, ZFS/Ceph, SDN, PBS, OVA/VMDK & ESXi göçü + canlı DR."),
            ("Q3 · W27–W39", "Tek Komutla Veri Merkezi (IaC & İzleme)", "OpenTofu, Packer, Ansible (ansible-navigator/EE, EX294), FreeIPA, Prometheus/Grafana/Loki, CI/CD."),
            ("Q4 · W40–W52", "İzole Prod Güvenlik Vitrini & Piyasa Testi", "Otomatik CIS hardening, WireGuard → Ev SIEM, sıfırdan yık-kur DR tatbikatı ve piyasa doğrulaması."),
        ]
        headers = ("Hafta", "Tarih", "Mod", "Başlık", "Somut Çıktı")

    q_cards = "".join(
        f'<div class="quarter-card"><span class="badge">{html.escape(q)}</span>'
        f"<h3>{html.escape(h)}</h3><p>{html.escape(desc)}</p></div>"
        for q, h, desc in quarters
    )
    rows = "".join(
        f"<tr><td><strong>{w.code}</strong></td>"
        f"<td><code>{w.start_date.isoformat()} → {w.end_date.isoformat()}</code></td>"
        f'<td><span class="badge">{html.escape(w.mode)}</span></td>'
        f"<td>{html.escape(w.title)}</td>"
        f"<td>{html.escape(w.deliverable)}</td></tr>"
        for w in WEEKS
    )
    content = (
        f'<section class="hero"><h1>{html.escape(title)}</h1><p>{html.escape(intro)}</p></section>'
        f'<div class="quarter-grid">{q_cards}</div>'
        f'<div class="table-wrap"><table><thead><tr>'
        + "".join(f"<th>{html.escape(h)}</th>" for h in headers)
        + f"</tr></thead><tbody>{rows}</tbody></table></div>"
    )
    return _layout(
        lang=lang,
        page_title=f"{title} — 2027.log",
        description=intro,
        base=base,
        active_nav="roadmap",
        alt_url=_url(base, f"/{other}/roadmap/"),
        content_html=content,
    )


def _render_rss(lang: str, posts: list[BlogPost], base: str) -> str:
    title = "2027.log — Systems & Infrastructure Engineering (EN)" if lang == "en" else "2027.log — Sistem & Altyapı Mühendisliği (TR)"
    desc = "Weekly bilingual engineering notes by Mustafa Akgün." if lang == "en" else "Mustafa Akgün haftalık çift dilli sistem mühendisliği notları."
    site_link = f"{SITE_ORIGIN}{_url(base, f'/{lang}/')}"
    items: list[str] = []
    for p in posts:
        pl = p.en if lang == "en" else p.tr
        link = f"{SITE_ORIGIN}{_url(base, f'/{lang}/posts/{p.slug}/')}"
        items.append(
            "    <item>\n"
            f"      <title>{xml_escape(pl.title)}</title>\n"
            f"      <link>{xml_escape(link)}</link>\n"
            f"      <guid>{xml_escape(link)}</guid>\n"
            f"      <pubDate>{xml_escape(pl.date)}</pubDate>\n"
            f"      <description>{xml_escape(pl.summary or pl.title)}</description>\n"
            "    </item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        f"    <title>{xml_escape(title)}</title>\n"
        f"    <link>{xml_escape(site_link)}</link>\n"
        f"    <description>{xml_escape(desc)}</description>\n"
        f"    <language>{lang}</language>\n"
        + "\n".join(items)
        + ("\n" if items else "")
        + "  </channel>\n"
        "</rss>\n"
    )


def _render_root_redirect(base: str) -> str:
    target_en = _url(base, "/en/")
    target_tr = _url(base, "/tr/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url={html.escape(target_en, quote=True)}">
  <title>2027.log — Redirecting</title>
</head>
<body>
  <p>Select language: <a href="{html.escape(target_en, quote=True)}">English</a> · <a href="{html.escape(target_tr, quote=True)}">Türkçe</a></p>
</body>
</html>
"""


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _validate_out_dir(public_root: Path, out_dir: Path) -> None:
    pub_res = public_root.resolve()
    out_res = out_dir.resolve()
    if out_res == out_res.parent:
        raise ValueError(f"Gecersiz cikti dizini (kok dizin): {out_res}")
    if out_res == pub_res or out_res in pub_res.parents:
        raise ValueError(f"Cikti dizini repo kokunu veya ust dizinini silemez: {out_res}")


def build_site(
    public_root: Path,
    out_dir: Path,
    base_url: str = "",
    include_drafts: bool = False,
) -> dict[str, int]:
    _validate_out_dir(public_root, out_dir)
    base = normalize_base_url(base_url)
    posts = load_published_posts(public_root / "icerik" / "blog", include_drafts=include_drafts)

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    _write(out_dir / ".nojekyll", "")
    _write(out_dir / "index.html", _render_root_redirect(base))
    _write(out_dir / "assets" / "style.css", STYLE_CSS)
    _write(out_dir / "assets" / "app.js", APP_JS)

    pages = 1
    for lang in ("en", "tr"):
        _write(out_dir / lang / "index.html", _render_index(lang, posts, base))
        _write(out_dir / lang / "roadmap" / "index.html", _render_roadmap(lang, base))
        _write(out_dir / lang / "rss.xml", _render_rss(lang, posts, base))
        pages += 2
        for post in posts:
            _write(out_dir / lang / "posts" / post.slug / "index.html", _render_post(lang, post, base))
            pages += 1

    return {"posts": len(posts), "pages": pages}


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="2027 EN/TR Statik Blog Ureteci")
    parser.add_argument("--public-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--out", type=Path, default=REPO_ROOT / "site" / "dist")
    parser.add_argument("--base-url", default="", help="Ornek: /2027 (GitHub Pages proje alt yolu)")
    parser.add_argument("--include-drafts", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)
    stats = build_site(args.public_root.resolve(), args.out.resolve(), args.base_url, args.include_drafts)
    print(f"Built site: posts={stats['posts']} pages={stats['pages']} out={args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
