# ConsoleMVC

Python으로 작성된 콘솔 기반 MVC(Model-View-Controller) 스켈레톤 프로젝트입니다.

## 실행 방법

```bash
python main.py
```

실행하면 다음과 같은 메뉴가 표시됩니다.

```
==== Menu ====
1. List items
2. Add item
3. Remove item
4. Exit
```

## 프로젝트 구조

```
ConsoleMVC-YuhyeokJo-22044300/
├── main.py                       # 엔트리 포인트
├── model/
│   ├── __init__.py
│   └── item.py                   # Item(엔티티) + ItemModel(데이터 관리)
├── view/
│   ├── __init__.py
│   └── console_view.py           # 콘솔 입출력 담당
└── controller/
    ├── __init__.py
    └── item_controller.py        # 메뉴 흐름 제어, model과 view 연결
```

- **model**: 데이터와 비즈니스 로직만 담당하며 입출력에 관여하지 않는다.
- **view**: 콘솔 입출력(`print`/`input`)만 담당하며 로직을 포함하지 않는다.
- **controller**: 사용자 입력에 따라 model을 호출하고, 그 결과를 view로 전달해 흐름을 제어한다.

## 요구 사항

- Python 3 (외부 의존성 없음)

## 새 기능 추가하기

새로운 도메인을 추가하려면 `model/`에 엔티티와 저장소 클래스를, `view/`에 필요한 뷰를, `controller/`에 컨트롤러를 추가한 뒤 `main.py`에서 연결하면 됩니다. 자세한 내용은 [CLAUDE.md](./CLAUDE.md)를 참고하세요.
