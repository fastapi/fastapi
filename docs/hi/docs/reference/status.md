# Status Codes

आप `fastapi` से `status` मॉड्यूल को import कर सकते हैं:

```python
from fastapi import status
```

`status` सीधे Starlette द्वारा उपलब्ध कराया जाता है।

इसमें integer status codes के साथ नामित constants (variables) का एक समूह होता है।

उदाहरण के लिए:

* 200: `status.HTTP_200_OK`
* 403: `status.HTTP_403_FORBIDDEN`
* आदि।

यह आपके app में integer status codes को याद रखे बिना, नाम के लिए autocompletion का उपयोग करके HTTP (और WebSocket) status codes को जल्दी एक्सेस करने के लिए सुविधाजनक हो सकता है।

इसके बारे में अधिक पढ़ें: [Response Status Code के बारे में FastAPI docs](https://fastapi.tiangolo.com/tutorial/response-status-code/)।

## उदाहरण

```python
from fastapi import FastAPI, status

app = FastAPI()


@app.get("/items/", status_code=status.HTTP_418_IM_A_TEAPOT)
def read_items():
    return [{"name": "Plumbus"}, {"name": "Portal Gun"}]
```

::: fastapi.status
