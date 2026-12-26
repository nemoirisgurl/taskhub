# Day 1
## REST 
REST (Representational State Transfer) คือการออกแบบ API รอบ resource (เช่น /tasks) และ method ที่บอกการกระทำ

## HTTP Method
1. GET ทำหน้าที่เรียกดูข้อมูล
2. POST ทำหน้าที่สร้างข้อมูลชุดใหม่
3. PUT ทำหน้าที่เพิ่มข้อมูลในชุดเดิม
4. PATCH ทำหน้าที่แก้ไขข้อมูลในชุดเดิม
5. DELETE ทำหน้าที่ลบข้อมูลด้วยเงื่อนไขต่างๆ

## Status Code
1. 1XX Informational (บอกข้อมูลเบื้องต้น) 
2. 2XX Success เข่น 200 OK, 201 Created, 204 No Content 
3. 3XX Redirection (ถูกย้ายหรือเปลี่ยนเส้นทาง) เข่น
4. 4XX Client Error เข่น 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable Entity (ไม่ผ่าน pydantic), Too Many Requests
5. 5XX Server Error เช่น 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavaliable, 504 Gateway Timeout


# Day 2

## Pydantic
Pydantic เป็นไลบรารี่ที่สร้าง model ที่สามารถกำหนดประเภทของแต่ละ field ได้<br>
**วิธีการสร้าง model**
``` python
from pydantic import BaseModel, Field

class Model(BaseModel):
    field1: type1 = Field([ตัวเลือก])
    field2: type2 = Field([ตัวเลือก])
    field3: type3 = Field([ตัวเลือก])
    .
    .
    .
```
## ตัวเลือกของ `Field()` ใน Pydantic v2

### ค่าเริ่มต้น

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `default` | ค่าเริ่มต้น (ถ้าไม่ใส่ ถือว่า field บังคับ) | `Field(default=1)` |
| `default_factory` | ฟังก์ชันสร้างค่าเริ่มต้นใหม่ทุกครั้ง ใช้กับ list/dict | `Field(default_factory=list)` |
| `validate_default` | ตรวจค่า default ด้วย | `Field(default="x", validate_default=True)` |

### ข้อจำกัดของตัวเลข

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `gt` | มากกว่า (>) | `Field(gt=0)` |
| `ge` | มากกว่าหรือเท่ากับ (>=) | `Field(ge=1)` |
| `lt` | น้อยกว่า (<) | `Field(lt=100)` |
| `le` | น้อยกว่าหรือเท่ากับ (<=) | `Field(le=5)` |
| `multiple_of` | ต้องหารด้วยค่านี้ลงตัว | `Field(multiple_of=5)` |
| `allow_inf_nan` | อนุญาต `inf` / `nan` ใน float หรือไม่ | `Field(allow_inf_nan=False)` |
| `max_digits` | จำนวนหลักสูงสุดของ Decimal | `Field(max_digits=10)` |
| `decimal_places` | ทศนิยมสูงสุดของ Decimal | `Field(decimal_places=2)` |

### ข้อจำกัดของข้อความและ collection

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `min_length` | ความยาวขั้นต่ำ (str, list, set, bytes) | `Field(min_length=1)` |
| `max_length` | ความยาวสูงสุด | `Field(max_length=100)` |
| `pattern` | regex ที่ต้องตรง (ใช้กับ str) | `Field(pattern=r"^[a-z]+$")` |
| `strict` | ไม่แปลงชนิดให้ (เช่น `"1"` เป็น int ไม่ได้) | `Field(strict=True)` |

### ชื่อ alias และการแปลงชื่อ

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `alias` | ชื่อที่ใช้ทั้งตอนรับเข้าและส่งออก | `Field(alias="dueDate")` |
| `validation_alias` | ชื่อที่ใช้เฉพาะตอนรับเข้า | `Field(validation_alias="due_date")` |
| `serialization_alias` | ชื่อที่ใช้เฉพาะตอนส่งออก | `Field(serialization_alias="dueDate")` |

### เอกสาร (แสดงใน Swagger UI)

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `title` | ชื่อของ field | `Field(title="ชื่องาน")` |
| `description` | คำอธิบาย | `Field(description="หัวข้อของ task")` |
| `examples` | รายการค่าตัวอย่าง | `Field(examples=["ซื้อนม"])` |
| `deprecated` | ทำเครื่องหมายว่าเลิกใช้ | `Field(deprecated=True)` |
| `json_schema_extra` | เพิ่มข้อมูลลงใน JSON Schema เอง | `Field(json_schema_extra={"x-note": "..."})` |

