# CLAUDE.md

이 파일은 Claude Code가 이 저장소에서 작업할 때 참고하는 가이드입니다.

## 프로젝트 개요

Python으로 작성된 콘솔 기반 MVC(Model-View-Controller) 스켈레톤 프로젝트입니다.
현재는 `Item`(아이템 추가/조회/삭제) 예시 도메인으로 각 계층의 역할 분리를 보여줍니다.

## 실행 방법

```bash
python main.py
```

## 디렉터리 구조

```
ConsoleMVC-YuhyeokJo-22044300/
├── main.py                       # 엔트리 포인트, ItemController를 생성해 실행
├── model/
│   ├── __init__.py
│   └── item.py                   # Item(엔티티), ItemModel(데이터 저장/조회/삭제)
├── view/
│   ├── __init__.py
│   └── console_view.py           # ConsoleView: 메뉴 출력, 입력 수신, 결과 출력
└── controller/
    ├── __init__.py
    └── item_controller.py        # ItemController: 입력에 따라 model 호출, view로 결과 전달
```

## 계층별 역할 및 규칙

- **model/**
  - 데이터와 비즈니스 로직만 담당한다.
  - `print`, `input` 등 콘솔 입출력 코드를 포함하지 않는다.
  - 새 도메인을 추가할 때는 `model/` 아래에 `xxx.py` 파일로 엔티티와 저장소 클래스를 정의한다.
- **view/**
  - 콘솔 입출력(`print`/`input`)만 담당하고 비즈니스 로직을 포함하지 않는다.
  - model이나 controller를 import하지 않는다.
- **controller/**
  - 사용자 입력 흐름을 제어하고 model과 view를 연결한다.
  - model의 데이터를 가공해 view에 그대로 전달하는 역할만 하며, 저장 로직 자체는 model에 위임한다.

## 새 도메인 추가 시 패턴

1. `model/`에 엔티티 클래스와 `XxxModel`(CRUD 저장소) 클래스를 추가한다.
2. `view/`에 해당 도메인 전용 콘솔 뷰가 필요하면 추가하거나 `console_view.py`를 확장한다.
3. `controller/`에 `XxxController`를 추가하고, `run()` 메서드에서 메뉴 루프와 액션 매핑을 구현한다 (`item_controller.py` 참고).
4. `main.py`에서 새 컨트롤러를 사용하도록 연결한다.

## 코드 스타일

- 외부 의존성 없이 표준 라이브러리만 사용한다.
- 테스트 프레임워크나 빌드 도구는 아직 구성되어 있지 않다.
