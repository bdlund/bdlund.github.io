import re, glob, os, sys, json
ROOT = sys.argv[1]
AM, VOR, PRE = "Accepted manuscript", "Version of record", "Preprint"
# slug -> new label. Only pages whose current label already says accepted manuscript or version of record.
LABELS = {
 "ai-and-academic-integrity": AM, "ai-and-information-seeking": AM, "ai-anxiety-and-fear": AM,
 "ai-ethics-curriculum-in-ischools": AM, "explainable-ai-literacy-scaffolding": AM,
 "bothorship-ai-chatbot-authorship": AM, "diffusion-of-innovations-library-technology": AM,
 "ai-authorship-role-of-the-librarian": VOR, "ai-policy-higher-education": VOR,
 "ai-literacy-power-knowledge": AM, "green-practices-academic-libraries": AM, "pdpl-library-privacy-awareness": AM,
 "pdpl-metric-scale-validation": AM, "student-satisfaction-search-engines-generative-ai": AM, "booktok-public-libraries": AM,
 "quantum-computing-concise-introduction": AM, "blockchain-higher-education-nist": AM,
 "discourses-of-data-literacy": PRE, "socially-accountable-data-science-education-xai": PRE,
 "ai-health-information-seeking-behavior": PRE, "perceptions-fourth-industrial-revolution-ai": PRE,
}
# "About this version" notes rewritten so they agree with the new label (inner HTML after the bold lead-in)
NOTES = {
 "ai-literacy-power-knowledge": "Accepted manuscript of the paper published in the Proceedings of the Ninth AAAI/ACM Conference on AI, Ethics, and Society (AIES 2026). Also available as a preprint: arXiv:2607.27547.",
 "green-practices-academic-libraries": "Accepted manuscript of an article published in Library Management 47(8/9), 97\u2013109 (2026). It may differ from the final published version. Please cite the published article.",
 "pdpl-library-privacy-awareness": "Accepted manuscript of an article published in The Journal of Academic Librarianship, 52(5) (July 2026). It may differ from the published article. Please cite the published article.",
 "pdpl-metric-scale-validation": "This is an Accepted Manuscript of an article published by Taylor &amp; Francis in Behaviour &amp; Information Technology in January 2026 (Volume 45, Issue 13), available at the DOI above.",
 "student-satisfaction-search-engines-generative-ai": "Accepted manuscript of an article published in Reference Services Review on 9 June 2026. The version of record is available at the DOI above.",
 "booktok-public-libraries": "This is an Accepted Manuscript of an article published by Taylor &amp; Francis in Public Library Quarterly on 6 July 2026, available at the DOI above.",
 "quantum-computing-concise-introduction": "Accepted manuscript of an article published in Encyclopedia (MDPI) in 2025. Licensed under a Creative Commons Attribution 4.0 International (CC BY 4.0) license.",
 "blockchain-higher-education-nist": "Accepted manuscript of an article published in the Journal of Cybersecurity Education, Research and Practice, which applies a Creative Commons Attribution 4.0 International (CC BY 4.0) license to its publications. The published version is available at the DOI link.",
}
changed = []
for f in glob.glob(ROOT + "/**/*.html", recursive=True):
    h = open(f, encoding="utf-8").read(); o = h
    # badges on cards that link to a paper page
    def card(m):
        slug = m.group(2)
        return m.group(1) + LABELS.get(slug, m.group(3)) + m.group(4)
    h = re.sub(r'(<a class="card" href="[^"]*?papers/([a-z0-9-]+)\.html"[^>]*><span class="badge">)([^<]*)(</span>)', card, h)
    # badges in topic-page entries: <h3><a href=papers/slug.html>..</a></h3><p class="who">... · <span class="badge">
    def who(m):
        return m.group(1) + LABELS.get(m.group(2), m.group(3)) + m.group(4)
    h = re.sub(r'(<a href="[^"]*?papers/([a-z0-9-]+)\.html">[^<]*</a></h3>\s*<p class="who">[^<]*<span class="badge">)([^<]*)(</span>)', who, h)
    # the badge above the title on a paper page
    if os.path.basename(os.path.dirname(f)) == "papers":
        slug = os.path.basename(f)[:-5]
        if slug in LABELS:
            h = re.sub(r'(<span class="badge">)[^<]*(</span>\s*<h1)', lambda m: m.group(1) + LABELS[slug] + m.group(2), h, count=1)
    if os.path.basename(os.path.dirname(f)) == "papers" and os.path.basename(f)[:-5] in NOTES:
        h = re.sub(r'(<p class="note"><strong>About this version\.</strong> )(.*?)(</p>)', lambda m: m.group(1) + NOTES[os.path.basename(f)[:-5]] + m.group(3), h, count=1, flags=re.S)
    if h != o:
        open(f, "w", encoding="utf-8").write(h); changed.append(os.path.relpath(f, ROOT))
print(len(changed), "files changed")
json.dump(sorted(changed), open("/tmp/w/changed.json", "w"))
