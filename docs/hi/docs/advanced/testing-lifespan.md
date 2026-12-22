# Lifespan Dependencies की टेस्टिंग { #testing-lifespan-dependencies }

किसी lifespan dependency का उपयोग करने वाले *path operation* को टेस्ट करने के लिए, `with TestClient(app) as client` के अंदर request भेजें। ब्लॉक में प्रवेश करने पर startup चलता है। उससे बाहर निकलने पर cleanup चलता है।

उदाहरण के लिए, [Lifespan Dependencies](lifespan.md#share-an-http-client-across-requests) के `/version` और `/release-notes`, दोनों GitHub का उपयोग करते हैं। किसी ज्ञात रिलीज़ के साथ दोनों routes को ऑफ़लाइन टेस्ट करने के लिए साझा HTTP client को एक बार override करें।

## तय GitHub response के साथ टेस्ट करें { #test-with-a-fixed-github-response }

ऐप के HTTP client को एक `MockTransport` दें जो हर बाहर जाने वाली request के लिए `github_response()` को कॉल करे। यह function ज्ञात वर्शन और रिलीज़ नोट्स वाली रिलीज़ लौटाता है।

`main.py` के साथ उसी directory में एक खाली `__init__.py` और निम्नलिखित `test_main.py` रखें, ताकि टेस्ट `.main` से ऐप को इम्पोर्ट कर सके।

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

`uv run pytest` चलाएँ। FastAPI startup के समय lifespan dependencies खोजता है, इसलिए टेस्ट `with TestClient(app)` **में प्रवेश करने से पहले** `app.dependency_overrides[github_client]` सेट करता है। ब्लॉक के अंदर, दोनों requests टेस्ट रिलीज़ से वर्शन और नोट्स पढ़ती हैं। ब्लॉक से बाहर निकलने पर साझा HTTP client बंद हो जाता है। `finally` में [dependency override](testing-dependencies.md) हटाने से बाद के टेस्ट के लिए मूल dependency बहाल हो जाती है।

जो ऐप्स `FastAPI(lifespan=...)` को lifespan handler देते हैं, वे भी इसी `with TestClient(app)` पैटर्न का उपयोग करते हैं।
