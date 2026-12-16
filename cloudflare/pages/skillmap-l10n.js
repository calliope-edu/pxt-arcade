// Calliope edition: the skillmap page loads the map (title, description, activities) from
// https://www.makecode.com/api/md/arcade/skillmap/<name>?lang=<lang>, i.e. Microsoft's version,
// which has no Spanish and little French and lacks the edition's changes. Load our own file
// instead: /docs/skillmap/<name>.md?lang=<lang>, which the worker answers from
// l10n/<lang>/skillmap/<name>.md, else docs/skillmap/<name>.md (loaded by prepare.sh).
(function () {
    var RE = /^https?:\/\/(?:www\.)?makecode\.com\/api\/md\/arcade\/(skillmap\/[\w\/-]+?)(?:\.md)?(?:\?(.*))?$/;
    // texts of the skillmap app: Microsoft's plus the missing ones (skillmap-strings/<lang>.json)
    var STRINGS_RE = /^https?:\/\/(?:www\.)?makecode\.com\/api\/translations\?(.*filename=%2Fskillmap-strings\.json.*)$/;
    var STRINGS_LANGS = { de: "de", fr: "fr", es: "es", "es-es": "es", "es-mx": "es-MX" };
    function local(url) {
        var s = typeof url == "string" && STRINGS_RE.exec(url);
        var sl = s && /(?:^|&)lang=([\w-]+)/.exec(s[1]);
        var file = sl && (STRINGS_LANGS[sl[1].toLowerCase()] || STRINGS_LANGS[sl[1].toLowerCase().split("-")[0]]);
        if (file) return "/skillmap-strings/" + file + ".json";
        var m = typeof url == "string" && RE.exec(url);
        if (!m || /(^|\/)\.\.(\/|$)/.test(m[1])) return null;
        var lang = /(?:^|&)lang=([\w-]+)/.exec(m[2] || "");
        return "/docs/" + m[1] + ".md" + (lang ? "?lang=" + lang[1] : "");
    }
    var origFetch = window.fetch;
    if (origFetch) window.fetch = function (input, init) {
        var u = local(typeof input == "string" ? input : input && input.url);
        return origFetch.call(this, u || input, u ? undefined : init);
    };
    var open = XMLHttpRequest.prototype.open;
    XMLHttpRequest.prototype.open = function (method, url) {
        var u = local(url);
        if (u) { var args = Array.prototype.slice.call(arguments); args[1] = u; return open.apply(this, args); }
        return open.apply(this, arguments);
    };
})();
