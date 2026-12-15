# Lifespan Dependencies { #lifespan-dependencies }

startup पर एक बार संसाधन बनाने और उसे requests के बीच साझा करने के लिए `Depends(your_dependency, scope="lifespan")` का उपयोग करें। यह एक **lifespan dependency** है। इसकी value application के पूरे **lifespan** में, startup से shutdown तक उपलब्ध रहती है।

आप dependency को `def` या `async def` के साथ लिख सकते हैं। यदि संसाधन को cleanup की ज़रूरत नहीं है, तो उसे `return` करें। अन्यथा, उसे `yield` करें और cleanup को `yield` के बाद रखें। FastAPI उस cleanup को shutdown पर चलाता है।

इसके उपयोग के कुछ उदाहरण हैं:

* डेटाबेस कनेक्शन पूल।
* HTTP क्लाइंट।
* मशीन लर्निंग models।

## requests के बीच एक HTTP क्लाइंट साझा करें { #share-an-http-client-across-requests }

मान लीजिए कि आप चाहते हैं कि एक अपडेट चेकर FastAPI का नवीनतम संस्करण पढ़े और उपयोगकर्ता पढ़ सकें कि क्या बदला है। आप `/version` पर संस्करण को JSON के रूप में और `/release-notes` पर रिलीज़ नोट्स को टेक्स्ट के रूप में उपलब्ध करा सकते हैं। दोनों को GitHub से नवीनतम रिलीज़ चाहिए। एक HTTP क्लाइंट साझा करने से वे GitHub के साथ खुले कनेक्शनों का दोबारा उपयोग कर सकते हैं।

HTTP क्लाइंट को `uv add httpx2` के साथ install करें। इस उदाहरण को `main.py` के रूप में सहेजें और `uv run fastapi dev` चलाएँ।

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

नवीनतम संस्करण देखने के लिए [`/version`](http://127.0.0.1:8000/version) खोलें, फिर उस रिलीज़ के बारे में पढ़ने के लिए [`/release-notes`](http://127.0.0.1:8000/release-notes) खोलें।

### चुनें कि startup पर क्या चलेगा { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` FastAPI को startup पर एक बार `github_client()` कॉल करने के लिए कहता है। `async with` ब्लॉक क्लाइंट को खोलता है, और `yield` उसे requests के लिए उपलब्ध कराता है। shutdown पर ब्लॉक से बाहर निकलते समय क्लाइंट बंद हो जाता है। यदि आप [कई worker processes](../deployment/server-workers.md) चलाते हैं, तो हर worker का अपना क्लाइंट होता है।

एक lifespan dependency स्वयं अन्य lifespan dependencies पर निर्भर हो सकती है। यहाँ, `github_client()` को GitHub API URL चाहिए, इसलिए यह `github_api_url` को भी `scope="lifespan"` के साथ घोषित करता है। FastAPI पहले URL प्राप्त करता है और उसे `github_client()` को देता है।

दोनों *path operations*, `ReleaseDep` के माध्यम से `get_latest_release()` घोषित करते हैं। यह सामान्य dependency हर request पर रिलीज़ प्राप्त करने के लिए साझा क्लाइंट का उपयोग करती है, इसलिए नया प्रकाशित संस्करण ऐप को पुनः शुरू किए बिना दिखाई देता है।

किसी ज्ञात रिलीज़ के साथ दोनों routes का परीक्षण करने के लिए, [Lifespan Dependencies का परीक्षण](testing-lifespan.md) देखें।

### पूरे application के लिए एक dependency चलाएँ { #run-a-dependency-for-the-whole-application }

कभी-कभी आप startup पर कोई कार्य चलाना चाहते हैं, भले ही किसी endpoint को उसकी return value की ज़रूरत न हो। उदाहरण के लिए, [SQL ट्यूटोरियल](../tutorial/sql-databases.md#create-database-tables-on-startup) टेबल बनाने वाले function को application dependency के रूप में पंजीकृत करता है।

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI requests को संभालने से पहले टेबल बनाता है। यदि कार्य को cleanup की भी ज़रूरत है, तो वह `github_client()` की तरह ही `yield` का उपयोग कर सकता है।

डेटाबेस तक पहुँचने के लिए, आप requests के बीच एक इंजन या कनेक्शन पूल साझा कर सकते हैं। हर request को उसका अपना [डेटाबेस सेशन](../tutorial/sql-databases.md#create-a-session-dependency) दें ताकि वह अपने ट्रांज़ैक्शन को commit या roll back कर सके।

## शामिल किए गए routers और माउंट किए गए applications { #included-routers-and-mounted-applications }

`app.include_router()` से जोड़े गए routes मुख्य application का हिस्सा होते हैं। भले ही उनमें से केवल एक route किसी lifespan dependency का उपयोग करे, FastAPI application शुरू होने पर उसे इनिशियलाइज़ करता है।

एक [माउंट किए गए sub-application](sub-applications.md) का अपना lifespan होता है। मुख्य application को शुरू करने पर केवल मुख्य application का lifespan चलता है।

## lifespan context manager का उपयोग करें { #use-a-lifespan-context-manager }

FastAPI में startup और shutdown लॉजिक के लिए, ऊपर बताए गए अनुसार [lifespan dependencies](#share-an-http-client-across-requests) का उपयोग करने की अनुशंसा की जाती है। वे आपके *path operations* और अन्य dependencies को `Depends()` के माध्यम से उन संसाधनों का उपयोग करने देती हैं जिन्हें आप startup पर बनाते हैं।

FastAPI, Starlette के निचले स्तर के lifespan इंटरफ़ेस का भी समर्थन करता है। यदि आपके पास पहले से कोई lifespan हैंडलर है, या कोई लाइब्रेरी ऐसा हैंडलर प्रदान करती है, तो आप उस function को सीधे `FastAPI(lifespan=...)` में दे सकते हैं। नीचे दिए गए उदाहरण में, `@asynccontextmanager` आपको हैंडलर को `yield` वाले async function के रूप में लिखने देता है।

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

इस उदाहरण में, `yield` से पहले का कोड model को `/predict` के लिए उपलब्ध कराता है। `yield` के बाद का कोड ऐप बंद होने पर models को हटा देता है।

इस उदाहरण को lifespan dependency में बदलने के लिए, `@asynccontextmanager` और उपयोग न किए गए `app` parameter को हटा दें। फिर function को [application dependency](#run-a-dependency-for-the-whole-application) के रूप में पंजीकृत करें।

## वैकल्पिक event (deprecated) { #alternative-events-deprecated }

`@app.on_event("startup")` और `@app.on_event("shutdown")` डेकोरेटर deprecated हैं। setup और cleanup को दो event हैंडलर से एक lifespan dependency में ले जाने के लिए, setup को `yield` से पहले और cleanup को उसके बाद रखें। यदि आप `FastAPI()` को कोई `lifespan` हैंडलर देते हैं, तो FastAPI deprecated event हैंडलर को छोड़ देता है।

## तकनीकी विवरण { #technical-details }

Application का startup और shutdown [ASGI Lifespan Protocol](https://asgi.readthedocs.io/en/latest/specs/lifespan.html) का हिस्सा हैं। आप [Starlette में lifespan हैंडलर](https://starlette.dev/lifespan/) के बारे में भी अधिक पढ़ सकते हैं।