### พฤติกรรมตอนส่งออกและอื่น ๆ

| ตัวเลือก | ความหมาย | ตัวอย่าง |
| --- | --- | --- |
| `exclude` | ไม่รวม field นี้ตอน `model_dump()` | `Field(exclude=True)` |
| `frozen` | ห้ามแก้ค่าหลังสร้าง object | `Field(frozen=True)` |
| `repr` | แสดงใน `repr()` หรือไม่ | `Field(repr=False)` |
| `discriminator` | ระบุ field แยกชนิดสำหรับ Union | `Field(discriminator="kind")` |
| `union_mode` | วิธีจับคู่ชนิดของ Union (`smart`, `left_to_right`) | `Field(union_mode="left_to_right")` |
| `fail_fast` | หยุดตรวจเมื่อเจอ item แรกที่ผิด (list, set, tuple) | `Field(fail_fast=True)` |
| `init` | รวมใน `__init__` ของ dataclass หรือไม่ | `Field(init=False)` |
| `init_var` | เป็น init-only variable ของ dataclass | `Field(init_var=True)` |
| `kw_only` | บังคับส่งแบบ keyword ใน dataclass | `Field(kw_only=True)` |

## curl
curl คือเครื่องมือบน terminal สำหรับส่ง request ไปยังเซิร์ฟเวอร์และดูผลตอบกลับ 
```
curl [ตัวเลือก] URL
```

| ตัวเลือก | ความหมาย | ตัวอย่าง |
|-------|---------|--------|
|-X | กำหนด HTTP method | -X DELETE |
|-H	|เพิ่ม header	|-H "Content-Type: application/json"|
|-d	|ส่ง body (ถ้าใช้แล้ว curl เปลี่ยนเป็น POST ให้เอง)	|-d '{"title":"ซื้อนม"}'|
|-i	|แสดง response header รวมกับ body	| curl -i URL
|-I	|ส่ง HEAD แล้วแสดงเฉพาะ header	|curl -I URL
|-v	|แสดงรายละเอียดทั้ง request และ response (ใช้ debug)|	curl -v URL|
|-s	|เงียบ ไม่แสดง progress bar|	curl -s URL|
|-o |ไฟล์	บันทึก body ลงไฟล์|	-o out.json|
|-L	|ตาม redirect (3xx)	|curl -L URL|
|-u	|basic auth	|-u user:pass|
|-w	|พิมพ์ข้อมูลหลังจบ เช่น status code	|-w "%{http_code}\n"|
|-G	|ส่งข้อมูลจาก -d เป็น query string	|--data-urlencode|	เข้ารหัสค่าก่อนส่ง	ใช้กับ -G และ form
|-F	|ส่งแบบ multipart (อัปโหลดไฟล์) | 	-F "file=@a.png"|

# Day 4

## Routers
เป็นวิธีการจัดกลุ่ม endpoint ตามหน้าที่
ตัวอย่าง
``` python
from fastapi import APIRouter
router = APIRouter(prefix="/health", tags=["health"])

@router.get("/health")
def health():
    return {"status": "ok"}
```
## Dependencies
เป็นฟังก์ชันที่พร้อมให้ FastAPI เรียกฟังก์ชันนั้นก่อน แล้วส่งผลลัพธ์เข้ามาเป็น argument dependency ซ้อนกันได้
## Rate limit ง่าย
``` python
import time
from collections import defaultdict, deque

from fastapi import HTTPException, Request, status

WAIT_TIME = 60  # seconds
MAX_REQUESTS = 10

_hits: dict[str, deque[float]] = defaultdict(deque)

async def rate_limit(request: Request):
    ip = request.client.host if request.client else "unknown"
    now = time.monotonic()
    hits = _hits[ip]

    # ทิ้งเวลาของ request ที่เก่าเกินช่วงนับ
    while hits and now - hits[0] > WAIT_TIME:
        hits.popleft()

    if len(hits) >= MAX_REQUESTS:
        retry_after = int(WAIT_TIME - (now - hits[0])) + 1
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests",
            headers={"Retry-After": str(retry_after)},
        )

    hits.append(now)

```

