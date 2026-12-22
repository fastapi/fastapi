# Form Data { #form-data }

जब आपको JSON के बजाय form fields प्राप्त करने हों, तो आप `Form` का उपयोग कर सकते हैं।

/// note | नोट

forms का उपयोग करने के लिए, पहले [`python-multipart`](https://github.com/Kludex/python-multipart) install करें।

इसे अपने project में जोड़ें:

```console
$ uv add python-multipart
```

///

## `Form` Import करें { #import-form }

`fastapi` से `Form` import करें:

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## `Form` parameters परिभाषित करें { #define-form-parameters }

form parameters उसी तरह बनाएं जैसे आप `Body` या `Query` के लिए बनाते:

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

उदाहरण के लिए, OAuth2 specification का उपयोग जिन तरीकों से किया जा सकता है उनमें से एक में (जिसे "password flow" कहा जाता है) `username` और `password` को form fields के रूप में भेजना required है।

<dfn title="specification">spec</dfn> के अनुसार fields के नाम बिल्कुल `username` और `password` होने चाहिए, और उन्हें JSON नहीं, बल्कि form fields के रूप में भेजा जाना चाहिए।

`Form` के साथ आप वही configurations declare कर सकते हैं जो `Body` (और `Query`, `Path`, `Cookie`) के साथ करते हैं, जिसमें validation, examples, alias (जैसे `username` के बजाय `user-name`), आदि शामिल हैं।

/// note | नोट

`Form` एक class है जो सीधे `Body` से inherit करती है।

///

/// tip | टिप

form bodies declare करने के लिए, आपको स्पष्ट रूप से `Form` का उपयोग करना होगा, क्योंकि इसके बिना parameters को query parameters या body (JSON) parameters के रूप में समझा जाएगा।

///

## Boolean Form Fields { #boolean-form-fields }

HTML forms submit करते समय browsers unchecked checkboxes को छोड़ देते हैं। unchecked होने पर `False` प्राप्त करने के लिए `False` default वाला boolean form parameter declare करें:

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

एक checked checkbox अपनी value भेजता है, जो default रूप से `"on"` होती है। **FastAPI** `"on"` को `True` के रूप में स्वीकार करता है।

## "Form Fields" के बारे में { #about-form-fields }

HTML forms (`<form></form>`) आमतौर पर data को server पर भेजने के लिए उस data के लिए एक "special" encoding का उपयोग करते हैं, यह JSON से अलग होता है।

**FastAPI** यह सुनिश्चित करेगा कि उस data को JSON के बजाय सही जगह से पढ़ा जाए।

/// warning | form field में `Json`

JSON वाला form field भी form data ही होता है। यदि आप Pydantic के `Json[Item]` के साथ field declare करते हैं, तो **FastAPI** के form पढ़ने के बाद Pydantic उस field के text की parsing करता है। कोई browser CORS preflight के बिना दूसरे origin से form submit कर सकता है।

form field में Pydantic के `Json` की ज़रूरत बहुत कम पड़ती है, और हम यहाँ इसका उपयोग न करने की सलाह देते हैं। यदि form submit करने से data बदलता है, तो विचार करें कि आपका app cross-site request forgery (CSRF) को कैसे रोकता है।

///

/// note | तकनीकी विवरण

forms से आने वाला data आमतौर पर "media type" `application/x-www-form-urlencoded` का उपयोग करके encoded होता है।

लेकिन जब form में files शामिल होती हैं, तो इसे `multipart/form-data` के रूप में encoded किया जाता है। files को handle करने के बारे में आप अगले chapter में पढ़ेंगे।

OpenAPI में multipart form का वर्णन करने के लिए आप `Form(media_type="multipart/form-data")` का उपयोग कर सकते हैं। form parameters या models को मिलाते समय इसे एक parameter पर सेट करना पर्याप्त है।

अगर आप इन encodings और form fields के बारे में अधिक पढ़ना चाहते हैं, तो [`POST` के लिए <abbr title="Mozilla Developer Network - मोज़िला डेवलपर नेटवर्क">MDN</abbr> web docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST) देखें।

///

/// warning | चेतावनी

आप एक *path operation* में कई `Form` parameters declare कर सकते हैं, लेकिन आप साथ में ऐसे `Body` fields declare नहीं कर सकते जिन्हें आप JSON के रूप में प्राप्त करने की उम्मीद करते हैं, क्योंकि request में body `application/json` के बजाय `application/x-www-form-urlencoded` का उपयोग करके encoded होगी।

यह **FastAPI** की limitation नहीं है, यह HTTP protocol का हिस्सा है।

///

## Recap { #recap }

form data input parameters declare करने के लिए `Form` का उपयोग करें।
