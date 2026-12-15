# सख्त Content-Type जाँच { #strict-content-type-checking }

default रूप से, **FastAPI** request body को JSON के रूप में केवल तभी parse करता है जब `Content-Type` header JSON को दर्शाता हो, उदाहरण के लिए `application/json`।

/// warning | Pydantic का `Json` type

request data के लिए Pydantic के `Json` type का उपयोग करने से बचें।

JSON request body के लिए, जिस type की आप अपेक्षा करते हैं उसे सीधे declare करें, उदाहरण के लिए `Item`। body type को Pydantic के `Json[Item]` में न लपेटें।

वह type Pydantic से validation के दौरान string या bytes से JSON decode करने को कहता है। इस तरह declare किया गया endpoint `strict_content_type=True` होने पर भी `text/plain` के रूप में भेजे गए JSON को स्वीकार कर सकता है।

browser बिना CORS preflight के एक origin से दूसरे origin पर plain-text request भेज सकता है। endpoint स्थिति बदल सकता है, भले ही browser भेजने वाले पेज को response पढ़ने से रोक दे।

///

## CSRF जोखिम { #csrf-risk }

सख्त content-type जाँच JSON endpoints को **cross-site request forgery (CSRF)** से बचाने में मदद करती है, जब कोई app `localhost` या किसी internal network पर चलती है और बिना authentication के उस network से आने वाली requests पर भरोसा करती है।

## उदाहरण हमला { #example-attack }

कल्पना करें कि आप एक local AI agent चलाने का तरीका बनाते हैं।

यह यहाँ एक API प्रदान करता है

```
http://localhost:8000/v1/agents/multivac
```

यहाँ एक frontend भी है

```
http://localhost:8000
```

/// tip | सुझाव

ध्यान दें कि दोनों का host समान है।

///

फिर frontend का उपयोग करके आप AI agent से अपनी ओर से काम करवा सकते हैं।

क्योंकि यह **स्थानीय रूप से** चल रहा है, और खुले internet पर नहीं है, आप **कोई authentication setup न करने** का निर्णय लेते हैं, बस local network तक access पर भरोसा करते हुए।

फिर आपके users में से कोई इसे install करके locally चला सकता है।

फिर वे कोई malicious website खोल सकते हैं, जैसे कुछ इस तरह

```
https://evilhackers.example.com
```

और वह malicious website `Blob` body के साथ `fetch()` का उपयोग करके local API पर requests भेजती है

```
http://localhost:8000/v1/agents/multivac
```

इस उदाहरण में, request में कोई `Content-Type` header या अन्य headers नहीं हैं जो CORS preflight trigger करें। local API बिना credentials के requests स्वीकार करती है क्योंकि वह local network से होने वाले access पर भरोसा करती है।

फिर malicious website local AI agent से user के ex-boss को गुस्से भरे messages भेजवा सकती है... या उससे भी बुरा। 😅

## खुला Internet { #open-internet }

अगर आपकी app खुले internet पर है, तो आप "network पर भरोसा" नहीं करेंगे और किसी को भी बिना authentication के privileged requests भेजने नहीं देंगे।

Attackers सीधे आपकी API पर requests भेजने के लिए script चला सकते हैं, browser interaction की कोई जरूरत नहीं, इसलिए आप शायद पहले से ही किसी भी privileged endpoints को secure कर रहे होंगे।

ऊपर दिया गया उदाहरण इस बात पर निर्भर करता है कि local network ही app की एकमात्र सुरक्षा है।

## Content-Type के बिना Requests की अनुमति देना { #allowing-requests-without-content-type }

अगर आपको ऐसे clients को support करना है जो `Content-Type` header नहीं भेजते, तो आप `strict_content_type=False` set करके strict checking disable कर सकते हैं:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

इस setting के साथ, जिन requests में `Content-Type` header नहीं होगा, उनकी body JSON के रूप में parse की जाएगी, जो FastAPI के पुराने versions जैसा ही व्यवहार है।

/// note | नोट

यह व्यवहार और configuration FastAPI 0.132.0 में जोड़ा गया था।

///
