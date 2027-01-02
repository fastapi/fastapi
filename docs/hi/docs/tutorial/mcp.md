# MCP - Model Context Protocol { #mcp-model-context-protocol }

आप अपने **FastAPI** एप्लिकेशन में एक **MCP सर्वर** जोड़ सकते हैं।

## MCP क्या है? { #what-is-mcp }

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) AI एप्लिकेशन को किसी सर्वर द्वारा उपलब्ध कराए गए **tools** खोजने और उनका उपयोग करने देता है।

उदाहरण के लिए, यदि आपका एक ऑनलाइन स्टोर है, तो आप स्टॉक की जाँच करने वाले Python function को एक tool बना सकते हैं।

एक AI सहायक (जैसे Codex/ChatGPT या Claude) उस tool को कॉल करके ऐसे प्रश्न का उत्तर दे सकता है: "क्या हमारे पास स्टॉक में plumbus है?"

## MCP समर्थन के साथ FastAPI install करें { #install-fastapi-with-mcp-support }

[FastMCP](https://gofastmcp.com/) शामिल करने के लिए **FastAPI** को `mcp` extra के साथ install करें।

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## एक MCP सर्वर बनाएँ { #create-an-mcp-server }

निम्नलिखित कोड के साथ `main.py` नाम की एक file बनाएँ।

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` `/mcp` पर एक **FastMCP** सर्वर बनाता है।

`@mcp.tool` डेकोरेटर `get_stock` को एक tool के रूप में उपलब्ध कराता है। FastMCP, function की docstring और type annotations का उपयोग करके क्लाइंट को बताता है कि tool क्या करता है और कौन-से arguments लेता है।

## इसे आज़माएँ { #try-it-out }

अपना ऐप हमेशा की तरह चलाएँ।

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

**Streamable HTTP** का उपयोग करके किसी MCP क्लाइंट को `http://127.0.0.1:8000/mcp` से कनेक्ट करें।

आप इसे [FastMCP CLI](https://gofastmcp.com/docs/cli/client) के साथ आज़मा सकते हैं। उसी directory में एक और टर्मिनल खोलें और उपलब्ध tools की सूची देखें।

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

अब `item=plumbus` के साथ `get_stock` को कॉल करें।

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## अपने API में उसी function का उपयोग करें { #use-the-same-function-in-your-api }

ऐसे सरल functions के लिए जो dependencies का उपयोग नहीं करते, आप उसी function को एक MCP tool और एक *path operation function* के रूप में उपयोग कर सकते हैं।

इस उदाहरण में, हम `get_stock` में `@app.get()` जोड़ते हैं और `app.mcp("/assistant")` के साथ MCP सर्वर का path बदलते हैं।

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

अब आप अपने ब्राउज़र में [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) खोलकर `5` देख सकते हैं।

अपने MCP क्लाइंट से tool को कॉल करने के लिए, नए URL `http://127.0.0.1:8000/assistant` का उपयोग करें।

*path operation* [इंटरैक्टिव API दस्तावेज़ों](http://127.0.0.1:8000/docs) में दिखाई देता है। MCP क्लाइंट सीधे MCP सर्वर से tool खोजते हैं।

## Dependencies और प्रमाणीकरण { #dependencies-and-authentication }

/// warning | चेतावनी

Default रूप से, MCP सर्वर तक पहुँच रखने वाला कोई भी व्यक्ति उसके tools को कॉल कर सकता है।

FastAPI dependencies, जिनमें [global dependencies](dependencies/global-dependencies.md) भी शामिल हैं, **MCP tools पर लागू नहीं होतीं**। उदाहरण के लिए, FastAPI dependency के साथ `GET /items/{item}/stock` के लिए प्रमाणीकरण अनिवार्य करने पर भी `get_stock` tool MCP क्लाइंट के लिए खुला रहता है।

यदि आप किसी parameter को केवल FastAPI के `Depends()` के साथ घोषित करते हैं, तो FastMCP उसे ऐसे argument के रूप में उपलब्ध करा सकता है जिसे MCP क्लाइंट प्रदान कर सके। उदाहरण के लिए, ऐसा उस dependency के साथ हो सकता है जो [वर्तमान उपयोगकर्ता प्राप्त करती है](security/get-current-user.md)।

///

अपने MCP सर्वर को सुरक्षित करने के लिए, `app.mcp(auth=...)` के साथ उसे बनाते समय एक [FastMCP प्रमाणीकरण प्रदाता](https://gofastmcp.com/docs/servers/auth/authentication) पास करें।

### उसी dependency function का उपयोग करें { #use-the-same-dependency-function }

[FastMCP का अपना `Depends()` है](https://gofastmcp.com/docs/servers/dependency-injection)। आप इसे `MCPDepends` के रूप में इम्पोर्ट कर सकते हैं और उसी `Annotated` type में FastAPI के `Depends()` के साथ उपयोग कर सकते हैं।

उदाहरण के लिए, आप `get_inventory()` नाम की dependency से अपने स्टोर की इन्वेंटरी प्राप्त कर सकते हैं।

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

जब आप *path operation* को कॉल करते हैं, तो FastAPI `Depends(get_inventory)` का उपयोग करता है। जब आप tool को कॉल करते हैं, तो FastMCP `MCPDepends(get_inventory)` का उपयोग करता है।

दोनों ही मामलों में, क्लाइंट केवल `item` प्रदान करता है। `get_inventory()` की return value `stock` parameter में जाती है।

यदि आपकी dependency में [sub-dependencies](dependencies/sub-dependencies.md) हैं, तो सुनिश्चित करें कि FastAPI और FastMCP दोनों उन्हें भी resolve कर सकें।

## और जानें { #learn-more }

आप `app.mcp()` द्वारा लौटाए गए सर्वर का उपयोग अन्य MCP features, जैसे **resources** और **prompts**, जोड़ने के लिए कर सकते हैं। [FastMCP दस्तावेज़ों](https://gofastmcp.com/docs/servers/server) में और जानें।

## अपना ऐप डिप्लॉय करें { #deploy-your-app }

आप MCP सर्वर सहित [अपने **FastAPI** ऐप को डिप्लॉय कर सकते हैं](../deployment/index.md), ठीक किसी भी अन्य FastAPI ऐप की तरह।

यदि आप अपना ऐप किसी सार्वजनिक डोमेन पर डिप्लॉय करते हैं, तो `FASTAPI_PUBLIC_URL` को अपने ऐप के सार्वजनिक URL पर सेट करें, उदाहरण के लिए, `https://api.example.com`। इससे FastMCP उस होस्ट के लिए requests स्वीकार कर सकता है।

यदि आप [FastAPI Cloud](../deployment/fastapicloud.md) पर डिप्लॉय करते हैं, तो `FASTAPI_PUBLIC_URL` आपके लिए अपने-आप सेट हो जाता है।
