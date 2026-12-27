한빛베이커리 주말 케이크 인쇄물

원문 https://docs.google.com/document/d/1aBc0GovzSjnfT3crX1vFmctlq6xK15z4QkZyaDZ6Cag/edit
로고와 AI 예시 이미지를 원문에서 가져왔습니다. 예약 페이지 URL, 가격, 연락처는 제공되지 않았습니다.

편집과 재출력
1. ZIP 전체를 풀고 Chrome에서 해당 HTML을 엽니다. logo.png, cake.png는 HTML과 같은 폴더에 둡니다. 좌우 방향키나 이전·다음으로 페이지를 넘깁니다.
2. 문구 편집을 누르고 글자를 수정한 뒤 HTML 저장을 누릅니다. 기존 파일을 백업하고 다운로드된 edited- 파일을 원래 이름(fold.html, flyer.html, book.html)으로 바꿔 같은 폴더에 넣습니다. 레이아웃은 HTML 안의 CSS로 수정합니다.
3. 이 PC에서는 폴더에서 PowerShell을 열고 python reprint.py 를 실행합니다. 3종 PDF와 PNG, preview.jpg, check.txt가 모두 갱신됩니다. 브라우저의 일반 인쇄는 CMYK 변환이 되지 않습니다.
4. 다른 PC에 필요한 환경은 Windows, Chrome, Node.js, Python 3.12, 함초롬바탕·맑은 고딕·Georgia입니다. 폴더에서 아래 명령을 실행합니다.
npm install playwright
python -m pip install pikepdf==10.18.2 Pillow==12.3.0 PyMuPDF==1.28.2
python reprint.py
5. 페이지 수와 글자 넘침, 접지선 주변과 작은 글자, 이미지 잘림을 PNG에서 다시 확인합니다. 폰트나 브라우저가 달라지면 줄바꿈이 달라질 수 있습니다.

인쇄소 전달 기준
최종 PDF는 100% 크기로 사용합니다. TrimBox 기준 사방 3 mm 도련 포함, 별도 재단선 없음. 중요 문구는 재단 및 접지선에서 5 mm 이상 안쪽을 권장합니다.
fold-CMYK.pdf A4 가로 297×210 mm 양면 말아접기. 1쪽 겉면 왼쪽부터 접혀 들어가는 날개 97 / 뒤표지 100 / 앞표지 100 mm. 2쪽 안쪽면 100 / 100 / 97 mm. 안쪽을 위로 놓고 오른쪽 날개부터 접습니다. 가로 단변 넘김으로 가제본 확인 후 용지 두께에 따라 접지 위치를 조정하세요.
flyer-CMYK.pdf A4 세로 210×297 mm 단면.
book-CMYK.pdf A5 세로 148×210 mm 4쪽 독서 순서. 인쇄소 면배열은 겉면 4·1, 안쪽 2·3입니다.

색상
sRGB에서 Artifex CMYK SWOP Profile로 상대 색도계, 검은점 보정 변환. DeviceCMYK 문자·도형·이미지와 ICC OutputIntent를 사용합니다. 로고의 투명 마스크는 회색조입니다. PDF/X 인증본은 아닙니다. 미세한 4도 글자는 인쇄소에서 핀맞춤을 확인하세요. 실제 종이 교정은 하지 않았습니다. 인쇄소 지정 CMYK ICC가 있다면 press.icc를 백업하고 지정 프로파일로 교체한 뒤 HTML에서 다시 출력하세요.
프로파일 출처 https://raw.githubusercontent.com/ArtifexSoftware/ghostpdl/master/iccprofiles/default_cmyk.icc
