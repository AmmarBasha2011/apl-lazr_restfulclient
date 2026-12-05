"""مولّد تلقائياً — مكتبة lazr_restfulclient لـ APL.

مكتبة lazr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lazr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAZR_RESTFULCLIENT_FUNCS = {
    "لازر_إعداد_ينتيرفاسيس_إعداد_ستشيما_خطأ": "lazr.config.interfaces.ConfigSchemaError",
    "لازر_إعداد_ينتيرفاسيس_إعداد_يرورس": "lazr.config.interfaces.ConfigErrors",
    "لازر_إعداد_ينتيرفاسيس_ريديفينيد_سيكتيون_خطأ": "lazr.config.interfaces.RedefinedSectionError",
    "لازر_إعداد_ينتيرفاسيس_ريديفينيد_مفتاح_خطأ": "lazr.config.interfaces.RedefinedKeyError",
    "لازر_إعداد_ينتيرفاسيس_نو_إعداد_خطأ": "lazr.config.interfaces.NoConfigError",
    "لازر_إعداد_ينتيرفاسيس_نو_كاتيجوري_خطأ": "lazr.config.interfaces.NoCategoryError",
    "لازر_إعداد_ينتيرفاسيس_ونكنون_سيكتيون_خطأ": "lazr.config.interfaces.UnknownSectionError",
    "لازر_إعداد_ينتيرفاسيس_ونكنون_مفتاح_خطأ": "lazr.config.interfaces.UnknownKeyError",
    "لازر_إعداد_ينتيرفاسيس_ينفاليد_سيكتيون_اسم_خطأ": "lazr.config.interfaces.InvalidSectionNameError",
    "لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير": "lazr.restfulclient.authorize.BasicHttpAuthorizer",
    "لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير_اوثوريز_ريكويست": "lazr.restfulclient.authorize.BasicHttpAuthorizer.authorizeRequest",
    "لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير_اوثوريز_سيسيون": "lazr.restfulclient.authorize.BasicHttpAuthorizer.authorizeSession",
    "لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير": "lazr.restfulclient.authorize.HttpAuthorizer",
    "لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير_اوثوريز_ريكويست": "lazr.restfulclient.authorize.HttpAuthorizer.authorizeRequest",
    "لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير_اوثوريز_سيسيون": "lazr.restfulclient.authorize.HttpAuthorizer.authorizeSession",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_اوثوريز_ريكويست": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer.authorizeRequest",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_حمّل": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer.load",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_حمّل_فروم_مسار": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer.load_from_path",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_ساف": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer.save",
    "لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_ساف_إلى_مسار": "lazr.restfulclient.authorize.oauth.OAuthAuthorizer.save_to_path",
    "لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين": "lazr.restfulclient.authorize.oauth.AccessToken",
    "لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين_إلى_نص": "lazr.restfulclient.authorize.oauth.AccessToken.to_string",
    "لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين_فروم_نص": "lazr.restfulclient.authorize.oauth.AccessToken.from_string",
    "لازر_ريستفولكلينت_اوثوريز_وث_سيستيم_ويد_كونسومير": "lazr.restfulclient.authorize.oauth.SystemWideConsumer",
    "لازر_ريستفولكلينت_اوثوريز_وث_كونسومير": "lazr.restfulclient.authorize.oauth.Consumer",
    "لازر_ريستفولكلينت_ريساورك_ريساورك": "lazr.restfulclient.resource.Resource",
    "لازر_ريستفولكلينت_ريساورك_ريساورك_لب_جلب_باراميتير": "lazr.restfulclient.resource.Resource.lp_get_parameter",
    "لازر_ريستفولكلينت_ريساورك_ريساورك_لب_جلب_ناميد_وبيراتيون": "lazr.restfulclient.resource.Resource.lp_get_named_operation",
    "لازر_ريستفولكلينت_ريساورك_ريساورك_لب_ريفريش": "lazr.restfulclient.resource.Resource.lp_refresh",
    "لازر_ريستفولكلينت_ريساورك_ريساورك_لب_قيم_فور": "lazr.restfulclient.resource.Resource.lp_values_for",
    "لازر_ريستفولكلينت_ريساورك_ريساورك_لب_يملك_باراميتير": "lazr.restfulclient.resource.Resource.lp_has_parameter",
    "لازر_ريستفولكلينت_ريساورك_ريستفول_أساس": "lazr.restfulclient.resource.RestfulBase",
    "لازر_ريستفولكلينت_ريساورك_سكالار_قيمة": "lazr.restfulclient.resource.ScalarValue",
    "لازر_ريستفولكلينت_ريساورك_سيرفيك_روت": "lazr.restfulclient.resource.ServiceRoot",
    "لازر_ريستفولكلينت_ريساورك_سيرفيك_روت_حمّل": "lazr.restfulclient.resource.ServiceRoot.load",
    "لازر_ريستفولكلينت_ريساورك_سيرفيك_روت_هتب_فاكتوري": "lazr.restfulclient.resource.ServiceRoot.httpFactory",
    "لازر_ريستفولكلينت_ريساورك_كوليكتيون": "lazr.restfulclient.resource.Collection",
    "لازر_ريستفولكلينت_ريساورك_كوليكتيون_ويث_مفتاح_باسيد_لوكوب": "lazr.restfulclient.resource.CollectionWithKeyBasedLookup",
    "لازر_ريستفولكلينت_ريساورك_ناميد_وبيراتيون": "lazr.restfulclient.resource.NamedOperation",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف": "lazr.restfulclient.resource.HostedFile",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_احذف": "lazr.restfulclient.resource.HostedFile.delete",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_افتح": "lazr.restfulclient.resource.HostedFile.open",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير": "lazr.restfulclient.resource.HostedFileBuffer",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير_أغلق": "lazr.restfulclient.resource.HostedFileBuffer.close",
    "لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير_اكتب": "lazr.restfulclient.resource.HostedFileBuffer.write",
    "لازر_ريستفولكلينت_ريساورك_هيدير_ديكتيوناري": "lazr.restfulclient.resource.HeaderDictionary",
    "لازر_ريستفولكلينت_ريساورك_هيدير_ديكتيوناري_جلب": "lazr.restfulclient.resource.HeaderDictionary.get",
    "لازر_ريستفولكلينت_ريساورك_ينتري": "lazr.restfulclient.resource.Entry",
    "لازر_ريستفولكلينت_ريساورك_ينتري_لب_احذف": "lazr.restfulclient.resource.Entry.lp_delete",
    "لازر_ريستفولكلينت_ريساورك_ينتري_لب_ريفريش": "lazr.restfulclient.resource.Entry.lp_refresh",
    "لازر_ريستفولكلينت_ريساورك_ينتري_لب_ساف": "lazr.restfulclient.resource.Entry.lp_save",
    "لازر_ريستفولكلينت_يرورس_HTTP_خطأ": "lazr.restfulclient.errors.HTTPError",
    "لازر_ريستفولكلينت_يرورس_باد_ريكويست": "lazr.restfulclient.errors.BadRequest",
    "لازر_ريستفولكلينت_يرورس_بريكونديتيون_فيليد": "lazr.restfulclient.errors.PreconditionFailed",
    "لازر_ريستفولكلينت_يرورس_خطأ_فور": "lazr.restfulclient.errors.error_for",
    "لازر_ريستفولكلينت_يرورس_ريسبونس_خطأ": "lazr.restfulclient.errors.ResponseError",
    "لازر_ريستفولكلينت_يرورس_ريستفول_خطأ": "lazr.restfulclient.errors.RestfulError",
    "لازر_ريستفولكلينت_يرورس_سيرفير_خطأ": "lazr.restfulclient.errors.ServerError",
    "لازر_ريستفولكلينت_يرورس_كريدينتيالس_خطأ": "lazr.restfulclient.errors.CredentialsError",
    "لازر_ريستفولكلينت_يرورس_كريدينتيالس_ملف_خطأ": "lazr.restfulclient.errors.CredentialsFileError",
    "لازر_ريستفولكلينت_يرورس_كلينت_خطأ": "lazr.restfulclient.errors.ClientError",
    "لازر_ريستفولكلينت_يرورس_كونفليكت": "lazr.restfulclient.errors.Conflict",
    "لازر_ريستفولكلينت_يرورس_ميثود_نوت_الويد": "lazr.restfulclient.errors.MethodNotAllowed",
    "لازر_ريستفولكلينت_يرورس_نوت_فاوند": "lazr.restfulclient.errors.NotFound",
    "لازر_ريستفولكلينت_يرورس_وناوثوريزيد": "lazr.restfulclient.errors.Unauthorized",
    "لازر_ريستفولكلينت_يرورس_ونيكسبيكتيد_ريسبونس_خطأ": "lazr.restfulclient.errors.UnexpectedResponseError",
}

LAZR_RESTFULCLIENT_CONSTS = {
    "لازر_ريستفولكلينت_اوثوريز_وث_سيستيم_ويد_كونسومير_KEY_فورمات": "lazr.restfulclient.authorize.oauth.SystemWideConsumer.KEY_FORMAT",
    "لازر_ريستفولكلينت_اوثوريز_وث_كريدينتيالس_FILE_فيرسيون": "lazr.restfulclient.authorize.oauth.CREDENTIALS_FILE_VERSION",
    "لازر_ريستفولكلينت_ريساورك_ريستفول_أساس_JSON_MEDIA_TYPE": "lazr.restfulclient.resource.RestfulBase.JSON_MEDIA_TYPE",
}

IMPORT_MODULES = ['lazr', 'lazr.config.interfaces', 'lazr.restfulclient.authorize', 'lazr.restfulclient.authorize.oauth', 'lazr.restfulclient.errors', 'lazr.restfulclient.resource']
IMPORT_CHECK = r"(?<![\w.])(?:lazr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAZR_RESTFULCLIENT_HELP = [
    "# lazr_restfulclient - مكتبة lazr للغة APL",
]

_LAZR_RESTFULCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lazr_restfulclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAZR_RESTFULCLIENT_CONSTS:
        return LAZR_RESTFULCLIENT_CONSTS[word]
    if word in LAZR_RESTFULCLIENT_FUNCS:
        return LAZR_RESTFULCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAZR_RESTFULCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAZR_RESTFULCLIENT_TOKEN.sub(_lazr_restfulclient_replace, text)
