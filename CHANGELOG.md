# CHANGELOG

## 2026-12-14
- main 게시마다 페이지 빌드와 깨진 링크, 빠진 그림을 검사 (.github/workflows/publish-qa.yml)
- 라이브에서 깨져 있던 그림 9장 복구: 영어 야놀자 4장(한국어 원본을 영어 이름으로 복사), 한국어 FAQ 5장(그림 경로만 실제 파일명에 맞춤) (images/yanolja-2fa-*, ko/faq/inventory-rate/channel-inventory-rate-setting.mdx)
- 미리보기 글꼴 복구 장치가 다른 글꼴로 바뀐 경우도 되돌리게 함 (scripts/keep_preview_font.py)
- 링크 미리보기 한글 글꼴 설정이 docs.json 에서 빠지면 main push 때 자동으로 되살리는 장치 추가. 2026-10-29 웹 편집기 게시 때 설정이 지워진 일이 있었음 (.github/workflows/keep-preview-font.yml, scripts/keep_preview_font.py, .claude/verify.json)

## 2026-12-03
- 인계 문서에 분석 도구 백로그 추가: 구글 애널리틱스 보류 사유와 다시 꺼낼 조건, Clarity 웹 설정 현황 (HANDOFF.md)

## 2026-12-01
- 영어판에 온다 로그인 2단계 인증 추가: 11-27 릴리스 노트 절과 FAQ 페이지 신규, 영어 메뉴 등록. 한국어 #117, #118 을 따라잡음, 용어 검사 term_coverage 실패 3건 해소 (en/release-notes/2026-11-27.mdx, en/faq/issue/onda-login-verification.mdx, docs.json)
- 문서 사이트(docs.vcms.io)에 Microsoft Clarity 연결, 클래리티 프로젝트 `zm8f1vbvq6`(회사 단체계정, 문서 전용) (docs.json)

## 2026-11-29
- 한국어 채널 동기화와 상품 삭제 페이지에 영어판과 같은 위치로 한국어 그림 1장씩 추가, 레포에 남아 있던 원본 재사용 (ko/distributions/channel-sync.mdx, ko/inventory-rate/package-stay.mdx)

