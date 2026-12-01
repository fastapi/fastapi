# Request Body की सीमाएँ { #request-body-limits }

कल्पना करें कि आपका ऐप छोटे JSON requests प्राप्त करता है, लेकिन आप उपयोगकर्ताओं को बड़ी files अपलोड करने की सुविधा भी देना चाहते हैं।

अपना `FastAPI` ऐप बनाते समय आप `max_body_size` को बाइट्स में सेट कर सकते हैं। फिर आप किसी `APIRouter` या किसी एक *path operation* के लिए अलग सीमा सेट कर सकते हैं।

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` ऐप की 1 MiB (`1024 * 1024` बाइट्स) की सीमा का उपयोग करता है।
* `POST /uploads/` router की 100 MiB की सीमा का उपयोग करता है।
* `POST /uploads/small` की अपनी 10 MiB की सीमा है।

## सीमा में क्या-क्या गिना जाता है? { #what-counts-toward-the-limit }

यह सीमा **पूरे request body** पर लागू होती है। अगर आप एक ही request में दो files अपलोड करते हैं, तो दोनों files, सभी form fields और multipart form को encode करने में इस्तेमाल हुए बाइट्स, सभी उसी एक सीमा में गिने जाते हैं। URL और request headers, body के बाहर होते हैं।

**FastAPI** पढ़े गए बाइट्स को गिनता है, भले ही क्लाइंट `Content-Length` header के बिना body को टुकड़ों में भेजे। अगर पढ़ते समय सीमा पार हो जाती है, तो FastAPI पढ़ना बंद कर देता है और, यदि response अभी शुरू नहीं हुआ है, तो HTTP **413 Content Too Large** response लौटाता है।

अगर आपका *path operation* खुद body पढ़ता है, तो वह FastAPI को कुल आकार पता चलने से पहले ही चलना शुरू कर सकता है। उदाहरण के लिए, अगर आप किसी अपलोड को अस्थायी file में स्ट्रीम कर रहे हैं, तो file प्रकाशित करने से पहले उसे पूरा पढ़ लें।

[`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) के साथ, किसी file का आकार बढ़ने पर उसे मेमोरी से डिस्क पर ले जाया जा सकता है। उसकी सामग्री फिर भी उसी सीमा में गिनी जाती है।

## किसी router के लिए default सेट करें { #set-a-default-for-a-router }

आप `include_router()` को भी `max_body_size` दे सकते हैं। शामिल किया गया router उस default का उपयोग करता है, जब तक कि वह अपनी सीमा घोषित न करे। कोई *path operation* हमेशा अपनी छोटी या बड़ी सीमा घोषित कर सकता है।

अगर आप `max_body_size` को उसकी default value `None` पर छोड़ते हैं, तो वह उस router या ऐप की सीमा अपनाता है जिसमें वह शामिल है। माउंट किए गए ऐप भी इसी तरह अपने पैरेंट ऐप की सीमा अपनाते हैं। अगर आप कहीं भी सीमा सेट नहीं करते हैं, तो FastAPI body के आकार को असीमित छोड़ देता है। बाइट्स की संख्या के लिए धनात्मक पूर्णांक का उपयोग करें, या केवल खाली body की अनुमति देने के लिए `0` का उपयोग करें।

/// note | body पढ़ने वाला middleware

अगर आपका middleware, FastAPI द्वारा किसी *path operation* को चुनने से पहले body पढ़ता है, तो उस पढ़ने पर ऐप की सीमा लागू होती है। ऊपर दिए गए उदाहरण में, `await request.body()` को कॉल करने वाला middleware किसी 2 MiB अपलोड को उस router तक पहुँचने से पहले ही अस्वीकार कर देगा जो 100 MiB की अनुमति देता है।

अगर middleware किसी माउंट किए गए ऐप को request भेजता है, तो उस माउंट किए गए ऐप की सीमा पहले से पढ़े गए बाइट्स पर भी लागू होती है।

अगर आपके middleware को उन अपलोड को पढ़ने की ज़रूरत है, तो ऐप की सीमा उनके लिए पर्याप्त बड़ी रखें और उन *path operations* पर छोटी सीमाएँ सेट करें जिन्हें उनकी ज़रूरत है।

///

## form fields और files के लिए सीमाएँ सेट करें { #set-limits-for-form-fields-and-files }

आप `form_limits` कॉन्फ़िगरेशन में form fields और files के लिए सीमाएँ सेट कर सकते हैं।

हर सेटिंग स्वतंत्र रूप से विरासत में मिलती है, इसलिए आप ऐप पर, किसी router पर, `include_router()` में या किसी एक *path operation* पर केवल उन्हीं सीमाओं को ओवरराइड कर सकते हैं जिन्हें बदलना चाहते हैं।

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` टेक्स्ट fields की अधिकतम संख्या सेट करता है। default 1,000 है।
* `max_files` किसी multipart form में files की अधिकतम संख्या सेट करता है। default 1,000 है।
* `max_part_size` प्रत्येक टेक्स्ट field का अधिकतम आकार बाइट्स में सेट करता है। default 1 MiB है। URL-encoded forms के लिए, Starlette encoded नाम और value को एक साथ गिनता है।

FastAPI किसी `Form`, `File` या `UploadFile` parameter के लिए request को पार्स करते समय ये सेटिंग्स Starlette को देता है। इसमें dependencies के parameters भी शामिल हैं। parser की सीमा पार होने पर HTTP 400 लौटाया जाता है। अपलोड की गई file की सामग्री सहित पूरे request को सीमित करने के लिए `max_body_size` का उपयोग करें।

अगर आप खुद किसी form को पार्स करते हैं, तो पहली `request.form()` कॉल में अपनी सीमाएँ दें। Starlette उस request पर पार्स किए गए form को कैश करता है।
