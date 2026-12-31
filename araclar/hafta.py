#!/usr/bin/env python3
"""
2027 Maratonu — Çift-Kök (Public Vitrin + Private Komuta) CLI & OPSEC Denetçisi.
Sıfır harici bağımlılık; Python 3.10+ standart kütüphanesi ile çalışır.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from araclar.plan_data import WEEKS, WeekSpec, get_week_by_code, get_week_for_date

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# Public repoda hiçbir hassas/gerçek kurum bilgisini gömmeden genel yapısal OPSEC kalıpları
FORBIDDEN_OPSEC_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("gov-domain", re.compile(r"\b[a-z0-9.-]+\.gov\.tr\b", re.IGNORECASE)),
    ("abs-home-path", re.compile(r"(?:/Users/|/home/)[A-Za-z0-9._-]+")),
    ("private-key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
)

FORBIDDEN_PUBLIC_FILENAMES = {
    "en-draft.md",
    "en-notes.md",
    "HAYIR-KUTUGU.md",
    "opsec-denylist.txt",
    "guz-finaller-2027.md",
    "bahar-2027-koruma.md",
    "piyasa-analizi-q1.md",
    "cv-taslak-en-tr.md",
    "mulakat-sprinti-q4.md",
}
REQUIRED_POST_FIELDS = ("title", "date", "quarter", "status")
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}


def resolve_private_root(public_root: Path, explicit: Path | None = None) -> Path | None:
    if explicit is not None:
        resolved = explicit.expanduser().resolve()
        if not resolved.is_dir():
            raise FileNotFoundError(f"Belirtilen --private-root dizini bulunamadi: {resolved}")
        return resolved
    candidate = public_root.resolve().parent.parent / "2027-ozel"
    return candidate if candidate.is_dir() else None


def _parse_iso_date(value: str | None) -> dt.date:
    if not value:
        return dt.date.today()
    return dt.date.fromisoformat(value)


def _count_week_tils(public_root: Path, week: WeekSpec) -> int:
    til_root = public_root / "gunluk-til"
    if not til_root.is_dir():
        return 0
    count = 0
    cur = week.start_date
    while cur <= week.end_date:
        f = til_root / cur.strftime("%Y-%m") / f"{cur.isoformat()}.md"
        if f.is_file():
            count += 1
        cur += dt.timedelta(days=1)
    return count


def _next_milestone(target: dt.date) -> str:
    milestones = [
        (dt.date(2027, 1, 12), "Guz Finalleri Baslangici (OS / Otomata)"),
        (dt.date(2027, 1, 19), "Q1 Ana Maraton Baslangici (W03)"),
        (dt.date(2027, 2, 15), "Bahar Donemi Baslangici (W07)"),
        (dt.date(2027, 4, 4), "Q1 Amiral #1 + EX200 v10 Mock Kapanisi (W13)"),
        (dt.date(2027, 4, 10), "Bahar Ara Sinav Haftasi (W14-W15)"),
        (dt.date(2027, 6, 3), "Bahar Finalleri & Mezuniyet (W22-W23)"),
        (dt.date(2027, 7, 4), "Q2 Proxmox VE Amiral #2 Kapanisi (W26)"),
        (dt.date(2027, 10, 3), "Q3 IaC + EX294 Mock Kapanisi (W39)"),
        (dt.date(2027, 12, 31), "2027 Maraton Buyuk Kapanisi (W52)"),
    ]
    for m_date, label in milestones:
        if m_date >= target:
            delta = (m_date - target).days
            return f"{m_date.isoformat()} ({delta} gun kaldi) — {label}"
    return "2027 maratonu tamamlandi (2028 strateji donemi)"


def cmd_status(public_root: Path, private_root: Path | None, target_date: dt.date) -> str:
    week = get_week_for_date(target_date)
    priv_state = "bagli (2027-ozel)" if private_root is not None else "bagli degil (salt public/CI)"
    if week is None:
        return "\n".join([
            f"Tarih: {target_date.isoformat()} (2027 maraton penceresi disinda: 2026-12-30..2027-12-31)",
            f"Private Komuta: {priv_state}",
            f"Sonraki Kilometre Tasi: {_next_milestone(target_date)}",
        ])
    tils = _count_week_tils(public_root, week)
    total_days = (week.end_date - week.start_date).days + 1
    return "\n".join([
        f"2027 Maraton Durumu — {target_date.isoformat()}",
        f"Aktif Hafta : {week.code} ({week.quarter}) | {week.start_date.isoformat()} -> {week.end_date.isoformat()}",
        f"Mod         : {week.mode}",
        f"Baslik      : {week.title}",
        f"Ana Teslimat: {week.deliverable}",
        f"Haftalik TIL: {tils}/{total_days} gun",
        f"Blog Konusu : {week.blog_topic}",
        f"LinkedIn    : {week.linkedin_quota} EN/TR gonderi",
        f"Private     : {priv_state}",
        f"Siradaki    : {_next_milestone(target_date)}",
    ])


def cmd_til(public_root: Path, target_date: dt.date, title: str = "") -> tuple[Path, bool]:
    week = get_week_for_date(target_date)
    week_code = week.code if week else "DIS"
    month_dir = public_root / "gunluk-til" / target_date.strftime("%Y-%m")
    month_dir.mkdir(parents=True, exist_ok=True)
    target_file = month_dir / f"{target_date.isoformat()}.md"
    if target_file.exists():
        return target_file, False
    heading = title.strip() or f"{target_date.isoformat()} Gunluk Teknik Not"
    content = "\n".join([
        f"# TIL {target_date.isoformat()} ({week_code}) — {heading}",
        "",
        "## Bugun Ne Ogrendim / Ne Yaptim?",
        "- ",
        "",
        "## Somut Komut / Kanit",
        "```bash",
        "# bugunku kilit komut veya cikti",
        "```",
        "",
        "## Yarin Ilk Adim",
        "- ",
        "",
    ])
    target_file.write_text(content, encoding="utf-8")
    return target_file, True


def _write_no_clobber(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def cmd_blog(
    public_root: Path,
    private_root: Path | None,
    slug: str,
    target_date: dt.date,
    title_tr: str = "",
) -> dict[str, Path]:
    if not SLUG_RE.match(slug):
        raise ValueError(f"Gecersiz slug '{slug}': yalnizca kucuk harf, rakam ve tire kullanin.")
    week = get_week_for_date(target_date)
    week_code = week.code if week else "W00"
    quarter = week.quarter if week else "Q0"
    dir_name = f"{target_date.isoformat()}-{slug}"
    tr_title = title_tr.strip() or slug.replace("-", " ").title()

    pub_dir = public_root / "icerik" / "blog" / dir_name
    tr_path = pub_dir / "tr.md"
    tr_template = "\n".join([
        "---",
        f"title: {tr_title}",
        f"date: {target_date.isoformat()}",
        f"week: {week_code}",
        f"quarter: {quarter}",
        "tags: linux, infrastructure",
        "summary: Kisa teknik ozet buraya yazilacak.",
        "status: draft",
        "---",
        "",
        f"# {tr_title}",
        "",
        "## Problem ve Baglam",
        "",
        "## Lab Mimarisi ve Uygulama",
        "",
        "## Dogrulama ve Cikarimlar",
        "",
    ])
    _write_no_clobber(tr_path, tr_template)
    created: dict[str, Path] = {"tr": tr_path}

    if private_root is not None:
        priv_dir = private_root / "icerik-taslak" / "blog" / dir_name
        en_draft = priv_dir / "en-draft.md"
        en_notes = priv_dir / "en-notes.md"
        _write_no_clobber(
            en_draft,
            "\n".join([
                "---",
                f"title: {slug.replace('-', ' ').title()}",
                f"date: {target_date.isoformat()}",
                f"week: {week_code}",
                f"quarter: {quarter}",
                "tags: linux, infrastructure",
                "summary: Short technical summary here.",
                "status: draft",
                "---",
                "",
                "<!-- Write your own English translation here before the weekend review session -->",
                "",
            ]),
        )
        _write_no_clobber(
            en_notes,
            "\n".join([
                f"# Technical English Review Notes — {dir_name}",
                "",
                "## Corrections & Better Technical Phrasing",
                "- ",
                "",
                "## Vocabulary / Patterns Learned",
                "- ",
                "",
            ]),
        )
        created["en_draft"] = en_draft
        created["en_notes"] = en_notes
    return created


def _parse_frontmatter_simple(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}, text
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
        return {}, text
    body = "\n".join(lines[end_idx + 1 :])
    return meta, body


def _set_status_published(text: str) -> str:
    meta, body = _parse_frontmatter_simple(text)
    missing = [f for f in ("title", "date", "quarter") if not meta.get(f)]
    if missing:
        raise ValueError(f"Eksik zorunlu frontmatter alanlari: {', '.join(missing)}")
    lines = text.splitlines()
    out_lines: list[str] = ["---"]
    replaced = False
    end_idx = 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
        if lines[i].strip().lower().startswith("status:"):
            out_lines.append("status: published")
            replaced = True
        else:
            out_lines.append(lines[i])
    if not replaced:
        out_lines.append("status: published")
    out_lines.append("---")
    out_lines.extend(lines[end_idx + 1 :])
    return "\n".join(out_lines).rstrip() + "\n"


def cmd_publish_en(
    public_root: Path,
    private_root: Path | None,
    post_dir_name: str,
    source_en: Path | None = None,
    force: bool = False,
) -> Path:
    if (
        not post_dir_name
        or "/" in post_dir_name
        or "\\" in post_dir_name
        or post_dir_name in (".", "..")
        or ".." in post_dir_name
    ):
        raise ValueError(f"Gecersiz yazi klasor adi: {post_dir_name!r}")
    blog_root = (public_root / "icerik" / "blog").resolve()
    post_dir = (blog_root / post_dir_name).resolve()
    if post_dir.parent != blog_root:
        raise ValueError(f"Yazi klasoru blog kokunun disina cikamaz: {post_dir_name!r}")
    tr_path = post_dir / "tr.md"
    if not tr_path.is_file():
        raise FileNotFoundError(f"Public tr.md bulunamadi: {tr_path}")
    en_dest = post_dir / "en.md"
    if en_dest.exists() and not force:
        raise FileExistsError(
            f"Hedef en.md zaten mevcut ({en_dest}); uzerine yazmak icin --force kullanin."
        )

    if source_en is None:
        if private_root is None:
            raise FileNotFoundError("Private komuta klasoru bulunamadi ve --source-en verilmedi.")
        source_en = private_root / "icerik-taslak" / "blog" / post_dir_name / "en-draft.md"
    if not source_en.is_file():
        raise FileNotFoundError(f"Kaynak Ingilizce dosya bulunamadi: {source_en}")

    en_published = _set_status_published(source_en.read_text(encoding="utf-8"))
    tr_published = _set_status_published(tr_path.read_text(encoding="utf-8"))

    en_dest.write_text(en_published, encoding="utf-8")
    tr_path.write_text(tr_published, encoding="utf-8")
    return en_dest


def cmd_feedback(
    public_root: Path,
    private_root: Path | None,
    week_code: str | None,
    target_date: dt.date,
) -> str:
    week = get_week_by_code(week_code) if week_code else get_week_for_date(target_date)
    if week is None:
        raise ValueError(f"Gecerli hafta bulunamadi (week={week_code}, date={target_date.isoformat()}).")
    pub_file = public_root / "haftalar" / week.quarter / f"{week.code}.md"
    priv_file = (
        private_root / "feedback" / week.quarter / f"{week.code}-ozel.md"
        if private_root is not None
        else None
    )
    lines = [
        f"Hafta Sonu Geri Bildirim Oturumu — {week.code} ({week.quarter}: {week.title})",
        f"Public Hafta Dosyasi : {pub_file}",
        f"Private Skor Dosyasi : {priv_file if priv_file else 'bagli degil'}",
        "",
        "5 Maddelik Standart Gundem (45-60 dk):",
        "1. Skor Karti (Yesil / Sari / Kirmizi): Lab, TIL (x/7), Okul Koruma, Blog, LinkedIn",
        "2. Ingilizce Ceviri Duzeltmesi: en-draft.md -> en-notes.md + public en.md",
        "3. Teknik Derinlik Sorgusu: Bu haftanin konusundan 3 canli ariza / mimari senaryo sorusu",
        "4. HAYIR & OPSEC Denetimi: HAYIR-KUTUGU + `python3 araclar/hafta.py check`",
        "5. Gelecek Hafta Kilidi: 3 somut teslimat + `site/build.py` + `git push`",
    ]
    return "\n".join(lines)


def cmd_hayir(
    private_root: Path | None,
    idea: str,
    reason: str,
    target_date: dt.date,
) -> Path:
    if private_root is None:
        raise FileNotFoundError(
            "Private komuta klasoru (2027-ozel) bulunamadi; HAYIR kaydi public repoya yazilmaz."
        )
    log_path = private_root / "HAYIR-KUTUGU.md"
    if not log_path.exists():
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(
            "# 2027 HAYIR Karar Kutugu\n\n"
            "| Tarih | Gelen Fikir / Is | 3 Soruluk Filtre Sonucu | Red Gerekcesi | Park Durumu |\n"
            "| :--- | :--- | :--- | :--- | :--- |\n",
            encoding="utf-8",
        )
    safe_idea = idea.replace("|", "/").strip()
    safe_reason = reason.replace("|", "/").strip()
    row = f"| `{target_date.isoformat()}` | {safe_idea} | Hayir | {safe_reason} | `2028-park` |\n"
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(row)
    return log_path


def _load_private_denylist(
    private_root: Path | None,
) -> tuple[list[tuple[str, re.Pattern[str]]], list[str]]:
    if private_root is None:
        return [], []
    deny_file = private_root / "opsec-denylist.txt"
    if not deny_file.is_file():
        return [], []
    patterns: list[tuple[str, re.Pattern[str]]] = []
    errors: list[str] = []
    for lineno, raw in enumerate(deny_file.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            patterns.append((f"private-denylist({line})", re.compile(line, re.IGNORECASE)))
        except re.error as exc:
            errors.append(f"[denylist-regex-error] opsec-denylist.txt:{lineno}: {exc}")
    return patterns, errors


def _check_git_history_authors(
    public_root: Path,
    patterns: list[tuple[str, re.Pattern[str]]],
) -> list[str]:
    if not (public_root / ".git").exists():
        return []
    proc = subprocess.run(
        ["git", "-C", str(public_root), "log", "--format=%h %ae %ce"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return []
    leaks: list[str] = []
    for line in proc.stdout.splitlines():
        for rule_name, rx in patterns:
            if rx.search(line):
                leaks.append(f"[git-author-leak:{rule_name}] {line}")
    return leaks


def run_opsec_and_integrity_check(
    public_root: Path,
    private_root: Path | None = None,
) -> list[str]:
    priv_patterns, errors = _load_private_denylist(private_root)
    patterns = list(FORBIDDEN_OPSEC_PATTERNS) + priv_patterns
    errors.extend(_check_git_history_authors(public_root, patterns))

    for path in sorted(public_root.rglob("*")):
        rel = path.relative_to(public_root)
        parts = set(rel.parts)
        if parts & SKIP_DIRS or rel.parts[:2] == ("site", "dist"):
            continue
        if path.name == ".DS_Store" or path.name.startswith("._"):
            errors.append(f"[junk-file] {rel.as_posix()}")
            continue
        if path.is_dir():
            continue
        if path.name in FORBIDDEN_PUBLIC_FILENAMES:
            errors.append(f"[private-only-file] {rel.as_posix()}")
            continue
        # Yalnizca scanner'in kendisi ve sentetik negatif test dosyasi haric tutulur
        if rel.as_posix() in ("araclar/hafta.py", "tests/test_hafta_cli.py"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            for rule_name, rx in patterns:
                if rx.search(line):
                    errors.append(f"[{rule_name}] {rel.as_posix()}:{lineno}")

    blog_root = public_root / "icerik" / "blog"
    if blog_root.is_dir():
        for post_dir in sorted(p for p in blog_root.iterdir() if p.is_dir()):
            tr_path = post_dir / "tr.md"
            en_path = post_dir / "en.md"
            if not tr_path.is_file():
                errors.append(f"[blog-missing-tr] {post_dir.relative_to(public_root).as_posix()}/tr.md")
                continue
            tr_meta, _ = _parse_frontmatter_simple(tr_path.read_text(encoding="utf-8"))
            en_meta, _ = _parse_frontmatter_simple(en_path.read_text(encoding="utf-8")) if en_path.is_file() else ({}, "")
            tr_pub = tr_meta.get("status", "").lower() == "published"
            en_pub = en_meta.get("status", "").lower() == "published"
            if tr_pub:
                for field in REQUIRED_POST_FIELDS:
                    if not tr_meta.get(field):
                        errors.append(f"[blog-meta] {tr_path.relative_to(public_root).as_posix()} missing '{field}'")
                if not en_path.is_file():
                    errors.append(f"[blog-missing-en] {post_dir.relative_to(public_root).as_posix()}/en.md")
                else:
                    for field in REQUIRED_POST_FIELDS:
                        if not en_meta.get(field):
                            errors.append(f"[blog-meta] {en_path.relative_to(public_root).as_posix()} missing '{field}'")
                    if not en_pub:
                        errors.append(f"[blog-status-mismatch] {en_path.relative_to(public_root).as_posix()} not published")
            elif en_pub:
                errors.append(f"[blog-status-mismatch] {tr_path.relative_to(public_root).as_posix()} not published while en.md is published")
    return errors


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="2027 Maratonu CLI & OPSEC Denetcisi")
    parser.add_argument("--public-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--private-root", type=Path, default=None)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_status = sub.add_parser("status", help="Aktif hafta ve maraton durumunu goster")
    p_status.add_argument("--date", default=None)

    p_til = sub.add_parser("til", help="Gunluk TIL dosyasi olustur")
    p_til.add_argument("--date", default=None)
    p_til.add_argument("--title", default="")

    p_blog = sub.add_parser("blog", help="Yeni EN/TR blog paketi olustur")
    p_blog.add_argument("slug")
    p_blog.add_argument("--date", default=None)
    p_blog.add_argument("--title-tr", default="")

    p_pub = sub.add_parser("publish-en", help="Onaylanan en.md dosyasini public bloga yayinla")
    p_pub.add_argument("post_dir_name")
    p_pub.add_argument("--source-en", type=Path, default=None)
    p_pub.add_argument("--force", action="store_true", help="Mevcut en.md uzerine yaz")

    p_fb = sub.add_parser("feedback", help="Cmt/Paz geri bildirim gundemini goster")
    p_fb.add_argument("--week", default=None)
    p_fb.add_argument("--date", default=None)

    p_hayir = sub.add_parser("hayir", help="Yeni yan fikri private HAYIR-KUTUGU'ne park et")
    p_hayir.add_argument("idea")
    p_hayir.add_argument("--neden", required=True)
    p_hayir.add_argument("--date", default=None)

    sub.add_parser("check", help="Public repo OPSEC ve butunluk denetimi")

    args = parser.parse_args(list(argv) if argv is not None else None)
    pub = args.public_root.resolve()
    priv = resolve_private_root(pub, args.private_root)

    if args.cmd == "status":
        print(cmd_status(pub, priv, _parse_iso_date(args.date)))
        return 0
    if args.cmd == "til":
        path, created = cmd_til(pub, _parse_iso_date(args.date), args.title)
        print(f"{'Olusturuldu' if created else 'Mevcut (korundu)'}: {path}")
        return 0
    if args.cmd == "blog":
        files = cmd_blog(pub, priv, args.slug, _parse_iso_date(args.date), args.title_tr)
        for k, v in files.items():
            print(f"{k}: {v}")
        return 0
    if args.cmd == "publish-en":
        out = cmd_publish_en(pub, priv, args.post_dir_name, args.source_en, force=args.force)
        print(f"Yayinlandi: {out}")
        return 0
    if args.cmd == "feedback":
        print(cmd_feedback(pub, priv, args.week, _parse_iso_date(args.date)))
        return 0
    if args.cmd == "hayir":
        try:
            log = cmd_hayir(priv, args.idea, args.neden, _parse_iso_date(args.date))
        except FileNotFoundError as exc:
            print(f"HATA: {exc}", file=sys.stderr)
            return 1
        print(f"Park edildi: {log}")
        return 0
    if args.cmd == "check":
        errors = run_opsec_and_integrity_check(pub, private_root=priv)
        if errors:
            print("OPSEC / BUTUNLUK HATALARI:", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            return 1
        print(f"OK — OPSEC ve butunluk denetimi temiz ({'private denylist aktif' if priv else 'salt public kalip'}).")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
