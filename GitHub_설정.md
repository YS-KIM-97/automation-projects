# MacBook (개발용)
## 1. Git 기본 설정 (최초 1회)
```
#bash

git --version
git config --global user.name  "YS-KIM-97"
git config --global user.email "rladudtmd8@gmail.com"
```
## 2. Github SSH 키 등록 (권장)
```
#bash

# 키 생성 (이미 있으면 생략)
ssh-keygen -t ed25519 -C "you@example.com"

# 공개키 출력 후 복사해서 GitHub > Settings > SSH keys에 등록
cat ~/.ssh/id_ed25519.pub

# GitHub 접속 확인
ssh -T git@github.com
```
- YS-KIM-97 SSH 키
- SHA256:hR0dEYbUVsETs96kxUdV6AE4BOVx/RKjI8DSe1yIuPY
## 3. 프로젝트를 Git으로 초기화
### a. 작업 루트 : ```~/Desktop/automation-projects```
```
#bash

cd ~/Desktop/automation-projects
git init
```
###  b. .gitignore 추가 (media/intermidiate 제외)
``` ~/Desktop/automation-projects/.gitignore```
``` 
#bash

# macOS
.DS_Store

# Python
__pycache__/
*.pyc

# Env
.env
venv/
*.venv/
.bgg-venv/
bgg-venv/

# Outputs / media
work/output/
work/input/driving/*.mp4
work/input/images/*

# Logs
logs/

```
# MacMini (서버용)
##
##
##