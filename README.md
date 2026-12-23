# Dispatch Check Lite

주문·출고 수량 대조 도구 · Local order and dispatch checks · Python 3.10+ · MIT

**발주 12개, 출고도 12개. 그대로 보내도 될까요?**

[한국어 무료 체험판 열기](examples/dispatch-ko.html) · [우리 회사 양식으로 엑셀 제작 문의하기 · 크몽](https://kmong.com/gig/967362)

1. 체험판 파일 화면 오른쪽 위에서 **Download raw file**(↓)을 눌러 `dispatch-ko.html`을 저장하세요. [HTML 원본](https://raw.githubusercontent.com/eugene000517/dispatch-check-lite/refs/heads/main/examples/dispatch-ko.html)을 우클릭해 **다른 이름으로 링크 저장**을 선택해도 됩니다.
2. PC에서 저장한 파일을 더블클릭하고 **주문별 차이 찾기**를 누르세요. 합계가 같아도 발주번호와 순번을 함께 보면 두 줄에서 차이가 납니다.
3. 화면에 나온 실물 확인 수량에 맞춰 **−**와 **+**로 출고 수량을 고쳐 보세요. 세 줄이 모두 맞으면 납품표가 열립니다.

가상 주문 세 줄로만 실습합니다. Excel이나 Python 설치 없이 오프라인으로 작동합니다. 실제 파일은 불러오지 않습니다. 맞춤 엑셀 제작은 별도 유료 서비스입니다. 문의할 때는 원본과 개인정보를 빼고 열 이름과 가상 예시만 보내 주세요.

---

**[티셔츠 20장 실습 · Try the 20-shirt puzzle](examples/shirts/)**　주문별 합계와 사이즈별 합계가 모두 맞는데 어떤 주문을 다시 봐야 할까요? Check three orders here on GitHub. Reveal the answer or download the offline demo.

**The grand total can be right while two SKUs are wrong.** This small command-line tool checks each order and SKU, then shows the source lines behind mismatches and repeated entries. No dependencies outside the Python standard library. There is no sign-up or network request.

주문 24개와 출고 24개가 일치하는 예시입니다. 차 종류는 세 개 덜 나가고 컵은 세 개 더 나갔습니다. 가방은 두 줄로 출고되어 분할 처리 여부를 확인해야 합니다. 예시 CSV 두 개를 바꿔 직접 시험할 수 있습니다.

## Start with a spreadsheet / 엑셀에서 시작하기

[Download Lite 1.1 with Column Check](https://github.com/eugene000517/dispatch-check-lite/releases/download/v1.1.0/dispatch-check-lite-1.1.zip) · [Inspect the HTML source](column-check.html)

**Ordered 8, shipped 3. Which column is your warehouse comparing?** Run this sample without an account. Extract the ZIP and open `column-check.html` locally. Choose English and load the sample. The helper prepares one CSV at a time. It does not reconcile two tables or send data to a server.

| Output | ID / SKU | Quantity to select | Example total |
|---|---|---|---:|
| orders.csv | Order ID / SKU | Ordered Qty | 18 |
| dispatch.csv | Order ID / SKU | Shipped Qty | 13 |

Confirm your column choices and units before saving each table. Switch the output type and choose the three columns again. Compare both files with the command below. The sample reports a five-unit shortage on PO-108 / 007-B. Avoid mixing files from different examples. If a browser renames a download, use its actual name.

압축을 풀고 `column-check.html`을 열어 **예시 넣기**를 누르세요. 주문표는 Ordered Qty, 출고표는 Shipped Qty를 고릅니다. 표 종류를 바꾸면 이전 선택은 초기화됩니다. 예시 두 파일을 같은 폴더에 따로 저장해 대조하면 007-B가 5개 부족합니다. 저장된 파일 이름 뒤에 숫자가 붙으면 명령에도 실제 이름을 쓰세요. 아래 기본 예시와는 다른 실습입니다.

이 도구는 한 번에 표 한 장을 표준 CSV로 바꿉니다. 제목이 있는 탭 구분 텍스트를 붙여넣으세요. 표당 1~5,000행, 3~60열, UTF-8 2MB 이내이며 중복 제목·따옴표·셀 안의 줄바꿈은 지원하지 않습니다. 수량은 앞자리 0이 없는 양의 정수 9자리 이내, 코드는 96자 이내입니다. 수식처럼 보이거나 지수 표기로 보이는 코드는 사용할 수 없습니다. 개인정보를 제외하고 사용하세요.

The helper accepts tab-separated text with a header, 1–5,000 rows and 3–60 columns, up to 2 MB. No duplicate headers, double quotes or multiline cells. Use positive whole quantities up to nine digits with no leading zeros. Codes are limited to 96 characters. Formula-like or scientific notation codes are blocked. Always check exported codes as text. This helper cannot restore leading zeros already lost in the source.

> **Check both quantity columns by hand.** This also applies to the separate browser edition. A guessed mapping can make 8 ordered and 3 shipped look like a match. In a table with both fields, pick the order quantity on the left and actual shipped quantity on the right.
>
> **수량은 반드시 원본과 대조하세요.** 별도 화면판에서도 열이 자동 선택된 상태를 그대로 믿지 마세요. 주문표는 주문수량, 출고표는 실제 발송수량을 직접 지정하세요. 주문번호 대신 이름 열을 쓰지 마세요.

## 기본 예시 실행 / Run the original sample

이 폴더에서 실행하세요. Run from this folder.

```sh
python dispatch_check.py orders.csv dispatch.csv
```

| 예시 / Example | 주문 / Ordered | 출고 / Shipped | 결과 / Result |
|---|---:|---:|---|
| PO-701 · TEA-01 | 10 | 7 | SHORT 3 · 3개 부족 |
| PO-701 · CUP-02 | 8 | 11 | OVER 3 · 3개 초과 |
| PO-702 · BAG-03 | 6 | 4 + 2 | REPEATED · 나눠 출고했는지 확인 |
| 합계 / Total | 24 | 24 | REVIEW · 종료 코드 / Exit code 1 |

## 화면판이 필요한 경우 / Optional browser edition

Lite는 무료 MIT 명령행 도구입니다. 위 예시에서 종료 코드 1은 차이와 반복 행이 있다는 뜻입니다. 구매 없이 계속 쓸 수 있습니다.

두 표를 한 화면에서 대조하고 검토 목록을 CSV로 저장하려면 [한영 오프라인 화면판 살펴보기](https://kyouj.gumroad.com/l/eugene-dispatch-check?utm_source=github&utm_medium=readme&utm_campaign=dispatch_lite)에서 확인하세요. 한 업체 내부 사용에 일회성 US$19입니다.

화면판은 PC 브라우저에서 실행합니다. 주문표와 출고표에 각각 제목과 자료 1~5,000행이 있어야 하며 표당 최대 60열, 파일당 2MB입니다. Lite가 허용하는 제목만 있는 표는 화면판에서 열 수 없습니다. UTF-8 CSV·TSV 또는 붙여넣기를 사용하세요. XLSX 파일은 직접 열 수 없습니다. 수량은 9자리 이내 양의 정수이며 두 코드에는 각각 최대 96자를 쓸 수 있습니다. 수식처럼 시작하거나 지수 표기로 보이는 코드는 거부합니다.

Lite is free under the MIT license. Exit code 1 in the example means there are differences or repeats to review. No purchase is required.

For comparing both tables in one window, filtered CSV export and printing, see our [offline desktop browser edition](https://kyouj.gumroad.com/l/eugene-dispatch-check?utm_source=github&utm_medium=readme&utm_campaign=dispatch_lite). It costs US$19 once for internal use by one business.

The browser edition requires a header and 1–5,000 data rows in each table. Only Lite accepts header-only tables. Limits are 60 columns per table and 2 MB per file. Use UTF-8 CSV/TSV or paste from a spreadsheet. Native XLSX files cannot be opened. Use positive whole quantities of up to nine digits and codes of up to 96 characters. Formula-like prefixes and scientific notation are rejected.

## 한국어

주문 파일을 먼저, 출고 파일을 두 번째로 지정합니다. 같은 주문번호와 상품코드의 수량을 파일별로 합산합니다. 전체 합계가 같아도 품목별 과부족을 표시합니다. 표준 라이브러리만 사용하며 원본을 바꾸거나 외부로 전송하지 않습니다.

- 두 파일 모두 UTF-8 CSV이며 BOM을 허용합니다. 첫 줄은 정확히 `order,sku,qty`입니다. 헤더만 있으면 자료 0건으로 봅니다.
- 한 줄에 한 건씩 입력합니다. 양끝 공백은 제거하고 대소문자와 앞자리 0은 구분합니다. 빈 주문번호·상품코드, 빈 줄, 양의 정수 이외의 수량은 오류입니다.
- `MISSING`은 출고 누락, `EXTRA`는 주문에 없는 출고입니다. `REPEATED`는 같은 키가 한 파일에 여러 번 나온 경우입니다. 반복 행을 모두 합산하므로 분할 출고인지 중복 입력인지 확인하세요.
- `order_rows`와 `dispatch_rows`는 헤더를 1행으로 센 원본 행 번호입니다. `-`는 해당 행이 없다는 뜻입니다.
- 종료 코드 0은 일치, 1은 차이 또는 반복 검토, 2는 입력 오류입니다. 오류가 있으면 대조 결과를 내지 않습니다.

## English

Pass orders first and dispatch second. The tool sums units by order and SKU in each file. It reports shortages and excesses separately, even when grand totals match. It uses the standard library, reads files locally and prints to the terminal.

- Use UTF-8 CSV with the exact header `order,sku,qty`. A BOM is optional. A header alone means zero records.
- Put one record on each line. Surrounding spaces are trimmed. Case and leading zeros in keys matter. Blank rows, empty keys and quantities other than positive whole numbers cause errors.
- `MISSING` means no dispatch row. `EXTRA` means no order row. `REPEATED` flags a key appearing more than once in either file. All rows count. Check for split shipments or accidental duplicates.
- `order_rows` and `dispatch_rows` count the header as line 1. A dash means no corresponding row.
- Exit codes are 0 for match, 1 for a difference or repeated key, and 2 for invalid input. Errors stop the check before any report is printed.

## 테스트 / Tests

```sh
python -B -m unittest -v
```

## Operational notes / 사용 시 주의

Compare the same time window and units. First remove voids, returns and cancelled lines. Verify flagged lines in the original export. A quantity match cannot validate the destination address, shipment status or contents of a box. Keep real order data and terminal output private.

비교 전에 마감 시각과 수량 단위를 맞추고 취소·반품은 분리하세요. 주소와 실제 배송 여부는 확인하지 않습니다. 실제 주문표나 실행 결과를 공개 이슈에 올리지 마세요.

