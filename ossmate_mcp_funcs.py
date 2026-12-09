"""مولّد تلقائياً — مكتبة ossmate_mcp لـ APL.

مكتبة ossmate_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ossmate_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSSMATE_MCP_FUNCS = {
    "وسمات_مكب_تولس_تشانجيلوج_ريجيستير": "ossmate_mcp.tools.changelog.register",
    "وسمات_مكب_تولس_جيثوب_ريجيستير": "ossmate_mcp.tools.github.register",
    "وسمات_مكب_تولس_ديبس_ريجيستير": "ossmate_mcp.tools.deps.register",
    "وسمات_مكب_تولس_ريبو_ريجيستير": "ossmate_mcp.tools.repo.register",
    "وسمات_مكب_ريساورسيس_تيمبلاتيس_ريجيستير": "ossmate_mcp.resources.templates.register",
    "وسمات_مكب_سيرفير_مين": "ossmate_mcp.server.main",
}

OSSMATE_MCP_CONSTS = {
    "وسمات_مكب_تولس_ديبس_OSV_BATCH_URL": "ossmate_mcp.tools.deps.OSV_BATCH_URL",
    "وسمات_مكب_تولس_ديبس_OSV_QUERY_URL": "ossmate_mcp.tools.deps.OSV_QUERY_URL",
    "وسمات_مكب_ريساورسيس_تيمبلاتيس_ISSUE_STALE_NUDGE_تيمبلات": "ossmate_mcp.resources.templates.ISSUE_STALE_NUDGE_TEMPLATE",
    "وسمات_مكب_ريساورسيس_تيمبلاتيس_ريليس_NOTES_تيمبلات": "ossmate_mcp.resources.templates.RELEASE_NOTES_TEMPLATE",
    "وسمات_مكب_ريساورسيس_تيمبلاتيس_ويلكوم_تيمبلات": "ossmate_mcp.resources.templates.WELCOME_TEMPLATE",
}

IMPORT_MODULES = ['ossmate_mcp', 'ossmate_mcp.resources.templates', 'ossmate_mcp.server', 'ossmate_mcp.tools.changelog', 'ossmate_mcp.tools.deps', 'ossmate_mcp.tools.github', 'ossmate_mcp.tools.repo']
IMPORT_CHECK = r"(?<![\w.])(?:ossmate_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSSMATE_MCP_HELP = [
    "# ossmate_mcp - مكتبة ossmate_mcp للغة APL",
]

_OSSMATE_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ossmate_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSSMATE_MCP_CONSTS:
        return OSSMATE_MCP_CONSTS[word]
    if word in OSSMATE_MCP_FUNCS:
        return OSSMATE_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSSMATE_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSSMATE_MCP_TOKEN.sub(_ossmate_mcp_replace, text)