# Day 5
## ORM (Object-Relational Mapping) 
เป็น layer แปลงคลาสหรือ object ให้เป็น table ทำให้ไม่ต้องเขียน SQL เองกือบทั้งหมด
```
# SQL ตรง ๆ
cursor.execute("SELECT * FROM task WHERE done = ? LIMIT ?", (False, 20))

# ORM
session.exec(select(Task).where(Task.done == False).limit(20)).all()
```


|งาน|โค้ด|
|-------|---------|
|ดึงด้วย id	|session.get(Task, task_id) (คืน None ถ้าไม่พบ)|
|ดึงหลายแถว	|session.exec(select(Task)).all()|
|กรอง	|select(Task).where(Task.done == False)|
|แบ่งหน้า	|.offset(skip).limit(limit)|
|สร้าง	|session.add(task) → session.commit() → session.refresh(task)|
|แก้	|แก้ attribute → session.add(task) → commit() → refresh()|
|ลบ	|session.delete(task) → session.commit()|

## SQLModel
คือไลบรารีที่รวม Pydantic (validation) กับ SQLAlchemy (ORM) เข้าด้วยกัน เขียนคลาสเดียวใช้ได้ทั้งเป็นตารางและเป็น schema
``` python
# app/models.py
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field

class Task(SQLModel, table=True):          # table=True ทำให้เป็นตารางจริง
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(index=True, max_length=100)
    description: str | None = None
    priority: int = Field(default=1, ge=1, le=5)
    done: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
```

## Engine และ Session
### Engine
เป็นตัวจัดการการเชื่อมต่อกับฐานข้อมูล
### Session
"หน่วยงาน" หนึ่งชุดที่คุยกับฐานข้อมูล สร้างใหม่ ทุก request และปิดเมื่อจบ
``` python
# app/database.py
from sqlmodel import Session, create_engine

DATABASE_URL = "sqlite:///./taskhub.db" #โฟลเดอร์ที่รันคำสั่ง
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}) # True เมื่อไม่ใช้ SQLite

def get_session():
    with Session(engine) as session:
        yield session
```

## Alembic
บันทึกประวัติการเปลี่ยนตารางเป็นไฟล์ migration
``` bash
alembic init alembic                                      # สร้างโครงครั้งแรก
alembic revision --autogenerate -m "create task table"   # สร้างไฟล์ migration จากความต่างของ models
alembic upgrade head                                      # รัน migration ทั้งหมดถึงล่าสุด
alembic downgrade -1                                      # ย้อนกลับ 1 ขั้น
alembic current / alembic history                         # ดูสถานะและประวัติ
```

``` python
#แก้ใน alembic/env.py เพื่อให้ autogenerate เห็นตารางของเรา 
from sqlmodel import SQLModel
import app.models                    # ต้อง import ไม่งั้นไม่เห็นตาราง ได้ migration ว่าง
target_metadata = SQLModel.metadata
```
``` ini
#ตั้ง URL ฐานข้อมูล
sqlalchemy.url = sqlite:///./taskhub.db
```

# Day 6
## OAuth2 และ JWT: การยืนยันตัวตนใน FastAPI

### ทำไมต้องมี Authentication

HTTP ไม่จำว่า request ก่อนหน้าเป็นใคร ทุก request จึงต้องบอกตัวเองใหม่ทุกครั้ง

| แนวทาง | วิธีทำงาน | ข้อจำกัด |
| --- | --- | --- |
| Session | เซิร์ฟเวอร์เก็บสถานะ ส่ง session id ให้ client ผ่าน cookie | เซิร์ฟเวอร์ต้องจำสถานะทุกคน ขยายหลายเครื่องยาก |
| Token (JWT) | เซิร์ฟเวอร์ออกบัตรที่มีข้อมูลและลายเซ็น client ส่งมาทุกครั้ง | เพิกถอนก่อนหมดอายุได้ยาก ต้องตั้งอายุสั้น |

โปรเจกต์ TaskHub ใช้ token เพราะ API เรียกใช้จากหลาย client ได้ง่าย

**แยก 2 คำนี้ให้ชัด**
- Authentication: คุณคือใคร ตอบ 401 เมื่อยังพิสูจน์ไม่ได้
- Authorization: คุณทำสิ่งนี้ได้หรือไม่ ตอบ 403 หรือ 404 (โปรเจกต์นี้เลือก 404 เพื่อไม่เปิดเผยว่า task นั้นมีอยู่)

### OAuth2 คืออะไร

