# extra · 词频统计 HTTP 接口（FastAPI）

把 `wordfreq.py` 的词频统计函数（`w01` 里的 `count_words` / `top_words`）做成 HTTP 接口：发一段英文文本，返回出现次数最多的前 N 个词。

对应冲刺计划 D4–D5，包含参数校验、400/422 区分和 pytest 测试。

## 文件

| 文件 | 说明 |
|---|---|
| `wordfreq.py` | 词频核心逻辑（从 `w01` 拷入并改名，供接口导入；`python wordfreq.py` 仍可当命令行用） |
| `app.py` | FastAPI 应用：`/health` 与 `/analyze` |
| `test_app.py` | pytest 测试 5 条：健康检查、正常统计、空文本 400、`n` 过大/过小 422 |
| `README.md` | 本文件 |

## 接口

| 方法 | 路径 | 请求体 | 成功返回 |
|---|---|---|---|
| GET | `/health` | 无 | `{"status": "ok"}` |
| POST | `/analyze` | `{"text": "...", "n": 10}` | `{"top": [["单词", 次数], ...]}` |

请求体字段：

- `text`：必填，字符串；英文文本，大小写不敏感、自动去标点
- `n`：可选，整数，`1 ≤ n ≤ 100`，默认 `10`

排序规则：次数从多到少；次数相同按单词字母升序。停用词（the / a / is 等）**不过滤**，正常参与计数。

### 示例

`POST /analyze`：

```json
{"text": "the quick brown fox the fox", "n": 3}
```

返回 `200`：

```json
{"top": [["fox", 2], ["the", 2], ["brown", 1]]}
```

不传 `n`（默认 10）：

```json
{"text": "the fox the"}
```

返回 `200`：

```json
{"top": [["the", 2], ["fox", 1]]}
```

### 失败情况：400 与 422

| 情况 | 状态码 | 返回体 |
|---|---|---|
| `text` 为空串或全是空白（如 `"   "`） | **400** | `{"detail": {"code": "EMPTY_TEXT", "message": "text 不能为空"}}` |
| 缺 `text` 字段 | **422** | `{"detail": [{"type": "missing", ..., "msg": "Field required"}]}` |
| `n` 不在 1–100（如 `0`、`1000`） | **422** | `{"detail": [{"msg": "Input should be less than or equal to 100", ...}]}` |
| `n` 不是整数（如 `"abc"`） | **422** | `{"detail": [{"msg": "Input should be a valid integer, ..."}]}` |

- **422**：由 Pydantic 在进入函数前自动拦截（缺字段、类型错、数值越界），`analyze()` 不执行，返回 FastAPI 默认的 `detail` 列表
- **400**：形态没问题但内容违反业务规则（空文本），由函数体 `raise HTTPException(status_code=400, ...)` 抛出，统一成 `{"code", "message"}` 结构

## 启动

环境：DL313（fastapi 0.168.3 / uvicorn 0.58.0 / pydantic 2.14.4 / pytest 9.2.0 / httpx 0.28.1）。换环境时：

```bash
pip install fastapi uvicorn pydantic pytest httpx
```

在 `extra/wordfreq-api` 目录下启动：

```bash
uvicorn app:app --reload
```

- `app:app` = `app.py` 里的 `app` 对象
- `--reload`：改代码后自动重启（开发用）

打开 <http://127.0.0.1:8000/docs>，点 **Try it out** 可直接发请求测试。

Git Bash / Linux / macOS 也可以 curl：

```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "the quick brown fox the fox", "n": 3}'
```

## 运行测试

不需要先启动 uvicorn（`TestClient` 在进程内直接调用 `app`）。在 `extra/wordfreq-api` 目录下：

```bash
python -m pytest -q
```

输出 `5 passed` 即全部通过。

| 用例 | 断言 |
|---|---|
| `test_health` | `GET /health` → 200 且返回 `{"status": "ok"}` |
| `test_analyze_ok` | 正常文本 + `n=3` → 200 且 `top == [["fox", 2], ["the", 2], ["brown", 1]]` |
| `test_analyze_empty_text` | 全是空格 → 400 且 `detail.code == "EMPTY_TEXT"` |
| `test_n_too_large` | `n=1000` → 422 |
| `test_n_too_small` | `n=0` → 422 |

## 实现要点

- `wordfreq.py` 保留 `if __name__ == "__main__"` 守卫，被 import 时不会执行命令行逻辑
- `AnalyzeRequest(BaseModel)` 定义请求体；`n: int = Field(10, ge=1, le=100)` 只约束数值范围，`text` 不设 `min_length`，空文本留给函数体返回 400
- `if not request.text.strip(): raise bad_request("EMPTY_TEXT", "text 不能为空")` 统一 400 错误格式
- `top_words` 返回的是 `(单词, 次数)` 元组列表，`app.py` 里用循环拼成 `[[单词, 次数], ...]` 再返回；写成 `[[w, c] for w, c in rows]` 等价
- 测试用 `fastapi.testclient.TestClient`，请求体用 `json=` 传字典（不是 `data=`）
