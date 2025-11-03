# 뉴스추천 실습 1팀입니다.

## 참가자:

- 남혜원, 서동옥, 신동원, 이현정, 이솔

# 깃 help! 🥺

https://milooy.wordpress.com/2017/06/21/working-together-with-github-tutorial/

- vs 확장자 추천:
  - gitLens
  - gitgraph

### 협업 약어

https://hidekuma.github.io/github/abbreviation/abbreviation/

- 우리도 이거 써보자!

## 작업 방식

디랙토리: {작업}/{초성\_작업명칭}/~

파일명: 기능명.ipynb 또는 기능명.py

ex) get_naver_news.ipynb 또는 get_daum_news.py, getNewsNaver.ipynb, callDataToFix.py

## commit message 방식

- 라벨:
  - add: 기능 추가 ex) @add 크롤링 newslist api
  - fix: 기능 수정 ex) @fix 크롤링 newslist api
  - error: 에러 있는 코드 ex) @error 크롤링 newslist api
  - end: 에러 있는 코드 수정 완료 ex) @end 크롤링 newslist api error
  - remove: 특정 내용 삭제 ex) @remove 크롤링 newslist api print
- 이슈:
  - Error: [발견된 commit 이름]: 에러내용 ex) Error: 0afdf55: 크롤링 newslist api error

## issues 와 PR 처리

### issues

- 발견한 에러 위치 및 에러 코드 업로드
- 어떤 문제든 공유
  -ex): naver 크롤링 이슈
  요청을 5000회를 3분 이내에 보내니 ip 차단된거 같아요!
  [Error code]

### PR(Pull Request)

- PR요청시 slack에 알리기 (알림 추가하고 싶네요 ㅠ)
- 1명이상 검토 받고 PR 병합 할것
  검토 해야하는 것:

  1. 병합되는 브랜치
  2. 코드 내용
  3. 수정되는 내용

  PR message는 어떤 파일이 어떻게 추가되거나 수정되었는지 간략히 적을것.

## 데이터 크롤링:

- 카테고리: 경제(금융)
- 매체: 네이버, 다음 + etc

# env

<!-- ![image](https://github.com/user-attachments/assets/543a43e1-e762-42d4-8976-687dc5e54b93) -->
<img src="https://github.com/user-attachments/assets/543a43e1-e762-42d4-8976-687dc5e54b93" width="80%" />

- Python version <3.11. \*
