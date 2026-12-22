# Dispatch Check Lite

주문·출고 수량 대조 도구 · Local order and dispatch checks · Python 3.10+ · MIT

**The grand total can be right while two SKUs are wrong.** This small command-line tool checks each order and SKU, then shows the source lines behind mismatches and repeated entries. No dependencies outside the Python standard library. There is no sign-up or network request.

주문 24개와 출고 24개가 일치하는 예시입니다. 차 종류는 세 개 덜 나가고 컵은 세 개 더 나갔습니다. 가방은 두 줄로 출고되어 분할 처리 여부를 확인해야 합니다. 예시 CSV 두 개를 바꿔 직접 시험할 수 있습니다.

## 예시 실행 / Run the sample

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

## Optional interface / 한영 화면판

This MIT edition is complete for the command line. If your team prefers spreadsheet paste, selectable columns, a Korean/English interface and filtered CSV export, we also make [Dispatch Check for desktop browsers](https://kyouj.gumroad.com/l/eugene-dispatch-check?utm_source=github&utm_medium=readme&utm_campaign=dispatch_lite). Our separate paid edition is US$19 for one business. No purchase is required to use this repository.

자사 상품 안내 · 무료 명령행 버전과 별도로 엑셀 붙여넣기와 열 지정, 결과 CSV 저장을 지원하는 오프라인 화면판을 판매합니다. 한 업체 내부 사용 조건으로 일회성 19달러입니다.