## 2026-11-28
- 공개 이미지 49장의 개인정보와 타 업소 식별 정보(사람 이름, 이메일, 전화, 카드 끝자리, 예약 번호, 타 업소 이름·코드·주소, 헤더 계정 이니셜)를 단색 박스로 가린 -v2 새 파일로 교체하고 옛 파일과 같은 바이트 사본 59개 삭제, 참조는 이미지 줄만 교체 (images/*-v2.png, en/, ko/, IMAGES.md)
- 한국어 릴리스 노트 2026-08-20 의 중복 Info 박스 삭제, 영어판과 같아짐 (Dean 승인, ko/release-notes/2026-08-20.mdx, CLAUDE.md)
- 영어판을 한국어 11-27 웹 편집기 변경분에 맞춤: 릴리스 노트 2026-11-27 과 FAQ 네이버 예약자 정보 본인 인증 영어판 신규(그림은 한국어 원본의 영어 이름 사본 2장), 영어 메뉴 두 곳 등록(페이지 126:126), 11-09와 10-23 릴리스 노트의 NEW 태그를 한국어와 같게 제거 (en/release-notes/2026-11-27.mdx, en/faq/issue/naver-booking-info-verification.mdx, en/release-notes/2026-11-09.mdx, en/release-notes/2026-10-23.mdx, docs.json, images/naver-privacy-verification-kakao-message.png, images/naver-privacy-verification-link.png)
- 영어 페이지 10곳과 같은 위치에 한국어 그림 43장 추가(새 한국어 UI 캡처 40장, 기존 한국어 원본 3장). 개인정보와 다른 업소 정보는 블러. 동기화 중 화면, 채널 연결 상품 삭제 툴팁 2장은 VENDIT HOTEL 로 재현 불가라 뺌. IMAGES.md 재생성 (ko/accommodation/, ko/distributions/, ko/inventory-rate/ 의 10개 mdx, images/ko-*.png 40장, IMAGES.md, CLAUDE.md)
- 영어 릴리스 노트 2025-12-23 의 stop-sell, resume 를 Stop sell, Resume sell 로. 판매 재개는 Resume sell, 판매 중은 Open sell 로 구분 (2026-11-27 PM 결정) (en/release-notes/2025-12-23.mdx)
- 떠나요 채널 페이지에 "요금은 시즌/요금설정 금액보다 높게 올릴 수 없어요" 절과 설명 사진 추가, 한국어판과 영어판 같이 (ko/channels/ddananyo.mdx, en/channels/ddananyo.mdx, images/ddananyo-rate-cap.png, images/ddananyo-rate-cap-en.png, CLAUDE.md)
- 영어 릴리스 노트 2026-01-14 의 Open sell 을 Resume sell 로 (2026-11-27 PM 결정, 용어 커버리지 검사 통과용) (en/release-notes/2026-01-14.mdx)

## 2026-11-14
- 용어 커버리지 검사 오탐 68건 정리: 제품이 쓰는 대체 영어(Inclusion, Link, Map, Check-in/out), 글자만 같은 한국어(판매가 중지, 정해지고, 예약자), 복수형과 띄어쓰기 차이를 받게 하고 자가검사 17건 추가 (scripts/term_coverage.py)
- 검증 명령에 용어 커버리지 검사 추가 (.claude/verify.json)

## 2026-11-13
- 영어 FAQ 숙박업소 번역을 property 에서 accommodation 으로 (en/faq/inventory-rate/channel-inventory-rate-setting.mdx)
- 금칙어 검사에 제품 문구 예외 2개 추가: Inclusion fee, Extra guest charge (scripts/glossary_check.py)
- 아고다 채널 페이지 신규 등록 절에 입점 영상 추가, 한국어판과 영어판 따로. 영상 스냅샷 2편 등록 (ko/channels/agoda.mdx, en/channels/agoda.mdx, audit/supademo/, CLAUDE.md)
- 데모 용어 검사에 데모 단위 예외 추가: 아고다 입점 화면의 products 는 아고다 문구에 맞춘 것이라 허용 (scripts/demo_glossary_check.py)
- 검증 명령에 아고다 입점 영상 임베드 검사 추가 (.claude/verify.json)
- 아고다 안내에서 끝난 구독료 할인, 파트너십 혜택 문구와 ocid=29 YCS 등록 링크 삭제. 신규 등록은 VCMS 아고다 배너 경로로 안내, 검증 명령에 ocid 재유입 검사 추가 (ko, en 의 channels/agoda.mdx, faq/channels/agoda-signup-account-product.mdx, .claude/verify.json, CLAUDE.md)

## 2026-11-12
- 채널 연결 안내의 "숙소 코드" 를 제품 문구대로 "호텔 코드" 로, 영어판은 hotel code 로 (ko/channels/channel-setting.mdx, en/channels/channel-setting.mdx, CLAUDE.md)
- 아고다 안내의 "숙박업소 ID" 를 "아고다 호텔 코드" 로, 제품에서 사라진 "숙소 번호" 줄 삭제 (ko, en 의 channels/agoda.mdx, faq/channels/agoda-signup-account-product.mdx, channels/channel-setting.mdx, CLAUDE.md)

## 2026-11-11
- 온다 펜션 플러스를 ko, en 메뉴에 다시 넣고 검증 명령에 메뉴 검사 추가 (docs.json, .claude/verify.json, CLAUDE.md)
- 온다 펜션 플러스 페이지에 신규 요금제 확인 절과 요금설정 사진 추가 (ko/channels/onda-pension-plus.mdx, images/onda-pension-plus-new-rate.png, CLAUDE.md)
- 한국어 문서 24쪽의 낱말을 제품 용어로 맞춤: 판매중지 → 판매 중지, 업장 → 숙박업소, 마감 → 판매 중지, 매핑 → 상품 연결. 릴리스 노트는 그대로 (ko/, CLAUDE.md)

## 2026-11-10
- 푸시 전 검증 명령 추가: 트립닷컴 페이지에 새 절 제목이 있는지 확인 (.claude/verify.json)
- 트립닷컴 연결 전 예약을 예약 파일로 가져올 수 있다는 안내 추가, 벤디트 관리자 문의로 연결. 연동 유의사항의 "직접 관리가 필요합니다" 삭제 (ko/channels/tripdotcom.mdx, CLAUDE.md)

## 2026-09-19
- 행 참조 해석이 반쪽이었던 것 수정. 텍스트 행 뒤에 줄바꿈 없이 붙는 행을 놓쳐서 참조 44개 중 30개가 번호째 해시되고 있었다. 행을 앞에서부터 길이대로 읽는다. 지문 30개 재기록, 데모 변경은 없다 (scripts/supademo_audit.py, audit/supademo/)
- 스냅샷 확인에서 임베드를 못 받으면 exit 2, 데모가 바뀌면 exit 1 로 갈랐다. 네트워크가 한 번 흔들린 걸 변경으로 읽을 뻔했다 (scripts/supademo_audit.py)
- 녹화 뒤 슈파데모 편집 도구 추가. 인트로와 영상 스텝 삭제, 핫스팟 문구, 제목과 메타 설명을 에디터 화면 없이 내부 API 로 고치고 공개 임베드로 반영을 확인한다 (scripts/supademo_edit.py)
- steps 배열 추출을 raw_steps() 로 분리, 편집 도구가 같이 쓴다 (scripts/supademo_audit.py)
- 하네스 머리말의 낡은 규칙 둘 정정: 확정 Save 는 누른다(Dean 09-18), 녹화 단축키는 CDP 로 안 닿고 툴바 실클릭이 필요하다 (scripts/supademo_take.py)
- 판매 상태 데모를 영어, 한국어 둘 다 드래그판으로 다시 찍었다. 2번 스텝이 전체 객실 행에서 셀 드래그로 바뀌어 본문의 '좌우로 끌어' 설명과 맞는다. 4스텝, 영상 0 (en/distributions/usage.mdx, ko/distributions/usage.mdx, audit/supademo/)
- '판매 중지는 드래그가 안 된다' 는 틀렸다. 토글 가운데서, 꺼진 원본으로 끌어서 안 된 것이다. 핸들에서 켜진 원본으로 끌면 CDP 로도 된다 (HANDOFF.md)
- 한국어 판매 상태 iframe 높이 415px 고정을 영어판과 같은 비율 1.6 으로, Dean 승인 한 줄 (ko/distributions/usage.mdx, CLAUDE.md)
- 새 데모 제목과 메타 설명을 손으로 지정, 영어 제목 'VCMS stop sell change' 를 섹션 제목에 맞춰 'VCMS sell status change' 로 (audit/supademo/)
- 촬영 하네스의 저장 바 감지가 한국어 UI 를 못 잡던 것 수정, 드래그 조건 주석 (scripts/supademo_take.py)
- `--check` 가 트리에 쓰고 git checkout, git clean 으로 되돌리던 것을 임시 디렉터리 비교로 바꿨다. 커밋 전 새 스냅샷을 지우고 있었다 (scripts/supademo_audit.py)
- 문서에서 빠진 데모의 스냅샷을 지운다. 교체된 잔여 재고 데모 cmtyc75ri0hrxqme9293l1cf5 가 옛 embeddedIn 을 달고 남아 있었다 (scripts/supademo_audit.py, audit/supademo/)
- 스냅샷에 메타 설명 `metadesc` 추가. 한국어 판매 상태 데모 설명에 'sales management' 가 있었는데 아무 검사기도 못 봤다 (scripts/supademo_audit.py, audit/supademo/)
- 데모 용어 검사가 영어 원본 데모 7편을 문자열 0개로 통과시키던 것 수정, 번역본이 없으면 핫스팟 문구를 본다. 메타 설명도 검사한다. 144개에서 199개 (scripts/demo_glossary_check.py)
- 스냅샷이 매번 바뀌던 것 수정. 핫스팟 DOM 지문을 RSC 행 참조(`$1b`)로 해시하고 있었다. 행 번호는 페이로드 위치라서 데모가 그대로여도 밀린다. 데모 13편이 바뀐 것처럼 보였다 (scripts/supademo_audit.py)
- 임베드 파싱을 `self.__next_f.push` 조각별 json.loads 로 교체. 통째 치환은 이스케이프된 따옴표까지 풀어서 문자열 경계가 깨진다 (scripts/supademo_audit.py)
- 위 수정으로 핫스팟 지문 42개 재기록, 실제 데모 변경은 없다 (audit/supademo/)
- 한국어 판매 상태 데모를 새로 찍었다. 한국어도 판매 상태와 잔여 재고가 같은 데모를 쓰고 있었다. 영어판과 같은 4스텝 구성 (ko/distributions/usage.mdx, audit/supademo/)

## 2026-09-18
- 영어 판매 상태 데모를 새로 찍었다. 판매 상태와 잔여 재고 두 자리가 같은 데모를 쓰고 있었다. 잔여 재고 데모와 같은 4스텝 구성이고 영상 스텝은 없다 (en/distributions/usage.mdx, audit/supademo/)
- 영어 잔여 재고 데모 재촬영, 저장을 눌러서 적용된 화면과 컨페티까지 들어갔다. 영상 스텝은 안 쓴다 (en/distributions/usage.mdx)
- 슈파데모 스냅샷 갱신, 새 데모 하나 추가 (audit/supademo/)
- 3초를 넘는 영상 스텝 16개를 1초로 줄였다. 데모 6편, 최장 34.05초였다. 이제 문서에 박힌 데모 23편의 영상 스텝 31개가 전부 3초 이하다 (audit/supademo/)
- 스냅샷에 스텝 재생 길이 `sec` 추가. 이게 없어서 트림을 고쳐도 diff 가 조용했다 (scripts/supademo_audit.py)

## 2026-09-17
- 개인정보 동의서의 수집 항목을 현행 연동 채널로 교체, 한국어와 영어 양쪽 (ko/reference/personal-information-consent.mdx, en/reference/personal-information-consent.mdx)
- 동의서의 캠퍼레스트 항목을 화면 라벨과 같은 캠핑장 ID 로 정정, 호텔 코드가 아니다 (ko/reference/personal-information-consent.mdx, en/reference/personal-information-consent.mdx)
- sync 배너 캡처의 원인을 앱 버그로 정정, 번역 문제가 아니었다 (scripts/images_manifest.py)

## 2026-09-16
- 이용약관 논리 오류 4건 수정, 한국어 정본과 영어 양쪽 (ko/reference/terms-conditions.mdx, en/reference/terms-conditions.mdx)
- 영어 이용약관을 한국어 정본 전문 번역으로 교체, 요약본이라 제8조 회사의 의무가 없고 제8조부터 조 번호가 한 칸씩 밀려 있었다 (en/reference/terms-conditions.mdx)
- 캠핏 안내문에서 내가 지웠던 작은따옴표 2개 복원, 볼드는 닫는 ** 위치만 옮겨 살렸다 (ko/channels/camfit.mdx)
- 캠핏 제휴 옵션 절을 영어로 번역, ko 에만 있던 것 (en/channels/camfit.mdx)
- 상품 삭제 안내 캡처를 영어로 교체, 채널 매핑된 상품의 잠긴 휴지통과 툴팁 (images/en-pkg-delete.png)
- 다 찍은 pkg_delete.png 를 확인 대기 목록에서 제거, sync-banner 사유가 틀렸던 것 정정 (scripts/images_manifest.py)

## 2026-09-15
- 문서에 임베드된 Supademo 데모 23 편 스냅샷, git diff 가 변경 이력이 된다 (scripts/supademo_audit.py)
- 스냅샷 첫 기록 (audit/supademo/)
- 배포된 예약 목록 캡처에서 투숙객 이름 가림 (images/en-booking-status-filter.png)
- 예약 목록 Guest name 열을 통째로 가리는 규칙 추가 - 로마자 이름은 기존 규칙에 안 걸렸다 (scripts/capture_redacted.py)

## 2026-09-14
- 릴리즈노트 영어 캡처 12 장 (images/en-fixed-rate-protection.png 외 11 장)
- 현재 빌드와 다른 릴리즈노트 사진 17 장을 히스토리로 보존 처리, 재현 불가 10 장 기록 (scripts/images_manifest.py)
- 말풍선을 상자 위아래에도 붙일 수 있게, 상자 없이 말풍선만 그릴 수 있게 (scripts/annotate.py)
- 사이드바가 원래 없는 잘라낸 캡처 6 장을 검사 제외 (scripts/check_captures.py)
- 5월 15일 릴리즈노트 사진 3장 영어로 교체, 언어 선택, 객실 타입 최대값, 구독 안내 (images/en-260515-*.png)
- 1월 14일 슈파데모 임베드를 고정 415px 에서 비율 1.73 으로 교체 (en/release-notes/2026-01-14.mdx)
- 못 찍는 6장 사유 기록: 억 축약, 폰 합성 2장, 구독 취소, 드래그 2장 (scripts/images_manifest.py)
- 8월 20일 릴리즈노트 사진 3장, 8월 7일 4장을 영어 화면으로 교체 (images/en-260820-*.png, images/en-260807-*.png)
- 드래그 복사 2장과 예약 배수 비활성 1장은 재현 불가로 기록 (scripts/images_manifest.py)
- 스크롤로 가려진 항목 좌표에 블러가 찍혀 사이드바를 뭉개던 것 수정 (scripts/capture_redacted.py)
- 못 찍는 이유가 릴리즈노트 규칙에 덮이던 순서 수정 (scripts/images_manifest.py)
- 9월 3일 릴리즈노트 사진 11장을 영어 화면으로 교체, 한국어 말풍선을 영어로 다시 그렸다 (images/en-260903-*.png, en/release-notes/2026-09-03.mdx)
- 5월 15일 채널 연결 끊김 사진 영어판 추가, 숙소명만 가렸다 (images/en-distribution-channel-disconnected.png)
- 보라 강조 상자와 말풍선을 그리는 도구 추가 (scripts/annotate.py)
- 채널 캡처 9장 재촬영. 사이드바가 통째로 비어 있던 걸 고쳤다 (images/en-channel-*.png)
- 내부 메뉴 숨김이 부모를 3단계 무조건 올라가 nav 를 지우던 것 수정 (scripts/capture_redacted.py)
- 블러 좌표를 덜 그려진 DOM 에서 재던 경합 수정, settle() 추가 (scripts/capture_redacted.py)
- 입력칸 값이 로그에 찍히던 것 차단, 식별자 모양이면 <가림> 으로 (scripts/capture_redacted.py)
- 사이드바 빈 캡처를 기계로 잡는 검사기 추가 (scripts/check_captures.py)

## 2026-09-13
- 영어 페이지가 참조하던 한글 이름 이미지 32개를 영어 이름 사본으로 교체, 한국어 원본은 ko 가 계속 쓴다 (images/, en/**/*.mdx)
- 한국어 야놀자 지연 FAQ 의 알림 연락처 이미지를 새 파일명으로 옮겨 Mintlify 의 낡은 치수 캐시를 깼다 (images/설정_숙박업소_알림연락처-2.png, ko/faq/issue/yanolja-booking-delay.mdx)
- 채널사가 만든 화면 50장을 범위 밖으로 확정, 한국어 사진 유지하고 본문 번역만 한다 (scripts/images_manifest.py, CLAUDE.md)
- 알림톡 원문 channel-auto-disconnect-noti.png 을 재현 불가로 분류, 크롬 확장 메뉴 2장은 브라우저 UI로 분리 (scripts/images_manifest.py)
- 완료 판정이 접두사 "영어" 로 재캡처 대기까지 세던 것 수정 (scripts/images_manifest.py)
- 채널 화면 영어 캡처 9장 추가, 한국어 원본 참조 20건 교체 (images/en-channel-*.png, en/channels/channel-setting.mdx, en/faq/inventory-rate/*.mdx)
- 업장 식별자를 가리고 찍는 캡처 스크립트 추가 (scripts/capture_redacted.py)
- 연결 플로우 2장은 조회 전용 권한으로 재현 불가라 사유와 함께 한국어 유지 (scripts/images_manifest.py)
- 영어 페이지 Supademo 임베드 13건을 고정 높이에서 데모별 실제 비율로 교체, 레터박스 여백 제거하고 반응형으로 (en/**/*.mdx)
- 영어 페이지 이미지 7장을 새 파일명으로 옮겨 Mintlify 의 낡은 치수 캐시를 깼다 (images/en-legend-*-2.png, images/en-booking-*-2.png)
- 위 7장의 참조를 새 이름으로 교체 (en/distributions/understanding.mdx, en/bookings/bookings.mdx)
- 라이브 선언 치수와 레포 실제 치수를 대조하는 검사기 추가 (scripts/check_image_dims.py)
- Mintlify 이미지 치수 캐시 함정을 레포 함정 절에 기록 (CLAUDE.md)
- IMAGES.md 재생성 (IMAGES.md)
- 영어 Supademo 데모 4편 신규 촬영, 영어 페이지의 한국어 데모 교체 (en/distributions/usage.mdx, en/faq/inventory-rate/move-room-to-other-type.mdx)
- 전체 객실 요금조절 cmtz313ow0sv8qme9m0s845be, 객실타입 요금조절 cmtz35id90swnqme9v8xtizqs, 요금 변경 cmtz49f960tajqme9fiwfjexr, 객실 타입 이동 cmtz4k5800tcwqme9w39nmeeb
- 입/퇴실 데모에 보기 설정으로 행 숨기는 구간 5스텝 추가 (cmtyd1bg70i80qme9d53qqrer, 14 -> 19스텝)
- 촬영 하네스 보강: 만 단위 표기 실시간 보정 관찰자, 행 숨김, Cancel 로 임시 변경 폐기, selectAll 입력 (scripts/supademo_take.py)
- 영어 데모 현황과 제품 이슈 4건 정리 (HANDOFF.md)

