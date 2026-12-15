#!/usr/bin/env python3
"""On-demand discovery of public agent practices. No external writes or model calls."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import fcntl
import gzip
import hashlib
import html
import io
from html.parser import HTMLParser
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import xml.etree.ElementTree as ET

DEFAULT_DIR = Path.home() / "ai-data" / "practice-discovery"
MAX_SIZE = 4 * 1024 * 1024
GITHUB = "https://api.github.com"
SKILLS = "https://skills.sh/api/search?"
HARNESSES = "agent-harnesses"
TRACKED = ("deepseek-ai/deepseek-harness", "vercel-labs/skills",
           "vercel-labs/agent-skills", "vercel-labs/agent-browser")
FEEDS = {
    HARNESSES: ("repo", "harnesses", "https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/harnesses.json"),
    "openai": ("vendor", "links", "https://developers.openai.com/blog", r"/blog/[\w-]+/?"),
    "anthropic": ("vendor", "links", "https://www.anthropic.com/engineering", r"/research/[\w-]+/?"),
    "deepseek": ("vendor", "changelog", "https://api-docs.deepseek.com/updates/"),
    "google": ("vendor", "xml", "https://developers.googleblog.com/feeds/posts/default"),
    "deepmind": ("vendor", "xml", "https://deepmind.google/blog/rss.xml"),
    "microsoft": ("vendor", "xml", "https://www.microsoft.com/en-us/research/feed/"),
    "mistral": ("vendor", "xml", "https://mistral.ai/rss.xml"),
    "vercel": ("vendor", "xml", "https://vercel.com/atom"),
    "addy-osmani": ("personal", "xml", "https://addyosmani.com/feed.xml"),
    "boris-cherny": ("personal", "xml", "https://borischerny.com/feed.xml"),
    "peter-steinberger": ("personal", "xml", "https://steipete.me/rss.xml"),
    "arxiv": ("paper", "xml", "https://export.arxiv.org/api/query?search_query=all%3A%22coding+agents%22&sortBy=submittedDate&sortOrder=descending&max_results=10"),
    "huggingface": ("paper", "papers", "https://huggingface.co/api/daily_papers?limit=15"),
    "hacker-news": ("community", "hn", "https://hn.algolia.com/api/v1/search_by_date?query=coding%20agent&tags=story&hitsPerPage=10"),
    "codex-issues": ("community", "issues", GITHUB + "/repos/openai/codex/issues?state=all&per_page=20"),
}


def sources(today):
    result = dict(FEEDS)
    since = (today - dt.timedelta(days=30)).isoformat()
    query = urlencode({"q": "topic:agent-skills created:>" + since, "sort": "stars", "per_page": 10})
    result["new-repos"] = ("repo", "search", GITHUB + "/search/repositories?" + query)
    for org in ("vercel-labs", "deepseek-ai"):
        result[org] = ("repo", "repos", GITHUB + "/orgs/" + org + "/repos?sort=updated&per_page=10")
    for repo in TRACKED:
        result[repo] = ("repo", "head", GITHUB + "/repos/" + repo + "/commits?per_page=1")
    for repo, slug in (("skills", "find-skills"), ("agent-browser", "agent-browser")):
        manifest = "https://raw.githubusercontent.com/vercel-labs/%s/main/skills/%s/SKILL.md"
        result["manifest-" + slug] = ("skill", "manifest", manifest % (repo, slug),
                                     "vercel-labs/" + repo, slug)
    for name, query, owner in (("skills-eval", "agent evaluation", ""),
                               ("skills-context", "context management", ""),
                               ("skills-vercel", "agent", "vercel-labs")):
        result[name] = ("skill", "skills", SKILLS + urlencode(
            {"q": query, **({"owner": owner} if owner else {})}))
    return result


def compact(text, size=165):
    if not isinstance(text, str):
        raise ValueError("expected text")
    return " ".join(re.sub(r"[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069]", " ", text).split())[:size]


def canonical(url):
    if not isinstance(url, str) or len(url) > 2048 or any(ord(c) < 32 for c in url):
        raise ValueError("invalid link")
    p = urlsplit(url)
    if p.scheme not in ("http", "https") or not p.hostname or p.username or p.password:
        raise ValueError("invalid link")
    host = p.hostname.lower()
    if not re.fullmatch(r"[a-z0-9.-]+", host) or p.port not in (None, 80, 443):
        raise ValueError("invalid host")
    if host in ("www.github.com", "www.skills.sh", "www.arxiv.org"):
        host = host[4:]
    path = p.path.rstrip("/") or "/"
    if host == "github.com" and len(path.split("/")) == 3:
        path = re.sub(r"\.git$", "", path.lower())
    if host == "arxiv.org":
        path = re.sub(r"v\d+$", "", path.replace("/pdf/", "/abs/"))
    if host == "developers.googleblog.com" and path.startswith("/en/"):
        path = path[3:]
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query) if not k.startswith("utm_")
                             and k not in ("ref", "trk", "fbclid", "gclid", "site_locale")))
    scheme = "https" if host in ("arxiv.org", "github.com", "skills.sh") else p.scheme
    fragment = p.fragment if host == "api-docs.deepseek.com" and path == "/updates" else ""
    return urlunsplit((scheme, host, path, query, fragment))


def fingerprint(*fields):
    return hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()


def entry(url, title, version="", author="", project=""):
    title = compact(title)
    if not title:
        raise ValueError("missing title")
    url = canonical(url)
    return dict(url=url, title=title, revision=fingerprint(url, version or title),
                author=compact(author, 90), project=project.lower())


class Links(HTMLParser):
    def __init__(self, base, pattern):
        super().__init__()
        self.base, self.pattern = base, pattern
        self.found = {}
        self.href = ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = urljoin(self.base, dict(attrs).get("href") or "")
            p = urlsplit(href)
            self.href = href if p.hostname == urlsplit(self.base).hostname and re.fullmatch(
                self.pattern, p.path) else ""
            self.words = []

    def handle_data(self, data):
        if self.href:
            self.words.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            link = canonical(self.href)
            self.href = ""
            label = compact(" ".join(self.words))
            if len(label) < 10:
                label = urlsplit(link).path.split("/")[-1].replace("-", " ")
            if link not in self.found or len(label) > len(self.found[link]["title"]):
                self.found[link] = entry(link, label)


def feed_items(raw):
    if b"<!DOCTYPE" in raw.upper():
        raise ValueError("unexpected document type")
    root = ET.fromstring(raw)
    if root.tag.split("}")[-1] not in ("feed", "rss", "RDF"):
        raise ValueError("not a feed")
    if root.tag.endswith("rss") and root.find("{*}channel") is None:
        raise ValueError("missing RSS channel")
    for item in root.findall(".//{*}item") + root.findall(".//{*}entry"):
        def field(name):
            return item.findtext("{*}" + name) or ""
        link = next((el.get("href") or el.text for el in item.findall("{*}link")
                     if el.get("rel", "alternate") == "alternate"), None)
        if not link:
            raise ValueError("missing article link")
        author = item.findtext("{*}author/{*}name") or field("creator")
        version = [field(k) for k in ("title", "updated", "description", "summary", "content", "encoded")]
        yield entry(link.strip(), field("title"), version, author)


def harness_items(data):
    """Keep the two lists distinct. Never follow URLs supplied by a listing."""
    projects, radar = data["projects"], data["radar"]
    if (not isinstance(projects, list) or not isinstance(radar, list) or
            len(projects) != data["meta"]["project_count"] or not projects):
        raise ValueError("incomplete harness catalog")
    items = []
    for group, rows in (("main", projects), ("radar", radar)):
        for row in rows:
            if row.get("archived"):
                continue
            repo = row["github_id"]
            if not re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repo) or repo.split("/")[1] in (".", ".."):
                raise ValueError("invalid GitHub project")
            category = row["category"] if group == "main" else "radar"
            tags = row.get("tags", [])
            if not re.fullmatch(r"[a-z0-9-]+", category) or not isinstance(tags, list):
                raise ValueError("invalid harness metadata")
            items.append(dict(url=canonical("https://github.com/" + repo), category=category,
                              name=compact(row.get("name", repo)), tags=[compact(t) for t in tags],
                              description=compact(row["description" if group == "main" else "desc"], 1200)))
        if group == "main" and not items:
            raise ValueError("empty active catalog")
    return items


def parse(name, spec, raw):
    _, fmt, url = spec[:3]
    if fmt == "manifest":
        repo, slug = spec[3:]
        if not re.search(r"(?m)^name:\s*['\"]?" + re.escape(slug) + r"['\"]?\s*$", raw.decode()):
            raise ValueError("unexpected manifest")
        # Match the skill catalog identity, not the whole upstream repository.
        return [entry("https://skills.sh/" + repo + "/" + slug, slug,
                      hashlib.sha256(raw).hexdigest(), project=repo)]
    if fmt == "changelog":
        entries = []
        pattern = r'<h2\b[^>]*id="(date-\d{4}-\d{2}-\d{2})"[^>]*>.*?</h2>(.*?)(?=<h2|</article>|\Z)'
        for date, block in re.findall(pattern, raw.decode(), re.S):
            plain = compact(html.unescape(re.sub("<[^>]+>", " ", block)).replace("\u200b", ""), MAX_SIZE)
            entries.append(entry(url + "#" + date, date[5:] + " " + plain, plain))
        if not entries:
            raise ValueError("missing update dates")
        return entries
    if fmt == "links":
        parser = Links(url, spec[3])
        parser.feed(raw.decode())
        parser.close()
        if not parser.found:
            raise ValueError("no matching links")
        return list(parser.found.values())
    if fmt == "xml":
        return list(feed_items(raw))
    data = json.loads(raw)
    if fmt == "harnesses":
        return harness_items(data)
    if fmt == "head":
        sha = data[0]["sha"]
        if not re.fullmatch("[a-f0-9]{40}", sha):
            raise ValueError("bad commit")
        return [entry("https://github.com/" + name, name, sha, project=name)]
    if fmt == "search":
        if data.get("incomplete_results"):
            raise ValueError("incomplete search")
        data = data["items"]
    if fmt in ("hn", "skills"):
        data = data["hits" if fmt == "hn" else "skills"]
    if not isinstance(data, list):
        raise ValueError("expected list")
    result = []
    for row in data:
        if fmt in ("repos", "search"):
            repo = row["full_name"]
            if repo.lower() in TRACKED:
                continue  # the dedicated commit endpoint owns its revision
            result.append(entry(row["html_url"], repo + " " + (row.get("description") or ""),
                                row["pushed_at"], project=repo))
        elif fmt == "skills":
            slug = row["id"]
            if not re.fullmatch(r"[\w.-]+(?:/[\w.-]+){1,2}", slug) or any(
                    part in (".", "..") for part in slug.split("/")):
                raise ValueError("unexpected skill ID")
            path = ("site/" if slug.count("/") == 1 else "") + slug
            result.append(entry("https://skills.sh/" + path, row["name"], project=row["source"]))
        elif fmt == "issues":
            if "pull_request" not in row:
                result.append(entry(row["html_url"], row["title"], row["updated_at"]))
        elif fmt == "hn":
            item = entry("https://news.ycombinator.com/item?id=" + row["objectID"], row["title"])
            if row.get("url"):
                item["article"] = canonical(row["url"])
            result.append(item)
        elif fmt == "papers":
            paper = row["paper"]
            result.append(entry("https://arxiv.org/abs/" + paper["id"], paper["title"], paper["summary"]))
        else:
            raise ValueError("unknown source type")
    return result


class SameHost(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old, new = urlsplit(req.full_url), urlsplit(newurl)
        if new.scheme != "https" or re.sub(r"^www\.", "", new.netloc) != re.sub(r"^www\.", "", old.netloc):
            raise ValueError("unexpected redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url):
    request = Request(url, headers={"User-Agent": "AgentPracticeDiscovery/1.0", "Accept-Encoding": "gzip"})
    with build_opener(SameHost()).open(request, timeout=16) as response:
        raw = response.read(MAX_SIZE + 1)
        if len(raw) > MAX_SIZE:
            raise ValueError("response too large")
        if response.headers.get("Content-Encoding") == "gzip":
            with gzip.GzipFile(fileobj=io.BytesIO(raw)) as stream:
                raw = stream.read(MAX_SIZE + 1)
        if len(raw) > MAX_SIZE:
            raise ValueError("decompressed response too large")
        return raw


def collect(name, spec, limit, read=fetch):
    """Only request configured public URLs, never URLs supplied by a response."""
    requests = [spec[2]]
    found = {}
    errors = []
    size = 0
    for url in requests:
        try:
            raw = read(url)
            size += len(raw)
            rows = parse(name, spec, raw)
            if spec[1] == "skills" and url == spec[2] and len(rows) < 10:
                params = dict(parse_qsl(urlsplit(url).query))
                terms = list(dict.fromkeys(params["q"].split()))
                if 2 <= len(terms) <= 6:
                    for omitted in terms:
                        query = " ".join(t for t in terms if t != omitted)
                        requests.append(SKILLS + urlencode({**params, "q": query}))
            for row in rows:
                found.setdefault(row["url"], row)
        except HTTPError as exc:
            errors.append("HTTP %s" % exc.code)
        except (OSError, HTTPException, ValueError, TypeError, LookupError,
                AttributeError, ET.ParseError, EOFError) as exc:
            errors.append(type(exc).__name__)
    state = "ok" if found else "empty"
    if errors:
        state = "partial" if found else "failed"
    # One catalog response contains both complete lists. Sample ordinary feeds only.
    rows = list(found.values())
    if spec[1] != "harnesses":
        rows = rows[:limit]
    return rows, dict(kind=spec[0], status=state, errors=errors, available=len(found),
                      requests=len(requests), bytes=size)


def merge(records, results, catalog, timestamp):
    # A revision belongs to its source. A failed or truncated feed never erases history.
    changes = {"new": 0, "updated": 0, "unchanged": 0}
    seen = set()
    for source in sorted(results):
        rows, _ = results[source]
        for row in rows:
            url = row["url"]
            old = records.get(url)
            if old is None:
                old = records[url] = dict(first=timestamp, revisions={}, kind=catalog[source][0],
                                          review="pending", changed=timestamp)
                changes["new"] += 1
            prev = old["revisions"].get(source)
            if prev and prev != row["revision"] and old.get("changed") != timestamp:
                changes["updated"] += 1
                old.update(review="pending", changed=timestamp)
                old.pop("screened", None)
            old["revisions"][source] = row["revision"]
            if source != HARNESSES or len(old["revisions"]) == 1:
                old.update(title=row["title"], project=row["project"])
            old["last"] = timestamp
            if row["author"]:
                old["author"] = row["author"]
            if row.get("article"):
                old["article"] = row["article"]
            # The ID changes with the evidence so stale acknowledgements cannot
            # suppress a later update. Do not send anything to a linked project.
            old["id"] = fingerprint(url, old["changed"])[:12]
            seen.add(url)
    changes["unchanged"] = len(seen) - changes["updated"] - changes["new"]
    changes["duplicates"] = sum(len(rows) for rows, _ in results.values()) - len(seen)
    return changes


def harness_updates(state, rows):
    """Include the baseline once, even for an existing catalog-only installation."""
    snapshot = state.get("harnesses", {})
    # Preserve short-lived arrivals buffered by older versions of the collector.
    items = {row["url"]: row for row in snapshot.get("waiting", [])}
    items.update(snapshot.get("items", {}))
    items.update((row["url"], row) for row in rows)
    updates = []
    for url, row in items.items():
        group = "radar" if row["category"] == "radar" else "main"
        previous = state["records"].get(url, {}).get("revisions", {}).get(HARNESSES)
        if previous and (group == "radar" or previous == fingerprint(url, group)):
            continue
        title = f'[{row["category"]}] {row["name"]} {row["description"]}'
        updates.append(entry(url, title, group, project=urlsplit(url).path.lstrip("/")))
    return updates


def harness_summary(state):
    snapshot = state["harnesses"]
    radar = sum(row["category"] == "radar" for row in snapshot["items"].values())
    return dict(at=snapshot["at"], main=len(snapshot["items"]) - radar, radar=radar)


def unscreened(row):
    return row["review"] == "pending" and not row.get("screened")


def scan(state, catalog, limit):
    started = time.monotonic()
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="microseconds")
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        futures = {k: pool.submit(collect, k, spec, limit) for k, spec in catalog.items()}
        results = {k: future.result() for k, future in futures.items()}
    if HARNESSES in results:
        rows, info = results[HARNESSES]
        if info["status"] == "ok":
            results[HARNESSES] = harness_updates(state, rows), info
            state["harnesses"] = dict(at=now, items={row["url"]: row for row in rows})
    changes = merge(state["records"], results, catalog, now)
    state["last"] = dict(at=now, seconds=round(time.monotonic() - started, 2),
                         sources={k: dict(info, sampled=len(rows)) for k, (rows, info) in results.items()},
                         counts=changes, limit=limit)


def report(state):
    last = state["last"]
    sources = last["sources"]
    counts = last["counts"]
    pending = sum(row["review"] == "pending" for row in state["records"].values())
    problems = {n: v for n, v in sources.items() if v["errors"]}
    fresh = sum(unscreened(row) for row in state["records"].values())
    print(last["at"], "sources=%d errors=%d pending=%d unscreened=%d" % (len(sources), len(problems), pending, fresh))
    print(" ".join("%s=%s" % (k, v) for k, v in counts.items()))
    if "harnesses" in state:
        print(HARNESSES, " ".join(f"{k}={v}" for k, v in harness_summary(state).items()))
    print("requests=%d decoded_bytes=%d seconds=%.2f" % (
        sum(v["requests"] for v in sources.values()), sum(v["bytes"] for v in sources.values()),
        last["seconds"]))
    for name, info in sorted(sources.items()):
        if info["status"] != "ok":
            print(name, info["status"], ", ".join(info["errors"]))
    return 1 if problems else 0


@contextlib.contextmanager
def locked(directory):
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (directory / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield directory / "state.json"


def save(path, state):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as f:
        try:
            json.dump(state, f, ensure_ascii=False, sort_keys=True, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
            os.replace(f.name, path)
        finally:
            Path(f.name).unlink(missing_ok=True)


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--directory", type=Path, default=DEFAULT_DIR, help="Local state directory")
    sub = cli.add_subparsers(dest="action", required=True)
    run = sub.add_parser("scan", help="Fetch bounded public listings and update local state")
    run.add_argument("--limit", type=int, default=8, help="Maximum per sampled feed (1–50), excludes full harness catalog")
    run.add_argument("--source", action="append", help="Restrict to named source(s), see sources")
    sub.add_parser("sources", help="List configured sources without fetching")
    sub.add_parser("import-catalog", help="Queue missing projects from the local harness snapshot without fetching")
    search = sub.add_parser("catalog", help="Search the local agent harness inventory, including On the radar")
    search.add_argument("--category", help="Category slug or radar for unvetted candidates")
    search.add_argument("--query", default="", help="Case-insensitive text in project, category, tags or description")
    sub.add_parser("status", help="Last run and pending count, without fetching")
    queue = sub.add_parser("queue", help="Local review input, one JSON object per line")
    queue.add_argument("--source")
    view = queue.add_mutually_exclusive_group()
    view.add_argument("--all", action="store_true", help="Include reviewed entries")
    view.add_argument("--unscreened", action="store_true", help="Pending versions still needing weekly screening")
    view.add_argument("--kept", action="store_true", help="Promising pending versions retained after screening")
    queue.add_argument("--changed", action="store_true", help="New or updated on the last scan only")
    mark = sub.add_parser("mark", help="Record a human or agent review of the specified versions")
    mark.add_argument("decision", choices=("reviewed", "skip", "pending"))
    mark.add_argument("ids", nargs="+")
    args = cli.parse_args(argv)
    catalog = sources(dt.datetime.now(dt.timezone.utc).date())
    if args.action == "sources":
        for name, spec in catalog.items():
            print(name, spec[0], spec[2])
        return 0
    with locked(args.directory) as path:
        state = {"version": 1, "records": {}}
        if path.exists():
            state = json.loads(path.read_text())
            if state["version"] != 1 or not isinstance(state["records"], dict) or not state.get("last"):
                raise ValueError("unsupported state")
        elif args.action != "scan":
            raise ValueError("no prior scan")
        if args.action == "scan":
            if not 1 <= args.limit <= 50:
                cli.error("limit must be 1–50")
            if args.source:
                catalog = {name: catalog[name] for name in args.source}
            scan(state, catalog, args.limit)
            save(path, state)
            return report(state)
        if args.action == "status":
            return report(state)
        if args.action == "import-catalog":
            if "harnesses" not in state:
                raise ValueError("no catalog yet, run scan --source " + HARNESSES)
            snapshot = state["harnesses"]
            rows = harness_updates(state, [])
            if rows or "waiting" in snapshot:
                now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="microseconds")
                merge(state["records"], {HARNESSES: (rows, {})}, catalog, now)
                snapshot.pop("waiting", None)
                save(path, state)
            print("catalog entries linked:", len(rows))
            return 0
        if args.action == "catalog":
            if "harnesses" not in state:
                raise ValueError("no catalog yet, run scan --source " + HARNESSES)
            for url, item in sorted(state["harnesses"]["items"].items()):
                if args.category and item["category"] != args.category:
                    continue
                fields = [url, item["name"], item["category"], item["description"], *item["tags"]]
                if args.query.casefold() in " ".join(fields).casefold():
                    print(json.dumps(item, ensure_ascii=False))
            return 0
        records = state["records"]
        if args.action == "mark":
            selected = [r for r in records.values() if r["id"] in args.ids]
            if len(selected) != len(set(args.ids)):
                raise ValueError("unknown, stale or ambiguous review ID")
            for row in selected:
                row["review"] = args.decision
                row.pop("screened", None)
            save(path, state)
            print("recorded", len(selected), args.decision)
        else:
            if args.source and args.source not in catalog:
                cli.error("unknown source")
            for url, row in sorted(records.items()):
                if args.source and args.source not in row["revisions"]:
                    continue
                if args.changed and row["changed"] != state["last"]["at"]:
                    continue
                if args.unscreened and not unscreened(row):
                    continue
                if args.kept and not row.get("screened"):
                    continue
                if args.all or row["review"] == "pending":
                    item = dict(row, url=url)
                    item["sources"] = sorted(item.pop("revisions"))
                    if HARNESSES in item["sources"]:
                        item["harness_category"] = state["harnesses"]["items"].get(url, {}).get("category", "removed")
                    print(json.dumps(item, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, TypeError) as error:
        sys.exit("practice-discovery: " + str(error))