OAuth2 เป็นมาตรฐานที่กำหนดว่า client จะขอ token จากเซิร์ฟเวอร์ยืนยันตัวตนอย่างไร และใช้ token เข้าถึง resource อย่างไร

| บทบาท | ในโปรเจกต์นี้ |
| --- | --- |
| Resource owner (เจ้าของข้อมูล) | ผู้ใช้ที่มีอีเมลและรหัสผ่าน |
| Client (แอปที่ขอเข้าถึง) | Swagger UI, curl, แอปหน้าบ้าน |
| Authorization server (ออก token) | `POST /auth/login` |
| Resource server (ให้บริการข้อมูล) | `/tasks`, `/auth/me` |

**Password flow** (ที่เราใช้) ให้ client ส่ง username และ password ไปแลก token โดยตรง เหมาะกับแอปที่เราเป็นเจ้าของทั้งสองฝั่ง OAuth 2.1 ไม่แนะนำกับแอปของบุคคลที่สาม ซึ่งควรใช้ Authorization Code flow แทน

**ฝั่ง FastAPI**
- `OAuth2PasswordRequestForm` อ่าน `username` และ `password` จาก form data จึงต้องส่งด้วย `-d` ไม่ใช่ JSON
- `OAuth2PasswordBearer(tokenUrl="auth/login")` อ่าน header `Authorization: Bearer <token>` และบอก Swagger ว่าต้อง login ที่ไหน

### ขั้นตอนทั้งหมด

```text
1. Client ส่ง POST /auth/login พร้อม username (อีเมล) และ password
2. Server ค้นอีเมลในฐานข้อมูล แล้วตรวจ password กับ hashed_password
3. ถ้าถูกต้อง Server สร้าง JWT ที่มี sub = user_id และ exp = เวลาหมดอายุ แล้วเซ็นด้วย SECRET_KEY
4. Server ตอบ {"access_token": "...", "token_type": "bearer"}
5. Client แนบ header Authorization: Bearer <token> ทุก request
6. Server ตรวจลายเซ็นและเวลาหมดอายุ แล้วได้ user_id
7. get_current_user ส่ง user_id เข้า endpoint
```

| ขั้น | ฟังก์ชันในโปรเจกต์ |
| --- | --- |
| 2 | `verify_password` (`app/security.py`) |
| 3 | `create_access_token` (`app/security.py`) |
| 6 | `decode_token` (`app/security.py`) |
| 7 | `get_current_user` (`app/deps.py`) |

### โครงสร้าง JWT

JWT มี 3 ส่วนคั่นด้วย `.`

```text
eyJhbGciOiJIUzI1NiJ9 . eyJzdWIiOiIxIiwiZXhwIjoxNzY1... . SflKxwRJSMeKKF2QSc...
      header                   payload                          signature
```

| ส่วน | เก็บอะไร | อ่านได้ไหม |
| --- | --- | --- |
| Header | ชนิด token และอัลกอริทึม (`HS256`) | ได้ (base64) |
| Payload | claims เช่น `sub`, `exp` | **ได้** ใครก็ถอดอ่านได้ |
| Signature | ลายเซ็นจาก header + payload ด้วย `SECRET_KEY` | ใช้ตรวจ ไม่ใช่อ่าน |

**จุดสำคัญ:** JWT ไม่ได้เข้ารหัสข้อมูล แต่ป้องกันการแก้ไข ถ้าแก้ `sub` จาก `1` เป็น `5` ลายเซ็นจะไม่ตรงและ `jwt.decode` จะ raise error

**Claims ที่ใช้บ่อย**
- `sub` (subject): ใครเป็นเจ้าของ token ตามมาตรฐานต้องเป็นสตริง
- `exp` (expiration): เวลาหมดอายุ `jwt.decode` ตรวจให้อัตโนมัติ
- `iat` (issued at): เวลาที่ออก (โปรเจกต์นี้ไม่ได้ใส่)

### โค้ดในโปรเจกต์

```python
# สร้าง token: ตอน login
payload = {"sub": str(user_id), "exp": now + timedelta(minutes=30)}
token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

# ตรวจ token: ทุก request ที่ต้องยืนยันตัวตน
payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])  # error ถ้าปลอมหรือหมดอายุ
user_id = int(payload["sub"])
```

