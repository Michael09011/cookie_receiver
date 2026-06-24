# 📋 Cookie Receiver (쿠키 수집기)

사용자 세션 식별 및 디버깅을 위해 전달되는 HTTP 쿠키 데이터를 지정된 로그 파일에 기록하고 관리하는 웹 애플리케이션 서비스입니다.

## ✨ 주요 기능

- **쿠키 데이터 로깅:** GET 또는 POST 요청을 통해 전달되는 쿠키(세션 ID 등) 값을 실시간으로 수집합니다.
- **클라이언트 정보 기록:** 데이터를 전송한 대상의 IP 주소, User-Agent, 요청 시각을 함께 기록하여 직관적인 분석을 지원합니다.
- **텍스트 기반 저장:** 별도의 무거운 데이터베이스 없이 가벼운 텍스트 로그 파일(`log.txt`) 시스템을 활용합니다.

## 🛠️ 개발 환경 및 요구사항

- **언어:** PHP 7.x / 8.x 이상 선호
- **웹 서버:** Apache 또는 Nginx
- **권한:** 로그 파일 생성을 위한 디렉터리 쓰기(`write`) 권한 필요

## 🚀 설치 및 사용 방법

### 1. 소스 코드 배치

웹 서버의 루트 디렉터리(예: `/var/www/html/`) 또는 원하는 하위 경로에 수집기 스크립트(`index.php` 또는 `receiver.php`)를 배치합니다.

### 2. 권한 설정 (Linux 환경)

스크립트가 실행되면서 같은 디렉터리에 `log.txt` 파일을 자동으로 생성하고 기록할 수 있도록 해당 디렉터리의 권한을 조정합니다.

Bash

```
# 웹 서버 사용자(예: www-data)에게 쓰기 권한 부여
chown -R www-data:www-data /var/www/html/cookie-receiver/
chmod 755 /var/www/html/cookie-receiver/
```

### 3. 데이터 전송 포맷 (API 예시)

수집기는 인자값으로 `cookie` 파라미터를 받아 처리합니다.

- **GET 방식 예시:**

  HTTP

  ```
  GET http://your-server.com/receiver.php?cookie=session_id_value HTTP/1.1
  ```

- **POST 방식 예시:**

  HTTP

  ```
  POST http://your-server.com/receiver.php HTTP/1.1
  Content-Type: application/x-www-form-urlencoded
  
  cookie=session_id_value
  ```

## 📂 로그 저장 형식

데이터가 수집되면 `log.txt` 파일에 아래와 같은 포맷으로 누적 기록됩니다.

Plaintext

```
[2026-06-25 12:34:56] IP: 192.168.1.50
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
Cookie Data: PHPSESSID=cnlqf7fqb8ci6cjm4qon2mg5b0
--------------------------------------------------
```

## ⚠️ 주의 사항 및 보안 권장사항

1. **외부 노출 제한:** 본 도구는 디버깅 및 분석 목적으로 설계되었습니다. 외부 접근이 불필요한 경우 IP 화이트리스트 설정을 통해 인가된 사용자만 접근할 수 있도록 통제하세요.
2. **로그 파일 보호:** `log.txt` 파일이 웹 브라우저에서 직접 주소창 입력을 통해 열리지 않도록 `.htaccess` 등을 이용해 접근을 제한하는 것이 안전합니다.