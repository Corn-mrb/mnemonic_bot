# 🔐 BIP-0039 니모닉 검색 봇

Discord에서 BIP-0039 니모닉 단어를 검색하는 봇입니다.

## ✨ 기능

- **숫자 검색**: 번호로 단어 검색 (1~2048)
- **영어 검색**: 영어 단어로 검색
- **한글 검색**: 한글 단어로 검색

## 📦 설치

### 1. 의존성 설치

```bash
pip3 install -r requirements.txt
```

### 2. 환경변수 설정

```bash
cp .env.example .env
nano .env
```

`.env` 파일에 Discord 봇 토큰 입력:
```
DISCORD_TOKEN=your_discord_bot_token_here
BOT_PREFIX=!
```

### 3. 봇 실행

```bash
python3 bot.py
```

### 백그라운드 실행

```bash
nohup python3 bot.py > bot.log 2>&1 &
```

## 🎮 사용법

| 명령어 | 설명 |
|--------|------|
| `!니모닉 20` | 20번 단어 검색 |
| `!니모닉 angle` | 영어로 검색 |
| `!니모닉 각오` | 한글로 검색 |
| `!니모닉도움` | 도움말 |

### 단축 명령어

- `!ㄴㅁㄴ` - 니모닉 검색
- `!mn` - 니모닉 검색
- `!mnhelp` - 도움말

## 📁 파일 구조

```
mnemonic-bot/
├── bot.py           # 메인 봇 코드
├── data.py          # 니모닉 데이터 (2048개)
├── .env             # 환경변수 (비공개)
├── .env.example     # 환경변수 템플릿
├── .gitignore       # Git 제외 파일
├── requirements.txt # 의존성 목록
└── README.md        # 이 파일
```

## 🔧 관리 명령어

```bash
# 봇 상태 확인
ps aux | grep bot.py

# 로그 확인
tail -f bot.log

# 봇 종료
pkill -f bot.py

# 봇 재시작
pkill -f bot.py && nohup python3 bot.py > bot.log 2>&1 &
```

## 📜 라이센스

MIT License

## 🙏 참고

- [BIP-0039](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)
