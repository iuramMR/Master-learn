from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from wordfreq import count_words, top_words

app = FastAPI()


class AnalyzeRequest(BaseModel):
    text: str
    n: int = Field(10, ge=1, le=100)


def bad_request(code, message):
    return HTTPException(status_code=400, detail={"code": code, "message": message})

@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/analyze')
def analyze(request: AnalyzeRequest):
    if not request.text.strip():
        raise bad_request("EMPTY_TEXT", "text 不能为空")
    counter = count_words(request.text)
    rows = top_words(counter, request.n)
    tmp = []
    for word, count in rows:
        tmp.append([word, count])
    return {'top': tmp}

