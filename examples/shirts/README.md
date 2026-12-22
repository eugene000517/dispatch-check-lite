# 20 shirts, four mismatches · 티셔츠 20장, 서로 다른 네 줄

**Can you spot the error without a spreadsheet?** Each order contains the right number of shirts. The total for each size matches too. Compare each size *within* each order.

**주문 3건 모두 합계가 맞고 사이즈별 총수량도 같습니다.** 그런데 그대로 포장하면 두 주문에 다른 사이즈가 섞입니다. 어느 주문부터 다시 확인해야 할까요?

| Order · 주문 | S ordered · 주문 | S shipped · 출고 | M ordered · 주문 | M shipped · 출고 |
|:---|---:|---:|---:|---:|
| A | 5 | 4 | 3 | 4 |
| B | 2 | 3 | 6 | 5 |
| C | 3 | 3 | 1 | 1 |
| **Total · 합계** | **10** | **10** | **10** | **10** |

<details>
<summary><b>정답 확인 · Reveal the four mismatches</b></summary>

- **A**　S 한 장 부족, M 한 장 초과. One S short, one extra M.
- **B**　S 한 장 초과, M 한 장 부족. One extra S, one M short.
- **C**　두 사이즈 모두 일치. Both sizes match.

표에서 차이가 난 곳은 네 줄입니다. 실제 오배송을 단정하기 전에 원장과 포장 내역부터 확인하세요.

Four rows need review. Check the source records and packing slips before deciding what actually shipped.

</details>

## 직접 해 보기 · Try it

[한영 체험 파일 / Offline demo](index.html) · [주문표 / Orders](shirt-orders.csv) · [출고표 / Shipments](shirt-shipped.csv)

위 체험 파일의 GitHub 화면에서 **Download raw file**을 눌러 저장한 뒤 브라우저로 열면 됩니다. 주문 A·B·C를 바꾸거나 묶는 기준을 선택해 보세요. 가상 자료만 사용합니다. 고객 데이터나 연락처를 공개 이슈에 올리지 마세요.

Download the raw HTML file and open it locally. Switch between orders A, B and C, then compare the results by order, size, and the two together. The exercise only uses sample data. No account or purchase is needed.

**Free CLI** · [Lite 1.1](https://github.com/eugene000517/dispatch-check-lite/releases/tag/v1.1.0) can check both sample files. Download the CSVs above and place them beside `dispatch_check.py`. Run with Python 3.10+.

두 CSV를 각각 원본으로 받아 무료판의 `dispatch_check.py` 옆에 저장하고 아래 명령을 실행하세요. 이 예시는 무료판 기본 예시 24개와 별개입니다.

```sh
python dispatch_check.py shirt-orders.csv shirt-shipped.csv
```

Expected result · 예상 결과

```text
Units: ordered=20 shipped=20 shortage=2 excess=2
Keys: total=6 review=4 repeated=0
REVIEW
```

Exit code 1 means review these rows. 종료 코드 1은 차이가 발견됐다는 뜻입니다.

## Which edition? · 어떤 도구가 맞을까요?

- **Free / 무료**　Use the CLI to see the four rows and source line numbers. 차이와 원본 행 번호만 필요하면 무료판으로 충분합니다.
- **Optional / 자사 상품 안내**　[Dispatch Check PC · US$19](https://kyouj.gumroad.com/l/eugene-dispatch-check?utm_source=github&utm_medium=example&utm_campaign=shirts20) compares two tables on one screen and exports only the rows that need review. One-time purchase for internal use by one business. 두 표의 열을 고르고 검토할 행만 CSV로 저장하는 한영 PC 화면판입니다. 업체 한 곳의 내부 사용 기준 일회 결제입니다. 엑셀 표는 복사해서 붙여넣거나 CSV로 저장하세요. XLSX 파일은 직접 열지 않습니다.

[전체 설명서 / Full guide](../../README.md) · [MIT](../../LICENSE)
