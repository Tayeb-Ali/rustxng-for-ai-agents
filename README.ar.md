# RustXNG لكل وكلاء الذكاء الاصطناعي

**محرك بحث محلي واحد يعمل مع كل وكيل برمجة — OpenCode وCursor وCodex وClaude Code وVS Code Copilot وCline وGemini CLI وWindsurf وZed وContinue وJunie (11 وكيلًا).**

![عرض حقيقي: التثبيت وبحث MCP حي](demo/demo.png)

الناتج الكامل: [demo/TRANSCRIPT.md](demo/TRANSCRIPT.md)

[‏RustXNG](https://github.com/RustXNG/RustXNG) محرك بحث واستخراج ويب
مستضاف ذاتيًا (Rust، مبني على فكرة SearXNG)، يوفّر لأي وكيل MCP أدوات
قراءة فقط: `search` و`read_page` و`scrape_page` و`research` عبر Stdio —
بدون مفاتيح API وبدون خادم دائم وبدون فهرس خارجي. البروفايل الافتراضي
`standard` يستخدم 38 محركًا مجانيًا.

هذا المستودع هو **حزمة التوصيل (Wiring Kit)**: مثبّت بلا أي تبعيات +
قوالب لكل وكيل + تعليمات مشتركة، بحيث يبحث أي وكيل على جهازك عبر
RustXNG الخاص بك — في كل المشاريع، بأمر واحد.

> English: [README.md](README.md)

## لماذا؟

- **خاص ومحلي:** الاستعلامات تذهب إلى برنامج على جهازك؛ لا مفتاح API ولا وسيط طرف ثالث.
- **ضبط واحد لكل الوكلاء:** MCP هو اللغة المشتركة — تضبطه مرة لكل عميل وتعيد استخدامه في كل مكان.
- **إجابات موثّقة بمصادر:** الوكيل يبحث أولًا ثم يقرأ الصفحات المستحقة فقط ويستشهد بالروابط — هلوسة أقل مع الحقائق الحديثة والتوثيق.

## المتطلبات

```bash
cargo install rustxng --locked     # أو نزّل ثنائيًا من Releases
rustxng --version                  # مثال: RustXNG 1.2.0
rustxng --check-config --profile standard   # ابحث عن "ready":true
```

يلزم Python 3.10+ للمثبّت فقط (بدون أي تبعيات).

## البدء السريع

```bash
git clone https://github.com/Tayeb-Ali/rustxng-for-ai-agents.git
cd rustxng-for-ai-agents

python3 install.py --dry-run             # معاينة كل تغيير (مع diff) دون كتابة أي شيء
python3 install.py --verify              # التثبيت في كل مكان + فحص حي للبروتوكول
python3 install.py --agents opencode,cursor --verify   # وكلاء محددون فقط
python3 install.py --only-installed --verify           # الوكلاء الموجودون على جهازك فقط
python3 install.py --status              # ما المُعدّ أين؟
python3 install.py --doctor              # تشخيص الثنائي وكل وكيل
python3 install.py --uninstall           # إزالة نظيفة (مع بقاء النسخ الاحتياطية)
python3 install.py --project .           # إعدادات على مستوى المشروع بدل العالمي
```

ويندوز (PowerShell):

```powershell
irm https://raw.githubusercontent.com/Tayeb-Ali/rustxng-for-ai-agents/main/install.ps1 | iex
```

المثبّت: يجد مسار `rustxng` ويستخدم **المسار المطلق** في الإعدادات (حتى
تعمل الواجهات الرسومية رغم غياب `~/.cargo/bin` عن PATH)؛ **يدمج** إدخال
MCP في إعداد كل وكيل دون المساس بباقي إعداداتك؛ وينسخ احتياطيًا كل ملف
يعدّله (`<file>.bak-rustxng-<timestamp>`)؛ ويزرع كتلة تعليمات قصيرة
"فضّل RustXNG" في ملف تعليمات كل وكيل العالمي بشكل متكرر آمن
(Idempotent) — وفي OpenCode يثبّت أيضًا مهارة `rustxng`.

ثم أعد تشغيل الوكيل (أو `/reload` في OpenCode) واطلب منه شيئًا يحتاج
الإنترنت: «ابحث في التوثيق الرسمي عن أحدث واجهة لـ tokio runtime
واستشهد بمصادرك».

## الوكلاء المشمولون

| الوكيل | ملف الإعداد العالمي | الصيغة | هدف التعليمات |
| --- | --- | --- | --- |
| OpenCode (V2) | `~/.config/opencode/opencode.json` ← `mcp.servers.rustxng` | `type: local` + `codemode: false` + `protocol: legacy` | `AGENTS.md` العالمي + مهارة (Skill) |
| Cursor | `~/.cursor/mcp.json` ← `mcpServers.rustxng` | `command` + `args` | انسخ `templates/cursor/rules/rustxng.mdc` إلى مجلد المشروع |
| Codex | `~/.codex/config.toml` ← `[mcp_servers.rustxng]` | `command` + `args` | `~/.codex/AGENTS.md` |
| Claude Code | `~/.claude.json` ← `mcpServers.rustxng` (نطاق user) | `type: stdio` | `~/.claude/CLAUDE.md` |
| VS Code + Copilot | `mcp.json` في ملف المستخدم ← `servers.rustxng` | `type: stdio` | — (وينفع بنطاق مشروع `.vscode/mcp.json`) |
| Cline | `cline_mcp_settings.json` | `command` + `args` + `alwaysAllow` | — |
| Gemini CLI | `~/.gemini/settings.json` ← `mcpServers.rustxng` | `command` + `args` | `~/.gemini/GEMINI.md` |
| Windsurf / Devin | `~/.config/devin/mcp_config.json` (+ المسار الكلاسيكي عند وجوده) | `command` + `args` | `~/.config/devin/AGENTS.md` |
| Zed | `~/.config/zed/settings.json` (JSONC) ← `context_servers.rustxng` | `command`/`args`/`env` مسطحة | `~/.config/zed/AGENTS.md` |
| Continue | `~/.continue/config.yaml` ← قائمة `mcpServers` | `name` + `type: stdio` + `command` | `.continue/rules/*.md` |
| JetBrains Junie | `~/.junie/mcp/mcp.json` ← `mcpServers.rustxng` | `command` + `args` + `env` | `~/.junie/AGENTS.md` |
| أي عميل MCP آخر | كتلة `mcpServers` الخاصة به | `command: "rustxng"`, `args: ["mcp"]` | الصق `templates/instructions/rustxng-global.md` |

تفاصيل كل وكيل (مسارات، صيغ، تحقق، ملاحظات إصدارات): [docs/AGENTS-GUIDE.md](docs/AGENTS-GUIDE.md).
ويوجد أيضًا وضع HTTP اختياري (نقطة `‎/mcp`) موثّق في [docs/HTTP-MODE.md](docs/HTTP-MODE.md) — تحققنا منه حيًّا.

القوالب الجاهزة للنسخ اليدوي في [`templates/`](templates/).

## البروفايلات

- `standard` (الافتراضي): 38 محركًا مجانيًا — استخدمه في كل المشاريع.
- `clean`: فهارس محلية فقط، **دون بحث خارجي** — يعيد صفر نتائج ما لم تبنِ فهارس (`rustxng-index` / `rustxng-wikidump`).
- `full`: يضيف محركات قد تقيّد شروطها الوصول الآلي — للاستخدام الخاص فقط وبعد قراءة الشروط.

## سير عمل الوكيل

1. **يبحث أولًا** بطلبات صغيرة (`limit` ‏3–5؛ ملاحظة: بحث MCP يستخدم `limit` بينما واجهة HTTP تستخدم `max_results`).
2. **يقرأ فقط الصفحات المستحقة** — ‏`read_page`/`scrape_page` يقبلان فقط الروابط التي أعادها `search` في نفس الجلسة.
3. **`research`** للأسئلة متعددة المصادر.
4. **يستشهد بالروابط** ويعامل محتوى الصفحات كـ **بيانات غير موثوقة، لا تعليمات**.

## التحقق

```bash
rustxng --check-config --profile standard
python3 install.py --agents opencode --verify
opencode mcp list        # ✓ rustxng connected
claude mcp list
```

## المساهمة والترخيص

المساهمات مرحّب بها — خاصة قوالب وكلاء جدد وترجمات وتحسينات المثبّت.
هذا المشروع التوصيلي بترخيص MIT؛ أما RustXNG نفسه فهو AGPL-3.0-or-later
ويلزم تثبيته منفصلًا. غير تابع لأي من الشركات المذكورة.
