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
```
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
```
from fastapi import APIRouter
router = APIRouter(prefix="/health", tags=["health"])

@router.get("/health")
def health():
    return {"status": "ok"}
```
## Dependencies
เป็นฟังก์ชันที่พร้อมให้ FastAPI เรียกฟังก์ชันนั้นก่อน แล้วส่งผลลัพธ์เข้ามาเป็น argument dependency ซ้อนกันได้
## Rate limit ง่าย
```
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
