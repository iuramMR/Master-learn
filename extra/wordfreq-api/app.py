from fastapi import FastAPI
from pydantic import BaseModel
from wordfreq import count_words, top_words

app = FastAPI()


class AnalyzeRequest(BaseModel):
    text: str
    n: int = 10


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/analyze')
def analyze(request: AnalyzeRequest):
    counter = count_words(request.text)
    rows = top_words(counter, request.n)
    tmp = []
    for word, count in rows:
        tmp.append([word, count])
    return {'top': tmp}