## 2026-09-12
- 영어 Supademo 데모 2개를 크롬 익스텐션 + CDP 로 새로 촬영 (en/distributions/usage.mdx, en/faq/inventory-rate/daily-chek-in-out-time.mdx)
- 잔여 재고 일괄 변경 영어 데모 cmtyc75ri0hrxqme9293l1cf5, 입/퇴실 시간 변경 영어 데모 cmtyd1bg70i80qme9d53qqrer
- 촬영 하네스 추가: 녹화 시작, Adjustment 행/직원 메뉴 숨김, 드래그 전파, 임시 변경 폐기
- 영어 판매관리 범례 4 장을 한국어 범례 규격으로 다시 만듦, 텍스트만 교체 (images/en-legend-*.png)
- 채널 화면 27 장 재분류, 연결된 채널 화면 22 장은 테스트 연결 대기 (scripts/images_manifest.py)
- 숙박업소 설정, 연결 가능 채널 영어 캡처, 한국어 숙박업소 설정 교체 (images/)
- 예약 내역 영어 캡처의 Download CSV 라벨 블러 수정 (images/en-booking-*.png)

## 2026-09-11
- 한국어 글 동결 유지, 이미지만 해제 (CLAUDE.md, scripts/swap_image.py --ko-images)
- 한국어 이미지 84 장 비교 후 낡은 14 장 한국어 UI 로 교체, 제자리 덮어쓰기 (images/)
- 영어 캡처 28 장 재촬영, 직원 전용 사이드바 메뉴 제거 (images/en-*.png)
- 운영 캡처 공용 헬퍼 추가: 직원 메뉴 숨김, 한국어 예약 블러 (scripts/jobkit.py)
- 상품 요금정보 기간 5 장, 요금 선택, 기간 가중치 2 장, 판매관리 동기화, VCLOUD 연동 실패 영어 캡처 (images/en-*.png)
- 영어 배너 {date} 버그로 보류한 판매관리 캡처 (images/en-distribution-booking-sync-only.png)
- job 헬퍼 추가 (scripts/jobkit.py), 마우스만 올리는 hover_at 스텝 추가 (scripts/cdp_capture.py)
- 괄호 파일명 인식, 채널 FAQ 페이지 분류, Dean 확인 필요 상태 추가 (scripts/images_manifest.py)
- 루트 내부 문서를 공개 사이트에서 제외 (.mintignore)
- 이어서 작업하기 인수인계 문서 생성 (HANDOFF.md)
- 서비스 구독 연간 결제 토글 영어 캡처 (images/en-subscription-annual.png)
- 구독 상세, 구독 관리 모달 영어 캡처 (images/en-subscription-detail.png, images/en-subscription-manage.png)
- 재현 불가 목록에서 구독 3 건 해제 (scripts/images_manifest.py)
