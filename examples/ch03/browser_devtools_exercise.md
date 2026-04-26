# Ch.3 실습 — 개발자 도구에서 CSS 선택자 연습

아래 스니펫을 **Chrome Console** 에 복사해서 돌려 보세요. 바로 값이 나오면 여러분의 선택자가 맞은 겁니다.

---

## 0. 대상 사이트

```
https://books.toscrape.com/
```

F12 → Elements 탭에서 책 카드(`article.product_pod`)를 클릭해 구조를 먼저 훑어보세요.

---

## 1. 선택자 개수 확인

```js
// 책 카드 몇 개?
document.querySelectorAll("article.product_pod").length
// 기대: 20
```

```js
// 다음 페이지 링크?
document.querySelectorAll("li.next a").length
// 기대: 1 (맨 마지막 페이지에서는 0)
```

---

## 2. 한 요소 속성 꺼내기

```js
// 첫 책 제목
document.querySelector("article.product_pod h3 a").innerText
// 기대: "A Light in the ..." (잘림)
```

```js
// 첫 책 제목(온전히) — title 속성
document.querySelector("article.product_pod h3 a").getAttribute("title")
// 기대: "A Light in the Attic"
```

```js
// 첫 책 가격
document.querySelector("article.product_pod .price_color").innerText
// 기대: "£51.77"
```

```js
// 첫 책 별점(클래스명에 숨어 있음)
document.querySelector("article.product_pod .star-rating").className
// 기대: "star-rating Three"  (숫자는 One/Two/.../Five)
```

---

## 3. 20개 카드의 제목 전부

```js
Array.from(document.querySelectorAll("article.product_pod h3 a"))
  .map(a => a.getAttribute("title"))
```

---

## 4. 선택자 개선하기

처음에 `.price_color` 로 잡으면 페이지 전체에서 20개가 잡힙니다(OK). 하지만 **책 카드 안의 가격**이 아닌 다른 영역에 `.price_color`가 생기면 엉킬 수 있죠.

```js
// 더 안전 — 책 카드 안의 가격만
document.querySelectorAll("article.product_pod .price_color").length
// 기대: 20
```

이렇게 **상위 컨테이너 → 하위 필드** 순으로 짚으면 구조 변화에 덜 취약해집니다.

---

## 5. 숨은 JSON API 찾아보기 (도전)

쇼핑몰 사이트(예: 쿠팡)에 가서 **F12 → Network → Fetch/XHR** 필터를 켜고 검색/스크롤을 해 보세요.
`products`, `search`, `list` 같은 이름의 요청이 뜨면 그 JSON을 클릭해 **Response** 탭을 확인합니다.

- 우리가 원하는 "상품명·가격" 이 JSON 안에 있다면 → Ch.5에서 배울 **JSON API 직접 호출**이 가능.
- 없다면 → Playwright/Selenium 같은 **브라우저 자동화**로 넘어가야 함.

---

## 체크리스트

- [  ] `article.product_pod` 가 20개라는 걸 Console 로 확인
- [  ] 제목/가격/별점 선택자를 Console 에서 검증
- [  ] "다음 페이지" 링크 `li.next a` 의 `href` 를 출력
- [  ] (도전) 동적 페이지의 Network 탭에서 JSON 요청을 찾는다

이 체크리스트를 통과하면 Ch.4의 Python 코드로 진행하세요.
