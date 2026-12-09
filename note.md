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