- **ทำไมต้องส่ง `algorithms=[...]`:** กันการโจมตีที่ header ถูกเปลี่ยนอัลกอริทึม ต้องระบุให้ชัดเสมอ
- **ทำไม `decode_token` คืน `int`:** `get_current_user` ส่ง `user_id` ให้ router ได้ทันที router ไม่ต้องรู้โครงสร้าง JWT

### ข้อควรระวังด้านความปลอดภัย

| ประเด็น | สิ่งที่ควรทำ |
| --- | --- |
| `SECRET_KEY` รั่ว | ใครมีค่านี้ออก token ปลอมได้ ห้าม commit และห้ามวางในแชท |
| Token ถูกขโมย | ตั้ง `exp` สั้น (15-30 นาที) เพราะเพิกถอน JWT ก่อนหมดอายุทำได้ยาก |
| ข้อมูลใน payload | อย่าใส่รหัสผ่านหรือข้อมูลอ่อนไหว เพราะอ่านได้ |
| ส่งผ่าน HTTP | ใช้ HTTPS เสมอ ไม่งั้น token ถูกดักได้ |
| ข้อความ login ผิด | ตอบ "Invalid email or password" เหมือนกันทั้งสองกรณี |
| Token หมดอายุ | ใช้ refresh token (แบบฝึกเสริม Day 6) ที่อายุยาวกว่า |

### ข้อผิดพลาดที่พบบ่อย

| ข้อความ | ความหมาย |
| --- | --- |
| `Not authenticated` | ไม่มี header `Authorization` (ยังไม่ได้กด Authorize) |
| `Invalid or expired token` | token ผิดรูปแบบ หมดอายุ หรือ `SECRET_KEY` ไม่ตรงกับตอนออก |
| `Invalid email or password` | อีเมลหรือรหัสไม่ตรง |
| 422 ที่ login | ส่งเป็น JSON แทน form หรือขาด `username` / `password` |

### ประเด็นที่มักสับสน

- **`username` ใน OAuth2 คืออีเมล:** เป็นชื่อ field มาตรฐาน ไม่ได้หมายความว่าต้องมี username จริง
- **login สำเร็จแต่ endpoint ยังตอบ 401:** endpoint อาจยังใช้ `verify_api_key` หรือยังไม่ได้ใช้ `get_current_user`
- **ปุ่ม "Try it out" ที่ login ไม่เก็บ token:** ต้องกด **Authorize** ที่มุมขวาบน
- **token เก่าใช้ไม่ได้หลังเปลี่ยน `SECRET_KEY`:** เพราะลายเซ็นไม่ตรงกับค่าใหม่

# Day 7
## func.count()
เปรียบเทียบกับ COUNT(*)

## Middleware
เป็นส่วนที่ทำงานกับทุก request ใช้กับ logging, จับเวลา และเพิ่ม header
```python
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    response.headers["X-Process-Time"] = f"{duration:.6f}"
    return response

```

## Async VS Sync
async def จะเป็นฟังก์ชันที่สามารถรอ object หรือข้อมูลจากภายนอกก็ไปทำอย่างอื่นได้ ในขณะที่ def จะเป็นฟังก์ชันที่ต้องใช้ object หรือข้อมูลจากภายนอกจึงจะทำงานได้
```python
@app.get("/slow")
async def slow():
    await asyncio.sleep(1)
    return {"message" : "done"}

@app.get("/slow-sync")
def slow():
    time.sleep(1)
    return {"message" : "done"}
```


## BackgroundTasks
เป็นงานที่ทำหลังส่ง response กลับไปแล้ว เหมาะกับงานสั้นที่ไม่ต้องรอผลลัพธ์ เช่น ส่งอีเมลต้อนรับ
ในขณะที่ def จะเป็นฟังก์ชันที่ต้องใช้ object หรือข้อมูลจากภายนอกจึงจะทำงานได้
```python
@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(data: UserCreate, background_tasks: BackgroundTasks, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == data.email)).first()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    user = User(email=data.email, hashed_password=hash_password(data.password))
    session.add(user)
    session.commit()
    session.refresh(user)

    background_tasks.add_task(send_welcome_email, user.email)
    return user
```

# Day 8
 ## Pytest
 เป็น library ที่ใช้ในการทดสอบระบบและ API ที่สามารถกำหนดให้ไม่กระทบกับ db จริงได้

