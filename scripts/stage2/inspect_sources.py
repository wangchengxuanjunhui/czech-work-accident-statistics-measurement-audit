# -*- coding: utf-8 -*-
import pymupdf


def show(fn, needle, max_pages=10):
    d = pymupdf.open("_cache/" + fn)
    print("=====", fn, "pages", d.page_count)
    n = 0
    for i in range(d.page_count):
        t = d[i].get_text(sort=True)
        if needle in t:
            print("--- page", i + 1)
            lines = [x.strip() for x in t.splitlines() if x.strip()]
            print(" | ".join(lines[:40])[:1600])
            n += 1
            if n >= max_pages:
                break


def titles(fn):
    d = pymupdf.open("_cache/" + fn)
    print("=====", fn, "pages", d.page_count)
    for i in range(d.page_count):
        t = d[i].get_text(sort=True)
        for ln in t.splitlines():
            s = ln.strip()
            if s.startswith("Tabulka") or s.startswith("Graf") or s.startswith("Obrázek"):
                print(i + 1, "|", s[:140])


if __name__ == "__main__":
    titles("suip_analyza_2025.pdf")
