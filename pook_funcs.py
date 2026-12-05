"""مولّد تلقائياً — مكتبة pook لـ APL.

مكتبة pook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POOK_FUNCS = {
    "بوك_ابي_احذف": "pook.api.delete",
    "بوك_ابي_باتش": "pook.api.patch",
    "بوك_ابي_بوت": "pook.api.put",
    "بوك_ابي_بوست": "pook.api.post",
    "بوك_ابي_بيندينج": "pook.api.pending",
    "بوك_ابي_بيندينج_موكس": "pook.api.pending_mocks",
    "بوك_ابي_جلب": "pook.api.get",
    "بوك_ابي_خيارات": "pook.api.options",
    "بوك_ابي_ديبوج": "pook.api.debug",
    "بوك_ابي_ديسابل": "pook.api.disable",
    "بوك_ابي_ديسابل_نيتورك": "pook.api.disable_network",
    "بوك_ابي_رأس": "pook.api.head",
    "بوك_ابي_ريجيكس": "pook.api.regex",
    "بوك_ابي_ريسيت": "pook.api.reset",
    "بوك_ابي_ضبط_موك_ينجين": "pook.api.set_mock_engine",
    "بوك_ابي_عند": "pook.api.on",
    "بوك_ابي_فعّل": "pook.api.activate",
    "بوك_ابي_فلوش_نيتورك_فيلتيرس": "pook.api.flush_network_filters",
    "بوك_ابي_كونتيكست": "pook.api.context",
    "بوك_ابي_موك": "pook.api.mock",
    "بوك_ابي_وس": "pook.api.use",
    "بوك_ابي_وس_نيتورك": "pook.api.use_network",
    "بوك_ابي_وس_نيتورك_صفّي": "pook.api.use_network_filter",
    "بوك_ابي_وف": "pook.api.off",
    "بوك_ابي_ونماتشيد": "pook.api.unmatched",
    "بوك_ابي_ونماتشيد_ريكويستس": "pook.api.unmatched_requests",
    "بوك_ابي_يساكتيف": "pook.api.isactive",
    "بوك_ابي_يسبيندينج": "pook.api.ispending",
    "بوك_ابي_يسدون": "pook.api.isdone",
    "بوك_ابي_يسونماتشيد": "pook.api.isunmatched",
    "بوك_ابي_ينابل_نيتورك": "pook.api.enable_network",
    "بوك_ابي_ينجين": "pook.api.engine",
    "بوك_اسيرتيون_تيست": "pook.assertion.test",
    "بوك_اسيرتيون_تيست_كاس": "pook.assertion.test_case",
    "بوك_اسيرتيون_مطابقات": "pook.assertion.matches",
    "بوك_اسيرتيون_يكوال": "pook.assertion.equal",
    "بوك_ريسبونس_ريسبونس": "pook.response.Response",
    "بوك_ريسبونس_ريسبونس_بودي": "pook.response.Response.body",
    "بوك_ريسبونس_ريسبونس_جسون": "pook.response.Response.json",
    "بوك_ريسبونس_ريسبونس_ستاتوس": "pook.response.Response.status",
    "بوك_ريسبونس_ريسبونس_ضبط": "pook.response.Response.set",
    "بوك_ريسبونس_ريسبونس_كسمل": "pook.response.Response.xml",
    "بوك_ريسبونس_ريسبونس_كونتينت": "pook.response.Response.content",
    "بوك_ريسبونس_ريسبونس_ملف": "pook.response.Response.file",
    "بوك_ريسبونس_ريسبونس_نوع": "pook.response.Response.type",
    "بوك_ريسبونس_ريسبونس_هيدير": "pook.response.Response.header",
    "بوك_ريسبونس_ريسبونس_هيديرس": "pook.response.Response.headers",
    "بوك_ريكويست_ريكويست": "pook.request.Request",
    "بوك_ريكويست_ريكويست_انسخ": "pook.request.Request.copy",
    "بوك_فعّل_اسينك_فعّل_اسينك": "pook.activate_async.activate_async",
    "بوك_كومبار_ستريب_نيجات": "pook.compare.strip_negate",
    "بوك_كومبار_طابق": "pook.compare.match",
    "بوك_كومبار_كومبار": "pook.compare.compare",
    "بوك_كومبار_كومبيل": "pook.compare.compile",
    "بوك_ماتشير_ماتشير_ينجين": "pook.matcher.MatcherEngine",
    "بوك_ماتشير_ماتشير_ينجين_أضف": "pook.matcher.MatcherEngine.add",
    "بوك_ماتشير_ماتشير_ينجين_طابق": "pook.matcher.MatcherEngine.match",
    "بوك_ماتشير_ماتشير_ينجين_فلوش": "pook.matcher.MatcherEngine.flush",
    "بوك_ماتشيرس_أساس_أساس_ماتشير": "pook.matchers.base.BaseMatcher",
    "بوك_ماتشيرس_أساس_أساس_ماتشير_إلى_قاموس": "pook.matchers.base.BaseMatcher.to_dict",
    "بوك_ماتشيرس_أساس_أساس_ماتشير_طابق": "pook.matchers.base.BaseMatcher.match",
    "بوك_ماتشيرس_أساس_أساس_ماتشير_كومبار": "pook.matchers.base.BaseMatcher.compare",
    "بوك_ماتشيرس_أساس_أساس_ماتشير_ماتشير": "pook.matchers.base.BaseMatcher.matcher",
    "بوك_ماتشيرس_أساس_يكسيستس_ماتشير": "pook.matchers.base.ExistsMatcher",
    "بوك_ماتشيرس_أساس_يكسيستس_ماتشير_جلب_ريكويست_اتريبوت": "pook.matchers.base.ExistsMatcher.get_request_attribute",
    "بوك_ماتشيرس_أساس_يكسيستس_ماتشير_طابق": "pook.matchers.base.ExistsMatcher.match",
    "بوك_ماتشيرس_ابي_أضف": "pook.matchers.api.add",
    "بوك_ماتشيرس_ابي_جلب": "pook.matchers.api.get",
    "بوك_ماتشيرس_ابي_ينيت": "pook.matchers.api.init",
    "بوك_ماتشيرس_بودي_بودي_ماتشير": "pook.matchers.body.BodyMatcher",
    "بوك_ماتشيرس_بودي_بودي_ماتشير_طابق": "pook.matchers.body.BodyMatcher.match",
    "بوك_ماتشيرس_جسون_JSON_ماتشير": "pook.matchers.json.JSONMatcher",
    "بوك_ماتشيرس_جسون_JSON_ماتشير_طابق": "pook.matchers.json.JSONMatcher.match",
    "بوك_ماتشيرس_جسون_ستشيما_JSON_ستشيما_ماتشير": "pook.matchers.json_schema.JSONSchemaMatcher",
    "بوك_ماتشيرس_جسون_ستشيما_JSON_ستشيما_ماتشير_طابق": "pook.matchers.json_schema.JSONSchemaMatcher.match",
    "بوك_ماتشيرس_كسمل_XML_ماتشير": "pook.matchers.xml.XMLMatcher",
    "بوك_ماتشيرس_كسمل_XML_ماتشير_طابق": "pook.matchers.xml.XMLMatcher.match",
    "بوك_ماتشيرس_كسمل_XML_ماتشير_كومبار": "pook.matchers.xml.XMLMatcher.compare",
    "بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير": "pook.matchers.query.QueryParameterExistsMatcher",
    "بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير_طابق": "pook.matchers.query.QueryParameterExistsMatcher.match",
    "بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير_هل_يمبتي": "pook.matchers.query.QueryParameterExistsMatcher.is_empty",
    "بوك_ماتشيرس_كويري_كويري_ماتشير": "pook.matchers.query.QueryMatcher",
    "بوك_ماتشيرس_كويري_كويري_ماتشير_طابق": "pook.matchers.query.QueryMatcher.match",
    "بوك_ماتشيرس_كويري_كويري_ماتشير_طابق_كويري": "pook.matchers.query.QueryMatcher.match_query",
    "بوك_ماتشيرس_مسار_مسار_ماتشير": "pook.matchers.path.PathMatcher",
    "بوك_ماتشيرس_مسار_مسار_ماتشير_طابق": "pook.matchers.path.PathMatcher.match",
    "بوك_ماتشيرس_ميثود_ميثود_ماتشير": "pook.matchers.method.MethodMatcher",
    "بوك_ماتشيرس_ميثود_ميثود_ماتشير_طابق": "pook.matchers.method.MethodMatcher.match",
    "بوك_ماتشيرس_هيديرس_هيدير_يكسيستس_ماتشير": "pook.matchers.headers.HeaderExistsMatcher",
    "بوك_ماتشيرس_هيديرس_هيديرس_ماتشير": "pook.matchers.headers.HeadersMatcher",
    "بوك_ماتشيرس_هيديرس_هيديرس_ماتشير_إلى_كومبارابل_قيمة": "pook.matchers.headers.HeadersMatcher.to_comparable_value",
    "بوك_ماتشيرس_هيديرس_هيديرس_ماتشير_طابق": "pook.matchers.headers.HeadersMatcher.match",
    "بوك_ماتشيرس_ورل_URL_ماتشير": "pook.matchers.url.URLMatcher",
    "بوك_ماتشيرس_ورل_URL_ماتشير_طابق": "pook.matchers.url.URLMatcher.match",
    "بوك_ماتشيرس_ورل_URL_ماتشير_طابق_كويري": "pook.matchers.url.URLMatcher.match_query",
    "بوك_ماتشيرس_ورل_URL_ماتشير_طابق_مسار": "pook.matchers.url.URLMatcher.match_path",
    "بوك_موك_ينجين_موك_ينجين": "pook.mock_engine.MockEngine",
    "بوك_موك_ينجين_موك_ينجين_أضف_ينتيرسيبتور": "pook.mock_engine.MockEngine.add_interceptor",
    "بوك_موك_ينجين_موك_ينجين_احذف_ينتيرسيبتور": "pook.mock_engine.MockEngine.remove_interceptor",
    "بوك_موك_ينجين_موك_ينجين_ديسابل": "pook.mock_engine.MockEngine.disable",
    "بوك_موك_ينجين_موك_ينجين_فعّل": "pook.mock_engine.MockEngine.activate",
    "بوك_موك_ينجين_موك_ينجين_فلوش_ينتيرسيبتورس": "pook.mock_engine.MockEngine.flush_interceptors",
    "بوك_هيديرس_HTTP_هيدير_قاموس": "pook.headers.HTTPHeaderDict",
    "بوك_هيديرس_HTTP_هيدير_قاموس_أضف": "pook.headers.HTTPHeaderDict.add",
    "بوك_هيديرس_HTTP_هيدير_قاموس_إلى_قاموس": "pook.headers.HTTPHeaderDict.to_dict",
    "بوك_هيديرس_HTTP_هيدير_قاموس_اسحب": "pook.headers.HTTPHeaderDict.pop",
    "بوك_هيديرس_HTTP_هيدير_قاموس_انسخ": "pook.headers.HTTPHeaderDict.copy",
    "بوك_هيديرس_HTTP_هيدير_قاموس_تجاهل": "pook.headers.HTTPHeaderDict.discard",
    "بوك_هيديرس_HTTP_هيدير_قاموس_جيتالماتشينغيديرس": "pook.headers.HTTPHeaderDict.getallmatchingheaders",
    "بوك_هيديرس_HTTP_هيدير_قاموس_جيتليست": "pook.headers.HTTPHeaderDict.getlist",
    "بوك_هيديرس_HTTP_هيدير_قاموس_جيثيديرس": "pook.headers.HTTPHeaderDict.getheaders",
    "بوك_هيديرس_HTTP_هيدير_قاموس_ضبط": "pook.headers.HTTPHeaderDict.set",
    "بوك_هيديرس_HTTP_هيدير_قاموس_عناصر": "pook.headers.HTTPHeaderDict.items",
    "بوك_هيديرس_HTTP_هيدير_قاموس_مدّد": "pook.headers.HTTPHeaderDict.extend",
    "بوك_هيديرس_HTTP_هيدير_قاموس_يتيرميرجيد": "pook.headers.HTTPHeaderDict.itermerged",
    "بوك_هيديرس_HTTP_هيدير_قاموس_يتيريتيمس": "pook.headers.HTTPHeaderDict.iteritems",
    "بوك_هيديرس_HTTP_هيدير_قاموس_يجيت": "pook.headers.HTTPHeaderDict.iget",
    "بوك_هيديرس_إلى_نص_قيمة": "pook.headers.to_string_value",
    "بوك_هيلبيرس_تريجير_ميثودس": "pook.helpers.trigger_methods",
    "بوك_يكسيبتيونس_بوك_منتهي_موك": "pook.exceptions.PookExpiredMock",
    "بوك_يكسيبتيونس_بوك_نو_مطابقات": "pook.exceptions.PookNoMatches",
    "بوك_يكسيبتيونس_بوك_نيتورك_صفّي_خطأ": "pook.exceptions.PookNetworkFilterError",
    "بوك_يكسيبتيونس_بوك_ينفاليد_ارجومينت": "pook.exceptions.PookInvalidArgument",
    "بوك_يكسيبتيونس_بوك_ينفاليد_بودي": "pook.exceptions.PookInvalidBody",
    "بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور": "pook.interceptors.base.BaseInterceptor",
    "بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور_ديسابل": "pook.interceptors.base.BaseInterceptor.disable",
    "بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور_فعّل": "pook.interceptors.base.BaseInterceptor.activate",
    "بوك_ينتيرسيبتورس_أضف": "pook.interceptors.add",
    "بوك_ينتيرسيبتورس_جلب": "pook.interceptors.get",
    "بوك_ينتيرسيبتورس_هتب_HTTP_ريسبونس": "pook.interceptors.http.HTTPResponse",
    "بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور": "pook.interceptors.http.HTTPClientInterceptor",
    "بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور_ديسابل": "pook.interceptors.http.HTTPClientInterceptor.disable",
    "بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور_فعّل": "pook.interceptors.http.HTTPClientInterceptor.activate",
    "بوك_ينتيرسيبتورس_هتب_سوكيت_موك": "pook.interceptors.http.SocketMock",
    "بوك_ينتيرسيبتورس_هتب_سوكيت_موك_أغلق": "pook.interceptors.http.SocketMock.close",
    "بوك_ينتيرسيبتورس_هتب_سوكيت_موك_ماكيفيل": "pook.interceptors.http.SocketMock.makefile",
    "بوك_ينتيرسيبتورس_ورليب_3_HTTP_ريسبونس": "pook.interceptors.urllib3.HTTPResponse",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس": "pook.interceptors.urllib3.FakeResponse",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس_أغلق": "pook.interceptors.urllib3.FakeResponse.close",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس_يسكلوسيد": "pook.interceptors.urllib3.FakeResponse.isclosed",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي": "pook.interceptors.urllib3.FakeChunkedResponseBody",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_أغلق": "pook.interceptors.urllib3.FakeChunkedResponseBody.close",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_اقرأ": "pook.interceptors.urllib3.FakeChunkedResponseBody.read",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_اقرأ_مقطع": "pook.interceptors.urllib3.FakeChunkedResponseBody.read_chunk",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_ريدلين": "pook.interceptors.urllib3.FakeChunkedResponseBody.readline",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_فلوش": "pook.interceptors.urllib3.FakeChunkedResponseBody.flush",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس": "pook.interceptors.urllib3.FakeHeaders",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس_جلب_كل": "pook.interceptors.urllib3.FakeHeaders.get_all",
    "بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس_جيثيديرس": "pook.interceptors.urllib3.FakeHeaders.getheaders",
    "بوك_ينتيرسيبتورس_ورليب_3_موك_سوك": "pook.interceptors.urllib3.MockSock",
    "بوك_ينتيرسيبتورس_ورليب_3_موك_سوك_ماكيفيل": "pook.interceptors.urllib3.MockSock.makefile",
    "بوك_ينتيرسيبتورس_ورليب_3_هل_مقطّع_ريسبونس": "pook.interceptors.urllib3.is_chunked_response",
    "بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور": "pook.interceptors.urllib3.Urllib3Interceptor",
    "بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور_ديسابل": "pook.interceptors.urllib3.Urllib3Interceptor.disable",
    "بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور_فعّل": "pook.interceptors.urllib3.Urllib3Interceptor.activate",
    "بوك_ينتيرسيبتورس_يوهتب_HTTP_ريسبونس": "pook.interceptors.aiohttp.HTTPResponse",
    "بوك_ينتيرسيبتورس_يوهتب_سيمبل_كونتينت": "pook.interceptors.aiohttp.SimpleContent",
    "بوك_ينتيرسيبتورس_يوهتب_سيمبل_كونتينت_اقرأ": "pook.interceptors.aiohttp.SimpleContent.read",
    "بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور": "pook.interceptors.aiohttp.AIOHTTPInterceptor",
    "بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور_ديسابل": "pook.interceptors.aiohttp.AIOHTTPInterceptor.disable",
    "بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور_فعّل": "pook.interceptors.aiohttp.AIOHTTPInterceptor.activate",
}

POOK_CONSTS = {
    "بوك_كومبار_نيجات": "pook.compare.NEGATE",
    "بوك_ينتيرسيبتورس_هتب_ريسبونس_CLASS": "pook.interceptors.http.RESPONSE_CLASS",
    "بوك_ينتيرسيبتورس_هتب_ريسبونس_PATH": "pook.interceptors.http.RESPONSE_PATH",
    "بوك_ينتيرسيبتورس_هتب_ورليب3_بيباس": "pook.interceptors.http.URLLIB3_BYPASS",
    "بوك_ينتيرسيبتورس_ورليب_3_ريسبونس_CLASS": "pook.interceptors.urllib3.RESPONSE_CLASS",
    "بوك_ينتيرسيبتورس_ورليب_3_ورليب3_بيباس": "pook.interceptors.urllib3.URLLIB3_BYPASS",
    "بوك_ينتيرسيبتورس_يوهتب_ريسبونس_CLASS": "pook.interceptors.aiohttp.RESPONSE_CLASS",
    "بوك_ينتيرسيبتورس_يوهتب_ريسبونس_PATH": "pook.interceptors.aiohttp.RESPONSE_PATH",
}

IMPORT_MODULES = ['pook', 'pook.activate_async', 'pook.api', 'pook.assertion', 'pook.compare', 'pook.engine', 'pook.exceptions', 'pook.headers', 'pook.helpers', 'pook.interceptors', 'pook.interceptors.aiohttp', 'pook.interceptors.base', 'pook.interceptors.http', 'pook.interceptors.urllib3', 'pook.matcher', 'pook.matchers.api', 'pook.matchers.base', 'pook.matchers.body', 'pook.matchers.headers', 'pook.matchers.json', 'pook.matchers.json_schema', 'pook.matchers.method', 'pook.matchers.path', 'pook.matchers.query', 'pook.matchers.url', 'pook.matchers.xml', 'pook.mock', 'pook.mock_engine', 'pook.regex', 'pook.request', 'pook.response']
IMPORT_CHECK = r"(?<![\w.])(?:pook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POOK_HELP = [
    "# pook - مكتبة pook للغة APL",
]

_POOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POOK_CONSTS:
        return POOK_CONSTS[word]
    if word in POOK_FUNCS:
        return POOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POOK_TOKEN.sub(_pook_replace, text)