### Fixtures
เป็น object ที่กำหนดฐานข้อมูลสำหรับการทดลองและ override dependency
```python
@pytest.fixture(name="session") # สร้าง Session การทดลอง
def session_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

@pytest.fixture(name="client") # สร้าง TestClient
def client_fixture(session: Session):
    _hits.clear()
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()
    _hits.clear()
    
@pytest.fixture(name="auth_headers") # สร้าง Authorization Header ทดลอง (การจัดการอำนาจ)
def auth_headers_fixture(client: TestClient):
    email, password = "haha@email.com", "string123"
    
    r = client.post("/auth/register", json={"email": email, "password": password}) 
    assert r.status_code == 201, r.text
    
    r = client.post("/auth/login", data={"username": email, "password": password})
    assert r.status_code == 200, r.text

    return {"Authorization": f"Bearer {r.json()['access_token']}"}
```

### ตัวอย่างของ pytest
```python
def test_me_returns_current_user(client, auth_headers):
    r = client.get("/auth/me", headers=auth_headers) 
    assert r.status_code == 200                          
    assert r.json()["email"] == "haha@email.com"


def test_me_without_token_returns_401(client):
    assert client.get("/auth/me").status_code == 401
```

```python
def test_add_another_task_returns_201(client, auth_headers):
    title, description, priority = "Test2", "For testing", 5
    
    r = client.post("/tasks", json={"title": title, "description": description, "priority": priority}, headers=auth_headers)
    assert r.status_code == 201
    
def test_same_task_returns_409(client, auth_headers):
    title, description, priority = "Test", "For testing", 1

    payload = {"title": title, "description": description, "priority": priority}
    first = client.post("/tasks", json=payload, headers=auth_headers)
    assert first.status_code == 201

    duplicate = client.post("/tasks", json=payload, headers=auth_headers)
    assert duplicate.status_code == 409
```
### @pytest.mark.parametrize
ใช้รันทดสอบฟังก์ชันเดียวซ้ำหลายครั้ง โดยส่งข้อมูลแต่ละชุดให้พารามิเตอร์ payload


```python
@pytest.mark.parametrize(
    "payload",
    [
        {"title": "", "description": "Invalid title", "priority": 1},
        {"title": "A" * 101, "description": "Title is too long", "priority": 1},
        {"title": "Invalid priority", "description": "Too low", "priority": 0},
        {"title": "Invalid priority", "description": "Too high", "priority": 6},
    ],
    ids=["empty-title", "long-title", "priority-too-low", "priority-too-high"],
)
```

# Day 9
## .env
เป็น file ที่เก็บ secrets และ url ที่เชื่อมต่อกับระบบ มักเป็นความลับ และไม่ถูก commit ลง git

## Docker
เป็นอุปกรณ์ที่ช่วยทำให้เราสามารถรันแอปได้ทุกที่ก็ต่อเมื่อมี Docker (Container)
### Dockerfile 
คือสูตรสำหรับ สร้าง image หนึ่งตัว ว่าจะเริ่มจาก base image อะไร ติดตั้งอะไร copy โค้ดอะไรเข้าไป และรันคำสั่งอะไรตอนเริ่ม
```Dockerfile
FROM python:3.13-slim 
# Environment Image

RUN apt-get update && apt-get install -y  --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*
    # อัพเดทระบบ

WORKDIR /app 
# ไปยัง directory 
COPY requirements.txt . 
# copy ไฟล์/Folder 
RUN pip install -r requirements.txt
# ติดตั้ง dependency
COPY . .
# copy ไฟล์/Folder

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
# run app
```
### docker-compose.yml 
ไฟล์สำหรับ รันและจัดการหลาย container พร้อมกัน ว่ามี service อะไรบ้าง ต่อกันอย่างไร ใช้ volume อะไร ตั้ง environment อะไร และเริ่มตามลำดับไหน
```docker-compose.yml
services:
  db:
    image: postgres:16-alpine
    environment:  
      POSTGRES_USER: taskhub
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: taskhub
    volumes:
      - db_data:/var/lib/postgresql/data        # ข้อมูลอยู่รอดหลังรีสตาร์ท
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U taskhub -d taskhub"]
      interval: 5s
      timeout: 3s
      retries: 10
    restart: unless-stopped
  
  api:
    build: .
    env_file: .env
    environment: 
      DATABASE_URL: postgresql+psycopg://taskhub:${POSTGRES_PASSWORD}@db:5432/taskhub
    command: sh -c "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

volumes:
  db_data:
```