# Community post drafts (copy-paste ready)

## English (dev.to / Hacker News / Reddit)

**Title:** I wired a self-hosted search engine into 11 AI coding agents at once

Your coding agent keeps answering from cutoff memory — or you pay per-call
for a search API just to ground it. I built a tiny wiring kit around
[RustXNG](https://github.com/RustXNG/RustXNG) (a self-hosted, Rust,
SearXNG-style metasearch engine): one command installs its read-only MCP
server (`search`, `read_page`, `scrape_page`, `research`) into OpenCode,
Cursor, Codex, Claude Code, VS Code Copilot, Cline, Gemini CLI, Windsurf,
Zed, Continue, and Junie — globally, in every project.

No API keys. No daemon to run (agents spawn it over stdio). 38 keyless
engines by default. The installer merges into your existing configs,
backs up everything it touches, and can uninstall cleanly.

```bash
cargo install rustxng --locked
git clone https://github.com/Tayeb-Ali/rustxng-for-ai-agents
cd rustxng-for-ai-agents
python3 install.py --dry-run   # preview first
python3 install.py --verify    # then install + live probe
```

The interesting part wasn't the search — it was each client's config
quirks (VS Code's `servers` vs Cursor's `mcpServers`, Zed's JSONC,
Windsurf's rebrand paths...). Full notes in the repo's per-agent guide.
Feedback and new-agent templates welcome:
https://github.com/Tayeb-Ali/rustxng-for-ai-agents

## العربية (مجتمعات المطورين العرب)

**العنوان:** بحث محلي لوكيلك البرمجي — بلا مفاتيح API وبلا سيرفر دائم

وكيل البرمجة يجيب من ذاكرته القديمة، أو تدفع مقابل كل استعلام بحث
لأدوات خارجية. بنيت حزمة صغيرة حول
[RustXNG](https://github.com/RustXNG/RustXNG) (محرك بحث ذاتي الاستضافة
مكتوب بـ Rust): أمر واحد يثبّت خادم MCP للبحث عند 11 وكيلًا — OpenCode
وCursor وCodex وClaude Code وVS Code Copilot وCline وGemini CLI وWindsurf
وZed وContinue وJunie — عالميًا في كل مشاريعك.

بلا مفاتيح، بلا خادم تعمل عليه بنفسك (الوكيل يشغّله عند الحاجة)، 38
محرك بحث افتراضيًا. المثبّت يدمج مع إعداداتك الحالية، ينسخ احتياطيًا
كل ما يمسّه، ويستطيع الإزالة النظيفة عند الحاجة.

```bash
cargo install rustxng --locked
git clone https://github.com/Tayeb-Ali/rustxng-for-ai-agents
cd rustxng-for-ai-agents
python3 install.py --dry-run
python3 install.py --verify
```

أصعب جزء لم يكن البحث نفسه بل اختلاف صيغ إعدادات كل وكيل — وثّقتها
كلها في دليل الوكلاء داخل المستودع. جرّب وشاركنا رأيك:
https://github.com/Tayeb-Ali/rustxng-for-ai-agents
