# SKT PC Security Server

Django REST Framework 기반 PC 보안 점검 관리 서버

## 빠른 시작

### 1. 가상환경 생성 및 활성화
```bash
cd server
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. 의존성 설치
```bash
pip install -r requirements.txt
```

### 3. 데이터베이스 마이그레이션
```bash
cd skt_pc_security
python manage.py migrate
```

### 4. 관리자 계정 생성
```bash
python manage.py createsuperuser
```

### 5. 개발 서버 실행
```bash
python manage.py runserver
```

서버: http://localhost:8000
관리자: http://localhost:8000/admin/

## API 엔드포인트

### 인증 (Auth)
| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/api/v1/auth/register/` | PC 등록 및 JWT 발급 |
| POST | `/api/v1/auth/token/refresh/` | 토큰 갱신 |

### 보안 점검 (Security)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/v1/security/history/` | 점검 이력 조회 |
| POST | `/api/v1/security/history/` | 점검 결과 제출 |
| GET | `/api/v1/security/statistics/` | 통계 조회 |

### 게시판 (Board)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/v1/board/posts/` | 게시글 목록 |
| POST | `/api/v1/board/posts/` | 게시글 작성 |
| GET | `/api/v1/board/posts/{id}/` | 게시글 상세 |
| POST | `/api/v1/board/posts/{id}/replies/` | 댓글 작성 |

### 콘텐츠 (Content)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/v1/content/announcements/` | 공지사항 목록 |
| GET | `/api/v1/content/news/` | 뉴스 목록 |

### 정책 (Policies)
| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/v1/policies/software/` | 허용 소프트웨어 목록 |
| GET | `/api/v1/policies/settings/` | 클라이언트 설정 |

## 환경 변수

`.env` 파일을 `skt_pc_security/` 디렉토리에 생성:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## 프로젝트 구조

```
server/
├── requirements.txt
└── skt_pc_security/
    ├── manage.py
    ├── config/
    │   ├── settings/
    │   │   ├── base.py
    │   │   └── development.py
    │   ├── urls.py
    │   └── wsgi.py
    ├── api/
    │   └── v1/
    │       └── urls.py
    ├── apps/
    │   ├── accounts/     # 사용자/PC 관리
    │   ├── security/     # 점검 결과 관리
    │   ├── board/        # 게시판
    │   ├── content/      # 공지/뉴스
    │   └── policies/     # 정책 관리
    └── common/
        ├── pagination.py
        └── permissions.py
```
