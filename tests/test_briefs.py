import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><path d="M0 0L10 10"/></svg>'


class BriefBuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "content/published"
        self.source.mkdir(parents=True)
        self.public = self.root / "public"
        self.kb = self.public / "KnowledgeBase/Programming/index.html"
        self.kb.parent.mkdir(parents=True)
        self.kb.write_text("<main>Knowledge Base fixture</main>")

    def issue(self, slug, markdown, status="published", tags='["Architecture"]', date="2026-04-15"):
        article = self.source / slug / "article.md"
        article.parent.mkdir(exist_ok=True)
        article.write_text(
            f'---\nstatus: {status}\ntitle: Example {slug}\ndate: {date}\n'
            f'summary: A synthetic test article.\ntags: {tags}\n---\n{markdown}\n',
            encoding="utf-8",
        )
        return article

    def diagram(self, source, name, svg=SVG):
        diagram = source.parent / "assets" / name
        diagram.parent.mkdir(exist_ok=True)
        diagram.write_text(svg, encoding="utf-8")
        return diagram

    def build(self, succeeds=True):
        result = self.run_build(succeeds)
        self.assertIn("Knowledge Base fixture", self.kb.read_text())
        return result

    def run_build(self, succeeds=True):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/build-briefs.py"),
             "--source", str(self.source), "--public", str(self.public)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, succeeds, result.stderr)
        return result

    def html(self, relative):
        return (self.public / relative).read_text(encoding="utf-8")

    def test_personal_directory_and_publication_routes(self):
        self.issue("news", "This is the full issue text.")
        self.build()
        home = self.html("index.html")
        self.assertIn('<h1 class="masthead-title">Amy Park</h1>', home)
        self.assertIn('rel="canonical" href="https://amypark.dev/"', home)
        self.assertIn('href="/briefs/news/"', home)
        self.assertNotIn("This is the full issue text.", home)
        self.assertIn("This is the full issue text.", self.html("briefs/index.html"))
        self.assertIn('href="/briefs/archive/"', home)
        self.assertIn('href="/briefs/news/"', self.html("briefs/archive/index.html"))
        self.assertIn('content="0;url=/"', self.html("site-map/index.html"))
        self.assertNotIn("/site-map/", self.html("sitemap.xml"))

    def test_section_mastheads_are_limited_to_landing_pages(self):
        self.issue("latest", "A short article.")
        self.kb.write_text('''<html><head><title>Programming</title></head><body>
          <header class="site-header"></header><div class="shell">
          <main class="content-col">
            <div class="breadcrumbs">Programming</div><h1 class="page-title">Programming Knowledge Base</h1>
            <div class="topic-grid">Topics</div>
          </main></div></body></html>''')
        self.run_build()
        self.run_build()
        for url, image in (("briefs/index.html", "dev-brief"), ("KnowledgeBase/Programming/index.html", "knowledge-base")):
            html = self.html(url)
            self.assertEqual(html.count(f'src="/assets/{image}.webp"'), 1)
            self.assertEqual(html.count("<h1 "), 1)
            self.assertLess(html.index("section-masthead"), html.index('class="shell'))
        self.assertIn('class="topic-grid"', self.kb.read_text())
        self.assertNotIn("section-masthead", self.html("briefs/latest/index.html"))

    def test_ideas_with_images_and_drafts(self):
        folder = self.source.parent / "ideas" / "rain"
        folder.mkdir(parents=True)
        article = folder / "article.md"
        article.write_text("---\nstatus: published\ndate: 2026-04-15\ntitle: Rain & light\n"
                           "summary: The rain fell.\n---\nThe rain fell.\n\n![Rain](assets/rain.svg)\n")
        self.diagram(article, "rain.svg")
        self.build()
        self.assertIn('href="/ideas/"', self.html("index.html"))
        self.assertIn('href="/ideas/rain/"', self.html("ideas/index.html"))
        self.assertIn('Rain &amp; light', self.html("index.html"))
        self.assertIn('https://amypark.dev/ideas/rain/', self.html("sitemap.xml"))
        self.assertNotIn('Rain &amp; light', self.html("briefs/index.html"))
        post = self.html("ideas/rain/index.html")
        self.assertIn('<p>The rain fell.</p>', post)
        self.assertIn('src="/ideas/rain/assets/rain.svg"', post)
        self.assertEqual(self.html("ideas/rain/assets/rain.svg"), SVG)
        article.write_text(article.read_text().replace("status: published", "status: draft"))
        self.build()
        self.assertFalse((self.public / "ideas/rain").exists())
        self.assertNotIn("/ideas/rain/", self.html("sitemap.xml"))

    def test_empty_site_and_unpublished_issues(self):
        self.issue("case-mismatch", "PRIVATE_STATUS_FIXTURE", status="Published")
        unmarked = self.issue("missing-status", "PRIVATE_MISSING_STATUS")
        unmarked.write_text(unmarked.read_text().replace("status: published\n", "", 1))
        self.build()
        self.assertIn("No articles have been published yet.", self.html("briefs/index.html"))
        self.assertIn("Topics appear with the first article.", self.html("briefs/index.html"))
        self.assertFalse((self.public / "briefs/case-mismatch").exists())
        self.assertFalse((self.public / "briefs/missing-status").exists())
        for href in ("/briefs/", "/KnowledgeBase/Programming/"):
            self.assertIn(f'href="{href}"', self.html("index.html"))
        self.assertEqual(ElementTree.parse(self.public / "briefs/feed.xml").findall("./channel/item"), [])

    def test_discovery_files_and_knowledge_base_metadata(self):
        concept = self.kb.parent / "react/topics/index.html"
        concept.parent.mkdir(parents=True)
        body = ('<main><p>General context that should not replace the concept anchor.</p>'
                '<h2 id="concept-anchor">Concept Anchor</h2>'
                '<p>A React component takes <code>props</code> &amp; returns a JSX tree.</p></main>')
        concept.write_text('<head><meta name="description" content="Old description"></head>' + body)
        self.issue("verified", "A published issue.")
        self.issue("draft", "A private draft.", status="draft")
        self.build()

        url = "https://amypark.dev/KnowledgeBase/Programming/react/topics/"
        rendered = concept.read_text()
        self.assertIn(body.removeprefix("<main>").removesuffix("</main>"), rendered)
        self.assertIn(f'rel="canonical" href="{url}"', rendered)
        self.assertIn('content="A React component takes props &amp; returns a JSX tree."', rendered)
        urls = {node.text for node in ElementTree.parse(self.public / "sitemap.xml").findall(".//{*}loc")}
        self.assertIn(url, urls)
        self.assertIn("https://amypark.dev/", urls)
        self.assertIn("https://amypark.dev/resume/", urls)
        self.assertIn("https://amypark.dev/briefs/verified/", urls)
        self.assertNotIn("https://amypark.dev/briefs/draft/", urls)
        self.assertTrue(all(url.startswith("https://amypark.dev/") for url in urls))
        self.assertEqual(self.html("robots.txt"), "User-agent: *\nAllow: /\n\nSitemap: https://amypark.dev/sitemap.xml\n")

    def test_shared_layout_for_every_page_type_and_repeat_exports(self):
        self.issue("layout", "Issue body.")
        folder = self.source.parent / "ideas" / "story"
        folder.mkdir(parents=True)
        (folder / "article.md").write_text(
            "---\nstatus: published\ndate: 2026-04-15\ntitle: Story\nsummary: Prose.\n---\nIdea body.\n"
        )
        topic = self.kb.parent / "example/index.html"
        topic.parent.mkdir()
        topic.write_text('''<title>Topics &amp; concepts</title>
            <header class="stale-nav">Old header</header>
            <aside id="kb-sidebar"><details><summary>Topics</summary></details></aside>
            <main><p>Exported content.</p><aside>A nested note</aside></main>
            <aside class="right-rail"><nav>Contents</nav><script>window.graph = {};</script></aside>
            <footer>Old footer</footer>''')
        self.build()
        first_pass = topic.read_text()
        self.build()
        self.assertEqual(topic.read_text(), first_pass)
        self.assertIn("<title>Topics &amp; concepts</title>", first_pass)
        self.assertIn("<details><summary>Topics</summary></details>", first_pass)
        self.assertIn("<nav>Contents</nav><script>window.graph = {};</script>", first_pass)
        self.assertIn("<aside>A nested note</aside>", first_pass)
        self.assertNotIn("Old header", first_pass)
        self.assertNotIn("Old footer", first_pass)

        pages = list(self.public.rglob("index.html"))
        self.assertIn(self.public / "ideas/story/index.html", pages)
        shared = {}
        for path in pages:
            html = path.read_text()
            with self.subTest(page=path.relative_to(self.public)):
                for marker in ('<header class="site-header">', '<div class="shell', '<main class="content-col" id="main">',
                               '<footer class="site-footer">', 'id="search-trigger"', 'id="theme-toggle"',
                               'id="menu-toggle"', 'src="/assets/site.js'):
                    self.assertEqual(html.count(marker), 1, marker)
                self.assertLess(html.index('class="site-header"'), html.index('class="shell'))
                self.assertLess(html.index("</main>"), html.index('class="site-footer"'))
                for start, end in (('<header class="site-header">', '</header>'),
                                   ('<nav class="mobile-site-nav"', '</nav>'),
                                   ('<footer class="site-footer">', '</footer>')):
                    block = html.split(start, 1)[1].split(end, 1)[0]
                    normalized = block.replace(' aria-current="page"', '').replace(' class="active"', '')
                    normalized = normalized.replace(' active"', '"')
                    self.assertEqual(normalized, shared.setdefault(start, normalized))
                for landmark in ('<nav class="primary-nav"', '<nav class="mobile-site-nav"', '<nav aria-label="Footer"'):
                    links = html.split(landmark, 1)[1].split("</nav>", 1)[0]
                    paths = re.findall(r'href="([^"]+)"', links)
                    self.assertEqual([href for href in paths if href != "/"],
                                     ["/briefs/", "/ideas/", "/KnowledgeBase/Programming/", "/resume/"])
                self.assertNotIn("stale-nav", html)

    def test_resume_in_primary_navigation_across_site(self):
        self.kb.write_text('''<header class="site-header">
      <nav class="primary-nav">
        <a href="/">The Dev Brief</a>
        <a href="/projects">Projects</a>
        <a href="/about">About</a>
        <a href="/resume">Résumé</a>
      </nav>
      <div class="header-actions">
        <button id="theme-toggle" class="theme-btn" type="button">Dark</button>
      </div>
    </header><main>Knowledge Base fixture</main>''')
        topic = self.kb.parent / "example/index.html"
        topic.parent.mkdir()
        topic.write_text(self.kb.read_text().replace('<a href="/resume">Résumé</a>', '')
                         .replace('</button>', '</button><a href="/resume/" class="resume-link">Résumé</a>'))
        self.run_build()
        self.run_build()
        for page in (self.html("index.html"), self.kb.read_text(), topic.read_text(), self.html("resume/index.html"),
                     self.html("ideas/index.html"), self.html("briefs/index.html")):
            header = page.split("</header>", 1)[0]
            primary = header.split('<nav class="primary-nav"', 1)[1].split("</nav>", 1)[0]
            self.assertEqual(header.count('href="/resume/"'), 1)
            self.assertIn('href="/resume/"', primary)
            self.assertLess(primary.index("Knowledge Base"), primary.index("Résumé"))
            self.assertNotIn('href="/resume/"', header.split('<div class="header-actions">', 1)[1])
            self.assertNotIn('href="/projects', page)
            self.assertNotIn('href="/about', page)
        self.assertIn('<main class="content-col" id="main">Knowledge Base fixture</main>', self.kb.read_text())
        self.assertFalse((self.public / "projects/index.html").exists())
        self.assertFalse((self.public / "about/index.html").exists())
        resume = self.html("resume/index.html")
        self.assertIn('<h1 class="page-title">Amy Park</h1>', resume)
        self.assertIn('href="/resume/" class="active" aria-current="page"', resume)
        self.assertIn('class="resume-columns"', resume)
        self.assertIn('<details class="resume-contents">', resume)
        self.assertIn('<summary>On this page</summary>', resume)
        self.assertIn('<strong class="resume-role-company">Vitruvi Software</strong>', resume)
        self.assertEqual(resume.count('<strong class="resume-role-company">Shopify</strong>'), 2)
        self.assertIn('class="resume-role-period">December 2022–April 2024', resume)
        reference = resume.split('<div class="resume-reference" data-resume-group>', 1)[1]
        self.assertLess(reference.index('id="education"'), reference.index('id="competencies"'))
        self.assertIn("standardized templates", resume)
        self.assertNotIn("Workday", resume)
        order = ("professional-experience", "education", "competencies", "professional-summary",
                 "selected-development-and-systems-projects", "awards-and-publications", "languages")
        for attribute, prefix in (("id", ""), ("href", "#")):
            positions = [resume.index(f'{attribute}="{prefix}{anchor}"') for anchor in order]
            self.assertEqual(positions, sorted(positions))
        self.assertIn("Competencies &amp; skills", resume)
        self.assertIn('id="tools"', resume)
        self.assertNotIn("Earlier experience", resume)
        experience = resume.split('id="professional-experience"', 1)[1].split("</section>", 1)[0]
        self.assertEqual(experience.count('<article class="resume-role'), 10)
        photographer = experience.index('<h3>Professional Photographer</h3>')
        self.assertLess(experience.index('<h3>UX and Technical Writer</h3>'), photographer)
        self.assertLess(experience.index('<h3>Technical Writer, Trust and Security</h3>'), photographer)
        self.assertIn('data-editions="side-quests"><h3>Professional Photographer', experience)
        self.assertIn("Built rapport with children of varied ages and abilities", experience[photographer:])
        self.assertIn('>LinkedIn</a>', resume)
        self.assertNotIn('href="mailto:', resume)
        self.assertNotIn('href="tel:', resume)
        self.assertIn('class="resume-controls" hidden', resume)
        self.assertIn('data-topic="all" aria-pressed="true">All</button>', resume)
        self.assertEqual(resume.count('class="resume-topic-count" aria-hidden="true"'), 3)
        self.assertIn('data-edition="chronological"', resume)
        self.assertIn('data-edition="career"', resume)
        self.assertIn('data-edition="passion-projects"', resume)
        self.assertIn('data-edition="side-quests"', resume)
        self.assertLess(resume.index('data-edition="career"'), resume.index('data-edition="chronological"'))
        for rank, title in enumerate(("UX and Technical Writer", "Technical Writer, Trust and Security",
                                      "Technical Support Advisor"), 1):
            self.assertIn(f'data-career-order="{rank}"><h3>{title}</h3>', resume)
        self.assertIn('data-editions="passion-projects side-quests"><h3>Desktop Game Overlay', resume)
        self.assertIn('data-evidence="documentation">English: expert professional proficiency.', resume)
        self.assertIn('src="/assets/resume.js?v=6"', resume)
        self.assertNotIn('/assets/resume.js', self.html("index.html"))

    def test_resume_search_metadata_describes_public_experience(self):
        self.build()
        resume = self.html("resume/index.html")
        self.assertIn("<title>Technical Writing &amp; Systems Development Résumé | Amy Park</title>", resume)
        self.assertIn("technical writing at Shopify and Vitruvi Software", resume)
        markup = resume.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
        page = json.loads(markup)
        self.assertEqual(page["@type"], "ProfilePage")
        self.assertEqual(page["url"], "https://amypark.dev/resume/")
        person = page["mainEntity"]
        self.assertEqual(person["@type"], "Person")
        self.assertEqual(person["name"], "Amy Park")
        self.assertIn("Technical writing", person["knowsAbout"])
        self.assertIn("Systems development", person["knowsAbout"])
        self.assertNotIn("email", person)
        self.assertNotIn("telephone", person)

    def test_brief_homepage_metadata_refers_to_resume_author(self):
        self.issue("launch", "The latest article.")
        self.build()
        home = self.html("briefs/index.html")
        self.assertIn("<title>The Dev Brief: Software &amp; Documentation | Amy Park</title>", home)
        self.assertIn("Read the latest issue or browse the archive.", home)
        blog = json.loads(home.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0])
        self.assertEqual(blog["@type"], "Blog")
        self.assertEqual(blog["url"], "https://amypark.dev/briefs/")
        self.assertEqual(blog["blogPost"]["url"], "https://amypark.dev/briefs/launch/")
        self.assertEqual(blog["author"]["url"], "https://amypark.dev/resume/")

    def test_png_figures_reserve_space_before_lazy_load(self):
        article = self.issue("diagram", "![A labelled diagram](./assets/tiny.png)")
        assets = article.parent / "assets"
        assets.mkdir()
        (assets / "tiny.png").write_bytes(bytes.fromhex(
            "89504e470d0a1a0a0000000d4948445200000001000000010804000000b51c0c02"
            "0000000b4944415478da6364f80f00010501012718e3660000000049454e44ae426082"
        ))
        self.build()
        self.assertIn('loading="lazy" width="1" height="1"', self.html("briefs/index.html"))

    def test_homepage_only_deck_and_jumps_and_linked_margin_note(self):
        paragraph = "A [**key concept**](#margin-note-concept) within the reporting."
        article = self.issue("feature", f"{paragraph}\n\n## The briefing\n\n## The lab\n\n## Read more")
        article.write_text(article.read_text().replace(
            "\n---\n", '\nhomepage_deck: A thesis for the landing page.\n'
            'homepage_jumps: {"the-briefing":"Briefing","the-lab":"Evidence Registry lab","read-more":"Reading desk"}\n'
            'homepage_feature: the-lab\n---\n', 1
        ))
        article.with_name("margin-notes.json").write_text(json.dumps({
            paragraph: {"id": "concept", "text": "An explanation <in plain English>."},
        }))
        self.build()
        home = self.html("briefs/index.html")
        issue = self.html("briefs/feature/index.html")
        self.assertIn('<p class="issue-deck">A thesis for the landing page.</p>', home)
        self.assertIn('<a href="#the-lab">Evidence Registry lab</a>', home)
        self.assertIn('<h2 id="the-lab" class="issue-feature-heading">', home)
        self.assertNotIn('class="issue-jumps"', issue)
        self.assertIn('<p class="issue-deck">A synthetic test article.</p>', issue)
        for view in (home, issue):
            self.assertIn('<a href="#margin-note-concept"><strong>key concept</strong></a>', view)
            self.assertIn('id="margin-note-concept" tabindex="-1" aria-label="Definition"', view)
            self.assertIn('An explanation &lt;in plain English&gt;.', view)

    def test_margin_notes_follow_matching_paragraph_on_only_the_annotated_issue(self):
        article = self.issue("annotated", "An **important** paragraph.\n\nAnother paragraph.", date="2026-04-16")
        self.issue("older", "An older issue.", date="2026-04-15")
        notes = article.with_name("margin-notes.json")
        notes.write_text(json.dumps({"An **important** paragraph.": "The basic idea <explained>."}))
        self.build()

        for output in ("briefs/index.html", "briefs/annotated/index.html"):
            html = self.html(output)
            self.assertIn('<div class="annotated-paragraph"><p>An <strong>important</strong> paragraph.</p>'
                          '<aside class="margin-note" aria-label="Definition">The basic idea &lt;explained&gt;.</aside>',
                          html)
            self.assertIn('src="/assets/margin-notes.js?v=3"', html)
        self.assertNotIn('class="margin-note"', self.html("briefs/older/index.html"))
        self.assertNotIn("margin-notes.js", self.html("briefs/older/index.html"))
        notes.write_text(json.dumps({"A missing paragraph.": "An orphaned note."}))
        self.assertIn("Margin note paragraph does not match", self.build(succeeds=False).stderr)

    def test_archive_and_issues_have_distinct_search_metadata(self):
        newer = self.issue("newer", "New article text.", date="2026-04-16")
        newer.write_text(newer.read_text().replace("summary:", "description: A dedicated search description.\nsummary:", 1))
        self.issue("older", "Old article text.", date="2026-04-15", tags='["Diagrams"]')
        self.build()

        archive = self.html("briefs/archive/index.html")
        tagged = self.html("briefs/tags/diagrams/index.html")
        issue = self.html("briefs/newer/index.html")
        self.assertIn("<title>Past Issues | The Dev Brief</title>", archive)
        self.assertIn("<title>Articles Tagged Diagrams | The Dev Brief</title>", tagged)
        self.assertIn("<title>Example newer | The Dev Brief</title>", issue)
        self.assertIn('content="A dedicated search description."', issue)
        self.assertIn('<p class="issue-deck">A synthetic test article.</p>', issue)

        archive_data, tag_data, post = [
            json.loads(html.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0])
            for html in (archive, tagged, issue)
        ]
        self.assertEqual(archive_data["@type"], "CollectionPage")
        self.assertEqual(archive_data["url"], "https://amypark.dev/briefs/archive/")
        self.assertEqual(archive_data["mainEntity"]["numberOfItems"], 2)
        self.assertEqual([item["name"] for item in archive_data["mainEntity"]["itemListElement"]],
                         ["Example newer", "Example older"])
        self.assertEqual(tag_data["mainEntity"]["numberOfItems"], 1)
        self.assertEqual(post["@type"], "BlogPosting")
        self.assertEqual(post["headline"], "Example newer")
        self.assertEqual(post["url"], "https://amypark.dev/briefs/newer/")
        self.assertEqual(post["description"], "A dedicated search description.")
        self.assertEqual(post["author"]["name"], "Amy Park")
        self.assertEqual(post["keywords"], ["Architecture"])

    def test_publish_then_revert_prunes_article_tags_and_assets(self):
        vision = self.issue("vision", "## An example\n\n![Synthetic diagram](./assets/chart.svg)",
                            tags='["Architecture", "Diagrams"]', date="2026-04-16")
        approved_diagram = self.diagram(vision, "chart.svg")
        self.diagram(vision, "unused.svg")
        self.issue("related", "[Read the example](../vision/article.md#an-example)\n\n"
                            "[Knowledge Base](/KnowledgeBase/Programming/)\n\n<script>escaped</script>")
        draft = self.issue("review", "![Draft](assets/private.svg)", status="draft")
        self.diagram(draft, "private.svg")
        (draft.parent / "raw-export.txt").write_text("PRIVATE_RAW_FIXTURE")
        (self.source / "loose.md").write_text("PRIVATE_LOOSE_FIXTURE")

        self.build()
        view = self.html("briefs/vision/index.html")
        self.assertIn('<figure><img src="/briefs/vision/assets/chart.svg"', view)
        self.assertIn('id="an-example"', view)
        home = self.html("briefs/index.html")
        self.assertIn('<h1 class="page-title">Example vision</h1>', home)
        self.assertNotIn('issue-drawer', home)
        self.assertIn('href="/briefs/archive/"', home)
        self.assertNotIn('issue-drawer', view)
        self.assertIn('src="/briefs/vision/assets/chart.svg"', home)
        self.assertIn('href="https://amypark.dev/briefs/"', home)
        self.assertIn('href="https://amypark.dev/briefs/vision/"', view)
        self.assertIn('href="/briefs/related/"><span>Older issue</span>', home)
        self.assertNotIn("Newer issue", home)
        self.assertIn('href="/briefs/vision/"><span>Newer issue</span>', self.html("briefs/related/index.html"))
        self.assertEqual(home.split('<div class="prose">')[1].split('<footer')[0],
                         view.split('<div class="prose">')[1].split('<footer')[0])
        self.assertEqual((self.public / "briefs/vision/assets/chart.svg").read_bytes(),
                         approved_diagram.read_bytes())
        self.assertIn('href="/briefs/vision/#an-example"', self.html("briefs/related/index.html"))
        self.assertIn("&lt;script&gt;", self.html("briefs/related/index.html"))
        self.assertIn("Example vision", self.html("briefs/tags/diagrams/index.html"))
        self.assertIn("Example vision", self.html("briefs/feed.xml"))
        self.assertFalse((self.public / "briefs/review").exists())
        self.assertFalse(any(self.public.rglob("*.md")))
        for name in ("private.svg", "unused.svg", "raw-export.txt"):
            self.assertFalse(any(self.public.rglob(name)))

        vision.write_text(vision.read_text().replace("status: published", "status: draft", 1))
        self.build()
        related = self.html("briefs/related/index.html")
        self.assertIn("Read the example", related)
        self.assertNotIn('href="/briefs/vision/', related)
        self.assertFalse((self.public / "briefs/vision").exists())
        self.assertFalse((self.public / "briefs/tags/diagrams").exists())
        for output in ("index.html", "briefs/index.html", "briefs/archive/index.html", "briefs/feed.xml",
                       "briefs/tags/architecture/index.html"):
            self.assertNotIn("Example vision", self.html(output))
        self.assertFalse(any(self.public.rglob("chart.svg")))
        self.assertTrue(approved_diagram.is_file())

    def test_rejects_asset_escape_and_active_svg(self):
        draft = self.issue("review", "In review", status="draft")
        secret = self.diagram(draft, "private.svg")
        article = self.issue("article", "![Draft](../review/assets/private.svg)")
        self.assertIn("Images must live", self.build(succeeds=False).stderr)
        article = self.issue("article", "![Draft](assets/example.svg)")
        asset = article.parent / "assets/example.svg"
        asset.parent.mkdir()
        asset.symlink_to(secret)
        self.assertIn("Missing or linked asset", self.build(succeeds=False).stderr)
        asset.unlink()
        self.diagram(article, "example.svg", SVG.replace("<path", '<script/><path'))
        self.assertIn("Unsupported SVG element", self.build(succeeds=False).stderr)
        self.assertFalse((self.public / "briefs").exists())

    def test_legacy_tree_requires_relocation(self):
        draft = self.public / "briefs/raw-export.txt"
        draft.parent.mkdir()
        draft.write_text("Original bytes")
        self.assertIn("Archive any existing public/briefs", self.build(succeeds=False).stderr)
        self.assertEqual(draft.read_text(), "Original bytes")


if __name__ == "__main__":
    unittest.main()
