Last updated: 2026-12-05

# مكتبة lazr_restfulclient للغة APL

مكتبة lazr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lazr`.

## التثبيت

```
عمار مكتبة تحميل lazr_restfulclient
```

أو من داخل مشروعك:

```apl
استورد lazr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lazr`، فلازم تكون متسطبة:

```
pip install lazr.restfulclient
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 67، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لازر_إعداد_ينتيرفاسيس_إعداد_ستشيما_خطأ` | `lazr.config.interfaces.ConfigSchemaError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_إعداد_يرورس` | `lazr.config.interfaces.ConfigErrors` | دالة |
| `لازر_إعداد_ينتيرفاسيس_ريديفينيد_سيكتيون_خطأ` | `lazr.config.interfaces.RedefinedSectionError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_ريديفينيد_مفتاح_خطأ` | `lazr.config.interfaces.RedefinedKeyError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_نو_إعداد_خطأ` | `lazr.config.interfaces.NoConfigError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_نو_كاتيجوري_خطأ` | `lazr.config.interfaces.NoCategoryError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_ونكنون_سيكتيون_خطأ` | `lazr.config.interfaces.UnknownSectionError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_ونكنون_مفتاح_خطأ` | `lazr.config.interfaces.UnknownKeyError` | دالة |
| `لازر_إعداد_ينتيرفاسيس_ينفاليد_سيكتيون_اسم_خطأ` | `lazr.config.interfaces.InvalidSectionNameError` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير` | `lazr.restfulclient.authorize.BasicHttpAuthorizer` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير_اوثوريز_ريكويست` | `lazr.restfulclient.authorize.BasicHttpAuthorizer.authorizeRequest` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_باسيك_هتب_اوثوريزير_اوثوريز_سيسيون` | `lazr.restfulclient.authorize.BasicHttpAuthorizer.authorizeSession` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير` | `lazr.restfulclient.authorize.HttpAuthorizer` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير_اوثوريز_ريكويست` | `lazr.restfulclient.authorize.HttpAuthorizer.authorizeRequest` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_هتب_اوثوريزير_اوثوريز_سيسيون` | `lazr.restfulclient.authorize.HttpAuthorizer.authorizeSession` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_اوثوريز_ريكويست` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer.authorizeRequest` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_حمّل` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer.load` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_حمّل_فروم_مسار` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer.load_from_path` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_ساف` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer.save` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_O_اوث_اوثوريزير_ساف_إلى_مسار` | `lazr.restfulclient.authorize.oauth.OAuthAuthorizer.save_to_path` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين` | `lazr.restfulclient.authorize.oauth.AccessToken` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين_إلى_نص` | `lazr.restfulclient.authorize.oauth.AccessToken.to_string` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_اكسيس_توكين_فروم_نص` | `lazr.restfulclient.authorize.oauth.AccessToken.from_string` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_سيستيم_ويد_كونسومير` | `lazr.restfulclient.authorize.oauth.SystemWideConsumer` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_كونسومير` | `lazr.restfulclient.authorize.oauth.Consumer` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك` | `lazr.restfulclient.resource.Resource` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك_لب_جلب_باراميتير` | `lazr.restfulclient.resource.Resource.lp_get_parameter` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك_لب_جلب_ناميد_وبيراتيون` | `lazr.restfulclient.resource.Resource.lp_get_named_operation` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك_لب_ريفريش` | `lazr.restfulclient.resource.Resource.lp_refresh` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك_لب_قيم_فور` | `lazr.restfulclient.resource.Resource.lp_values_for` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريساورك_لب_يملك_باراميتير` | `lazr.restfulclient.resource.Resource.lp_has_parameter` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ريستفول_أساس` | `lazr.restfulclient.resource.RestfulBase` | دالة |
| `لازر_ريستفولكلينت_ريساورك_سكالار_قيمة` | `lazr.restfulclient.resource.ScalarValue` | دالة |
| `لازر_ريستفولكلينت_ريساورك_سيرفيك_روت` | `lazr.restfulclient.resource.ServiceRoot` | دالة |
| `لازر_ريستفولكلينت_ريساورك_سيرفيك_روت_حمّل` | `lazr.restfulclient.resource.ServiceRoot.load` | دالة |
| `لازر_ريستفولكلينت_ريساورك_سيرفيك_روت_هتب_فاكتوري` | `lazr.restfulclient.resource.ServiceRoot.httpFactory` | دالة |
| `لازر_ريستفولكلينت_ريساورك_كوليكتيون` | `lazr.restfulclient.resource.Collection` | دالة |
| `لازر_ريستفولكلينت_ريساورك_كوليكتيون_ويث_مفتاح_باسيد_لوكوب` | `lazr.restfulclient.resource.CollectionWithKeyBasedLookup` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ناميد_وبيراتيون` | `lazr.restfulclient.resource.NamedOperation` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف` | `lazr.restfulclient.resource.HostedFile` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_احذف` | `lazr.restfulclient.resource.HostedFile.delete` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_افتح` | `lazr.restfulclient.resource.HostedFile.open` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير` | `lazr.restfulclient.resource.HostedFileBuffer` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير_أغلق` | `lazr.restfulclient.resource.HostedFileBuffer.close` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هوستيد_ملف_بوفير_اكتب` | `lazr.restfulclient.resource.HostedFileBuffer.write` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هيدير_ديكتيوناري` | `lazr.restfulclient.resource.HeaderDictionary` | دالة |
| `لازر_ريستفولكلينت_ريساورك_هيدير_ديكتيوناري_جلب` | `lazr.restfulclient.resource.HeaderDictionary.get` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ينتري` | `lazr.restfulclient.resource.Entry` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ينتري_لب_احذف` | `lazr.restfulclient.resource.Entry.lp_delete` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ينتري_لب_ريفريش` | `lazr.restfulclient.resource.Entry.lp_refresh` | دالة |
| `لازر_ريستفولكلينت_ريساورك_ينتري_لب_ساف` | `lazr.restfulclient.resource.Entry.lp_save` | دالة |
| `لازر_ريستفولكلينت_يرورس_HTTP_خطأ` | `lazr.restfulclient.errors.HTTPError` | دالة |
| `لازر_ريستفولكلينت_يرورس_باد_ريكويست` | `lazr.restfulclient.errors.BadRequest` | دالة |
| `لازر_ريستفولكلينت_يرورس_بريكونديتيون_فيليد` | `lazr.restfulclient.errors.PreconditionFailed` | دالة |
| `لازر_ريستفولكلينت_يرورس_خطأ_فور` | `lazr.restfulclient.errors.error_for` | دالة |
| `لازر_ريستفولكلينت_يرورس_ريسبونس_خطأ` | `lazr.restfulclient.errors.ResponseError` | دالة |
| `لازر_ريستفولكلينت_يرورس_ريستفول_خطأ` | `lazr.restfulclient.errors.RestfulError` | دالة |
| `لازر_ريستفولكلينت_يرورس_سيرفير_خطأ` | `lazr.restfulclient.errors.ServerError` | دالة |
| `لازر_ريستفولكلينت_يرورس_كريدينتيالس_خطأ` | `lazr.restfulclient.errors.CredentialsError` | دالة |
| `لازر_ريستفولكلينت_يرورس_كريدينتيالس_ملف_خطأ` | `lazr.restfulclient.errors.CredentialsFileError` | دالة |
| `لازر_ريستفولكلينت_يرورس_كلينت_خطأ` | `lazr.restfulclient.errors.ClientError` | دالة |
| `لازر_ريستفولكلينت_يرورس_كونفليكت` | `lazr.restfulclient.errors.Conflict` | دالة |
| `لازر_ريستفولكلينت_يرورس_ميثود_نوت_الويد` | `lazr.restfulclient.errors.MethodNotAllowed` | دالة |
| `لازر_ريستفولكلينت_يرورس_نوت_فاوند` | `lazr.restfulclient.errors.NotFound` | دالة |
| `لازر_ريستفولكلينت_يرورس_وناوثوريزيد` | `lazr.restfulclient.errors.Unauthorized` | دالة |
| `لازر_ريستفولكلينت_يرورس_ونيكسبيكتيد_ريسبونس_خطأ` | `lazr.restfulclient.errors.UnexpectedResponseError` | دالة |
| `لازر_ريستفولكلينت_اوثوريز_وث_سيستيم_ويد_كونسومير_KEY_فورمات` | `lazr.restfulclient.authorize.oauth.SystemWideConsumer.KEY_FORMAT` | ثابت |
| `لازر_ريستفولكلينت_اوثوريز_وث_كريدينتيالس_FILE_فيرسيون` | `lazr.restfulclient.authorize.oauth.CREDENTIALS_FILE_VERSION` | ثابت |
| `لازر_ريستفولكلينت_ريساورك_ريستفول_أساس_JSON_MEDIA_TYPE` | `lazr.restfulclient.resource.RestfulBase.JSON_MEDIA_TYPE` | ثابت |
