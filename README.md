Last updated: 2026-12-05

# مكتبة pook للغة APL

مكتبة pook للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pook`.

## التثبيت

```
عمار مكتبة تحميل pook
```

أو من داخل مشروعك:

```apl
استورد pook
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pook`، فلازم تكون متسطبة:

```
pip install pook
```

## الكلمات اللي بتضيفها

**169 عنصراً عربياً** (الدوال: 161، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوك_ابي_احذف` | `pook.api.delete` | دالة |
| `بوك_ابي_باتش` | `pook.api.patch` | دالة |
| `بوك_ابي_بوت` | `pook.api.put` | دالة |
| `بوك_ابي_بوست` | `pook.api.post` | دالة |
| `بوك_ابي_بيندينج` | `pook.api.pending` | دالة |
| `بوك_ابي_بيندينج_موكس` | `pook.api.pending_mocks` | دالة |
| `بوك_ابي_جلب` | `pook.api.get` | دالة |
| `بوك_ابي_خيارات` | `pook.api.options` | دالة |
| `بوك_ابي_ديبوج` | `pook.api.debug` | دالة |
| `بوك_ابي_ديسابل` | `pook.api.disable` | دالة |
| `بوك_ابي_ديسابل_نيتورك` | `pook.api.disable_network` | دالة |
| `بوك_ابي_رأس` | `pook.api.head` | دالة |
| `بوك_ابي_ريجيكس` | `pook.api.regex` | دالة |
| `بوك_ابي_ريسيت` | `pook.api.reset` | دالة |
| `بوك_ابي_ضبط_موك_ينجين` | `pook.api.set_mock_engine` | دالة |
| `بوك_ابي_عند` | `pook.api.on` | دالة |
| `بوك_ابي_فعّل` | `pook.api.activate` | دالة |
| `بوك_ابي_فلوش_نيتورك_فيلتيرس` | `pook.api.flush_network_filters` | دالة |
| `بوك_ابي_كونتيكست` | `pook.api.context` | دالة |
| `بوك_ابي_موك` | `pook.api.mock` | دالة |
| `بوك_ابي_وس` | `pook.api.use` | دالة |
| `بوك_ابي_وس_نيتورك` | `pook.api.use_network` | دالة |
| `بوك_ابي_وس_نيتورك_صفّي` | `pook.api.use_network_filter` | دالة |
| `بوك_ابي_وف` | `pook.api.off` | دالة |
| `بوك_ابي_ونماتشيد` | `pook.api.unmatched` | دالة |
| `بوك_ابي_ونماتشيد_ريكويستس` | `pook.api.unmatched_requests` | دالة |
| `بوك_ابي_يساكتيف` | `pook.api.isactive` | دالة |
| `بوك_ابي_يسبيندينج` | `pook.api.ispending` | دالة |
| `بوك_ابي_يسدون` | `pook.api.isdone` | دالة |
| `بوك_ابي_يسونماتشيد` | `pook.api.isunmatched` | دالة |
| `بوك_ابي_ينابل_نيتورك` | `pook.api.enable_network` | دالة |
| `بوك_ابي_ينجين` | `pook.api.engine` | دالة |
| `بوك_اسيرتيون_تيست` | `pook.assertion.test` | دالة |
| `بوك_اسيرتيون_تيست_كاس` | `pook.assertion.test_case` | دالة |
| `بوك_اسيرتيون_مطابقات` | `pook.assertion.matches` | دالة |
| `بوك_اسيرتيون_يكوال` | `pook.assertion.equal` | دالة |
| `بوك_ريسبونس_ريسبونس` | `pook.response.Response` | دالة |
| `بوك_ريسبونس_ريسبونس_بودي` | `pook.response.Response.body` | دالة |
| `بوك_ريسبونس_ريسبونس_جسون` | `pook.response.Response.json` | دالة |
| `بوك_ريسبونس_ريسبونس_ستاتوس` | `pook.response.Response.status` | دالة |
| `بوك_ريسبونس_ريسبونس_ضبط` | `pook.response.Response.set` | دالة |
| `بوك_ريسبونس_ريسبونس_كسمل` | `pook.response.Response.xml` | دالة |
| `بوك_ريسبونس_ريسبونس_كونتينت` | `pook.response.Response.content` | دالة |
| `بوك_ريسبونس_ريسبونس_ملف` | `pook.response.Response.file` | دالة |
| `بوك_ريسبونس_ريسبونس_نوع` | `pook.response.Response.type` | دالة |
| `بوك_ريسبونس_ريسبونس_هيدير` | `pook.response.Response.header` | دالة |
| `بوك_ريسبونس_ريسبونس_هيديرس` | `pook.response.Response.headers` | دالة |
| `بوك_ريكويست_ريكويست` | `pook.request.Request` | دالة |
| `بوك_ريكويست_ريكويست_انسخ` | `pook.request.Request.copy` | دالة |
| `بوك_فعّل_اسينك_فعّل_اسينك` | `pook.activate_async.activate_async` | دالة |
| `بوك_كومبار_ستريب_نيجات` | `pook.compare.strip_negate` | دالة |
| `بوك_كومبار_طابق` | `pook.compare.match` | دالة |
| `بوك_كومبار_كومبار` | `pook.compare.compare` | دالة |
| `بوك_كومبار_كومبيل` | `pook.compare.compile` | دالة |
| `بوك_ماتشير_ماتشير_ينجين` | `pook.matcher.MatcherEngine` | دالة |
| `بوك_ماتشير_ماتشير_ينجين_أضف` | `pook.matcher.MatcherEngine.add` | دالة |
| `بوك_ماتشير_ماتشير_ينجين_طابق` | `pook.matcher.MatcherEngine.match` | دالة |
| `بوك_ماتشير_ماتشير_ينجين_فلوش` | `pook.matcher.MatcherEngine.flush` | دالة |
| `بوك_ماتشيرس_أساس_أساس_ماتشير` | `pook.matchers.base.BaseMatcher` | دالة |
| `بوك_ماتشيرس_أساس_أساس_ماتشير_إلى_قاموس` | `pook.matchers.base.BaseMatcher.to_dict` | دالة |
| `بوك_ماتشيرس_أساس_أساس_ماتشير_طابق` | `pook.matchers.base.BaseMatcher.match` | دالة |
| `بوك_ماتشيرس_أساس_أساس_ماتشير_كومبار` | `pook.matchers.base.BaseMatcher.compare` | دالة |
| `بوك_ماتشيرس_أساس_أساس_ماتشير_ماتشير` | `pook.matchers.base.BaseMatcher.matcher` | دالة |
| `بوك_ماتشيرس_أساس_يكسيستس_ماتشير` | `pook.matchers.base.ExistsMatcher` | دالة |
| `بوك_ماتشيرس_أساس_يكسيستس_ماتشير_جلب_ريكويست_اتريبوت` | `pook.matchers.base.ExistsMatcher.get_request_attribute` | دالة |
| `بوك_ماتشيرس_أساس_يكسيستس_ماتشير_طابق` | `pook.matchers.base.ExistsMatcher.match` | دالة |
| `بوك_ماتشيرس_ابي_أضف` | `pook.matchers.api.add` | دالة |
| `بوك_ماتشيرس_ابي_جلب` | `pook.matchers.api.get` | دالة |
| `بوك_ماتشيرس_ابي_ينيت` | `pook.matchers.api.init` | دالة |
| `بوك_ماتشيرس_بودي_بودي_ماتشير` | `pook.matchers.body.BodyMatcher` | دالة |
| `بوك_ماتشيرس_بودي_بودي_ماتشير_طابق` | `pook.matchers.body.BodyMatcher.match` | دالة |
| `بوك_ماتشيرس_جسون_JSON_ماتشير` | `pook.matchers.json.JSONMatcher` | دالة |
| `بوك_ماتشيرس_جسون_JSON_ماتشير_طابق` | `pook.matchers.json.JSONMatcher.match` | دالة |
| `بوك_ماتشيرس_جسون_ستشيما_JSON_ستشيما_ماتشير` | `pook.matchers.json_schema.JSONSchemaMatcher` | دالة |
| `بوك_ماتشيرس_جسون_ستشيما_JSON_ستشيما_ماتشير_طابق` | `pook.matchers.json_schema.JSONSchemaMatcher.match` | دالة |
| `بوك_ماتشيرس_كسمل_XML_ماتشير` | `pook.matchers.xml.XMLMatcher` | دالة |
| `بوك_ماتشيرس_كسمل_XML_ماتشير_طابق` | `pook.matchers.xml.XMLMatcher.match` | دالة |
| `بوك_ماتشيرس_كسمل_XML_ماتشير_كومبار` | `pook.matchers.xml.XMLMatcher.compare` | دالة |
| `بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير` | `pook.matchers.query.QueryParameterExistsMatcher` | دالة |
| `بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير_طابق` | `pook.matchers.query.QueryParameterExistsMatcher.match` | دالة |
| `بوك_ماتشيرس_كويري_كويري_باراميتير_يكسيستس_ماتشير_هل_يمبتي` | `pook.matchers.query.QueryParameterExistsMatcher.is_empty` | دالة |
| `بوك_ماتشيرس_كويري_كويري_ماتشير` | `pook.matchers.query.QueryMatcher` | دالة |
| `بوك_ماتشيرس_كويري_كويري_ماتشير_طابق` | `pook.matchers.query.QueryMatcher.match` | دالة |
| `بوك_ماتشيرس_كويري_كويري_ماتشير_طابق_كويري` | `pook.matchers.query.QueryMatcher.match_query` | دالة |
| `بوك_ماتشيرس_مسار_مسار_ماتشير` | `pook.matchers.path.PathMatcher` | دالة |
| `بوك_ماتشيرس_مسار_مسار_ماتشير_طابق` | `pook.matchers.path.PathMatcher.match` | دالة |
| `بوك_ماتشيرس_ميثود_ميثود_ماتشير` | `pook.matchers.method.MethodMatcher` | دالة |
| `بوك_ماتشيرس_ميثود_ميثود_ماتشير_طابق` | `pook.matchers.method.MethodMatcher.match` | دالة |
| `بوك_ماتشيرس_هيديرس_هيدير_يكسيستس_ماتشير` | `pook.matchers.headers.HeaderExistsMatcher` | دالة |
| `بوك_ماتشيرس_هيديرس_هيديرس_ماتشير` | `pook.matchers.headers.HeadersMatcher` | دالة |
| `بوك_ماتشيرس_هيديرس_هيديرس_ماتشير_إلى_كومبارابل_قيمة` | `pook.matchers.headers.HeadersMatcher.to_comparable_value` | دالة |
| `بوك_ماتشيرس_هيديرس_هيديرس_ماتشير_طابق` | `pook.matchers.headers.HeadersMatcher.match` | دالة |
| `بوك_ماتشيرس_ورل_URL_ماتشير` | `pook.matchers.url.URLMatcher` | دالة |
| `بوك_ماتشيرس_ورل_URL_ماتشير_طابق` | `pook.matchers.url.URLMatcher.match` | دالة |
| `بوك_ماتشيرس_ورل_URL_ماتشير_طابق_كويري` | `pook.matchers.url.URLMatcher.match_query` | دالة |
| `بوك_ماتشيرس_ورل_URL_ماتشير_طابق_مسار` | `pook.matchers.url.URLMatcher.match_path` | دالة |
| `بوك_موك_ينجين_موك_ينجين` | `pook.mock_engine.MockEngine` | دالة |
| `بوك_موك_ينجين_موك_ينجين_أضف_ينتيرسيبتور` | `pook.mock_engine.MockEngine.add_interceptor` | دالة |
| `بوك_موك_ينجين_موك_ينجين_احذف_ينتيرسيبتور` | `pook.mock_engine.MockEngine.remove_interceptor` | دالة |
| `بوك_موك_ينجين_موك_ينجين_ديسابل` | `pook.mock_engine.MockEngine.disable` | دالة |
| `بوك_موك_ينجين_موك_ينجين_فعّل` | `pook.mock_engine.MockEngine.activate` | دالة |
| `بوك_موك_ينجين_موك_ينجين_فلوش_ينتيرسيبتورس` | `pook.mock_engine.MockEngine.flush_interceptors` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس` | `pook.headers.HTTPHeaderDict` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_أضف` | `pook.headers.HTTPHeaderDict.add` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_إلى_قاموس` | `pook.headers.HTTPHeaderDict.to_dict` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_اسحب` | `pook.headers.HTTPHeaderDict.pop` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_انسخ` | `pook.headers.HTTPHeaderDict.copy` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_تجاهل` | `pook.headers.HTTPHeaderDict.discard` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_جيتالماتشينغيديرس` | `pook.headers.HTTPHeaderDict.getallmatchingheaders` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_جيتليست` | `pook.headers.HTTPHeaderDict.getlist` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_جيثيديرس` | `pook.headers.HTTPHeaderDict.getheaders` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_ضبط` | `pook.headers.HTTPHeaderDict.set` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_عناصر` | `pook.headers.HTTPHeaderDict.items` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_مدّد` | `pook.headers.HTTPHeaderDict.extend` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_يتيرميرجيد` | `pook.headers.HTTPHeaderDict.itermerged` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_يتيريتيمس` | `pook.headers.HTTPHeaderDict.iteritems` | دالة |
| `بوك_هيديرس_HTTP_هيدير_قاموس_يجيت` | `pook.headers.HTTPHeaderDict.iget` | دالة |
| `بوك_هيديرس_إلى_نص_قيمة` | `pook.headers.to_string_value` | دالة |
| `بوك_هيلبيرس_تريجير_ميثودس` | `pook.helpers.trigger_methods` | دالة |
| `بوك_يكسيبتيونس_بوك_منتهي_موك` | `pook.exceptions.PookExpiredMock` | دالة |
| `بوك_يكسيبتيونس_بوك_نو_مطابقات` | `pook.exceptions.PookNoMatches` | دالة |
| `بوك_يكسيبتيونس_بوك_نيتورك_صفّي_خطأ` | `pook.exceptions.PookNetworkFilterError` | دالة |
| `بوك_يكسيبتيونس_بوك_ينفاليد_ارجومينت` | `pook.exceptions.PookInvalidArgument` | دالة |
| `بوك_يكسيبتيونس_بوك_ينفاليد_بودي` | `pook.exceptions.PookInvalidBody` | دالة |
| `بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور` | `pook.interceptors.base.BaseInterceptor` | دالة |
| `بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور_ديسابل` | `pook.interceptors.base.BaseInterceptor.disable` | دالة |
| `بوك_ينتيرسيبتورس_أساس_أساس_ينتيرسيبتور_فعّل` | `pook.interceptors.base.BaseInterceptor.activate` | دالة |
| `بوك_ينتيرسيبتورس_أضف` | `pook.interceptors.add` | دالة |
| `بوك_ينتيرسيبتورس_جلب` | `pook.interceptors.get` | دالة |
| `بوك_ينتيرسيبتورس_هتب_HTTP_ريسبونس` | `pook.interceptors.http.HTTPResponse` | دالة |
| `بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور` | `pook.interceptors.http.HTTPClientInterceptor` | دالة |
| `بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور_ديسابل` | `pook.interceptors.http.HTTPClientInterceptor.disable` | دالة |
| `بوك_ينتيرسيبتورس_هتب_HTTP_كلينت_ينتيرسيبتور_فعّل` | `pook.interceptors.http.HTTPClientInterceptor.activate` | دالة |
| `بوك_ينتيرسيبتورس_هتب_سوكيت_موك` | `pook.interceptors.http.SocketMock` | دالة |
| `بوك_ينتيرسيبتورس_هتب_سوكيت_موك_أغلق` | `pook.interceptors.http.SocketMock.close` | دالة |
| `بوك_ينتيرسيبتورس_هتب_سوكيت_موك_ماكيفيل` | `pook.interceptors.http.SocketMock.makefile` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_HTTP_ريسبونس` | `pook.interceptors.urllib3.HTTPResponse` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس` | `pook.interceptors.urllib3.FakeResponse` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس_أغلق` | `pook.interceptors.urllib3.FakeResponse.close` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_ريسبونس_يسكلوسيد` | `pook.interceptors.urllib3.FakeResponse.isclosed` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي` | `pook.interceptors.urllib3.FakeChunkedResponseBody` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_أغلق` | `pook.interceptors.urllib3.FakeChunkedResponseBody.close` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_اقرأ` | `pook.interceptors.urllib3.FakeChunkedResponseBody.read` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_اقرأ_مقطع` | `pook.interceptors.urllib3.FakeChunkedResponseBody.read_chunk` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_ريدلين` | `pook.interceptors.urllib3.FakeChunkedResponseBody.readline` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_مقطّع_ريسبونس_بودي_فلوش` | `pook.interceptors.urllib3.FakeChunkedResponseBody.flush` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس` | `pook.interceptors.urllib3.FakeHeaders` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس_جلب_كل` | `pook.interceptors.urllib3.FakeHeaders.get_all` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_فاك_هيديرس_جيثيديرس` | `pook.interceptors.urllib3.FakeHeaders.getheaders` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_موك_سوك` | `pook.interceptors.urllib3.MockSock` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_موك_سوك_ماكيفيل` | `pook.interceptors.urllib3.MockSock.makefile` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_هل_مقطّع_ريسبونس` | `pook.interceptors.urllib3.is_chunked_response` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور` | `pook.interceptors.urllib3.Urllib3Interceptor` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور_ديسابل` | `pook.interceptors.urllib3.Urllib3Interceptor.disable` | دالة |
| `بوك_ينتيرسيبتورس_ورليب_3_ورليب_3_ينتيرسيبتور_فعّل` | `pook.interceptors.urllib3.Urllib3Interceptor.activate` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_HTTP_ريسبونس` | `pook.interceptors.aiohttp.HTTPResponse` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_سيمبل_كونتينت` | `pook.interceptors.aiohttp.SimpleContent` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_سيمبل_كونتينت_اقرأ` | `pook.interceptors.aiohttp.SimpleContent.read` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور` | `pook.interceptors.aiohttp.AIOHTTPInterceptor` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور_ديسابل` | `pook.interceptors.aiohttp.AIOHTTPInterceptor.disable` | دالة |
| `بوك_ينتيرسيبتورس_يوهتب_يوهتب_ينتيرسيبتور_فعّل` | `pook.interceptors.aiohttp.AIOHTTPInterceptor.activate` | دالة |
| `بوك_كومبار_نيجات` | `pook.compare.NEGATE` | ثابت |
| `بوك_ينتيرسيبتورس_هتب_ريسبونس_CLASS` | `pook.interceptors.http.RESPONSE_CLASS` | ثابت |
| `بوك_ينتيرسيبتورس_هتب_ريسبونس_PATH` | `pook.interceptors.http.RESPONSE_PATH` | ثابت |
| `بوك_ينتيرسيبتورس_هتب_ورليب3_بيباس` | `pook.interceptors.http.URLLIB3_BYPASS` | ثابت |
| `بوك_ينتيرسيبتورس_ورليب_3_ريسبونس_CLASS` | `pook.interceptors.urllib3.RESPONSE_CLASS` | ثابت |
| `بوك_ينتيرسيبتورس_ورليب_3_ورليب3_بيباس` | `pook.interceptors.urllib3.URLLIB3_BYPASS` | ثابت |
| `بوك_ينتيرسيبتورس_يوهتب_ريسبونس_CLASS` | `pook.interceptors.aiohttp.RESPONSE_CLASS` | ثابت |
| `بوك_ينتيرسيبتورس_يوهتب_ريسبونس_PATH` | `pook.interceptors.aiohttp.RESPONSE_PATH` | ثابت |
