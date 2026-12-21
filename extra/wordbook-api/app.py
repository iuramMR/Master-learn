from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
words = []

class WordRequest(BaseModel):
    word: str
    meaning: str


def bad_request(code, message):
    return HTTPException(status_code=400, detail={'code': code, 'message': message})

@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/words')
def add_word(request: WordRequest):
    word = request.word.strip().lower()
    meaning = request.meaning.strip()

    if not word:
        raise bad_request('EMPTY_WORD', 'word不能为空')
    if not meaning:
        raise bad_request('EMPTY_MEANING', 'meaning 不能为空')

    for item in words:
        if item['word'] == word:
            raise bad_request('WORD_EXISTS', 'word 已存在')

    words.append({"word": word, "meaning": meaning})
    return {"word": word, "meaning": meaning, "total": len(words)}

@app.get('/words')
def list_words():
    return {"words": words, "total": len(words)}