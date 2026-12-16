#!/usr/bin/env python3
"""Lists block texts of the Calliope edition that have no translation for a language.

    scripts/calliope-l10n-missing.py <lang> [--json out.json] [--all]

English base: libs/<pkg>/_locales/<pkg>-strings.json (written by the pxt build).
Translations: Microsoft's approved translations (makecode.com/api/translations), the
package's own _locales/<lang>/ and nothing else (the fixes in editor/extension.ts are
printed separately by --json so they can be compared by hand).

A translation whose block parameters are in another order counts as missing
(pxt ignores it). Only what is visible in the toolbox counts: "|block" texts, categories and groups
({id:category}, {id:group}, {id:subcategory}) and enum members with a block text.
--all also lists the rest (jsdoc, parameter help).
"""
import json, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N3_VARIANTS = {"core": "core---nrf52", "mixer": "mixer---nrf52", "screen": "screen---st7735"}
VISIBLE = ("|block", "{id:category}", "{id:group}", "{id:subcategory}", "|param|")


def params(text):
    return re.findall(r"[%$](\w+)", text)


def english(pkg):
    for base in (os.path.join(ROOT, "libs", pkg), os.path.join(ROOT, "node_modules", "pxt-common-packages", "libs", pkg)):
        p = os.path.join(base, "_locales", pkg + "-strings.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f), base
    return None, None


def microsoft(lang, pkg):
    url = "https://makecode.com/api/translations?" + urllib.parse.urlencode(
        {"lang": lang, "filename": "arcade/%s-strings.json" % pkg, "approved": "true"})
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            d = json.load(r)
            return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    lang = args[0]
    show_all = "--all" in sys.argv
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    with open(os.path.join(ROOT, "built", "target.json"), encoding="utf-8") as f:
        pkgs = [p for p in json.load(f)["bundledpkgs"] if "---" not in p]
    result, total, missing_n = {}, 0, 0
    for pkg in sorted(pkgs):
        en, base = english(pkg)
        if not en:
            continue
        keys = [k for k in en if show_all or any(v in k for v in VISIBLE) and "|param|" not in k]
        if not keys:
            continue
        # the editor loads the cloud texts of the Calliope mini's variant ("mixer---nrf52")
        have = dict(microsoft(lang, N3_VARIANTS.get(pkg, pkg)))
        for code in (lang, lang.split("-")[0]):
            p = os.path.join(base, "_locales", code, pkg + "-strings.json")
            if os.path.exists(p):
                with open(p, encoding="utf-8") as f:
                    have.update(json.load(f))
        # pxt drops a translated block whose parameters are in another order ("block has
        # non matching arguments") and shows the English text: count those as missing too
        miss = {k: en[k] for k in keys if not have.get(k)
                or ("|block" in k and params(have[k]) != params(en[k]))
                or (have[k] == en[k] and re.search(r"[a-z]{3}", re.sub(r"[%$]\w+", "", en[k])))}
        total += len(keys)
        missing_n += len(miss)
        if miss:
            result[pkg] = miss
            print("%-24s %4d von %4d fehlen" % (pkg, len(miss), len(keys)))
    print("zusammen: %d von %d Texten fehlen" % (missing_n, total))
    if out:
        with open(out, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
