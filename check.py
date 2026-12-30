# 확인표 10줄을 차례로 열어 보는 파일이에요. 고치지 않아요.
# 서버를 켜지 않아도 돼요. 실행: uv run check.py
import sys

try:
    from fastapi.testclient import TestClient

    from main import app
except Exception as error:
    print("main.py를 불러오지 못했어요. 아래 오류부터 고쳐요.")
    print(f"{type(error).__name__}: {error}")
    sys.exit(1)

client = TestClient(app, raise_server_exceptions=False)

SECOND = {
    "id": 2,
    "customer": "이바다",
    "device": "laptop",
    "symptom": "전원이 안 켜져요",
    "status": "repairing",
}

passed = 0


def get(path):
    res = client.get(path)
    try:
        return res.status_code, res.json()
    except ValueError:
        return res.status_code, res.text


def report(number, title, expected, actual):
    global passed
    if expected == actual:
        passed += 1
        print(f"{number:>2}. 통과  {title}")
        return
    print(f"{number:>2}. 실패  {title}")
    print(f"      나와야 하는 값: {expected}")
    print(f"      실제로 나온 값: {actual}")


def ids(data):
    try:
        return [one["id"] for one in data]
    except (KeyError, TypeError):
        return data


def names(data):
    """목록에 나온 칸 이름을 모두 모아요."""
    try:
        return sorted({name for one in data for name in one.keys()})
    except (AttributeError, TypeError):
        return data


def error_type(data):
    """422 본문에서 type만 꺼내요."""
    try:
        return data["detail"][0]["type"]
    except (KeyError, IndexError, TypeError):
        return data


code, data = get("/repairs")
report(1, "GET /repairs", (200, [1, 2, 3, 4, 5]), (code, ids(data)))
report(2, "GET /repairs (보여 줄 칸만 있는지)", (200, sorted(SECOND)), (code, names(data)))

report(3, "GET /repairs/2", (200, SECOND), get("/repairs/2"))

report(4, "GET /repairs/99", (404, {"detail": "99번 접수가 없어요"}), get("/repairs/99"))

code, data = get("/repairs/status/done")
report(5, "GET /repairs/status/done", (200, [1, 4]), (code, ids(data)))

code, data = get("/repairs/status/broken")
report(6, "GET /repairs/status/broken", (422, "enum"), (code, error_type(data)))

report(
    7,
    "GET /repairs/1/bill",
    (200, {"id": 1, "device": "phone", "total": 100000}),
    get("/repairs/1/bill"),
)

report(
    8,
    "GET /repairs/4/bill",
    (200, {"id": 4, "device": "laptop", "total": 75000}),
    get("/repairs/4/bill"),
)

report(
    9,
    "GET /repairs/2/bill (아직 수리 중)",
    (400, {"detail": "아직 수리가 끝나지 않았어요"}),
    get("/repairs/2/bill"),
)

report(
    10,
    "GET /repairs/99/bill",
    (404, {"detail": "99번 접수가 없어요"}),
    get("/repairs/99/bill"),
)

print()
print(f"10개 중 {passed}개 통과")



def challenge(number, cases):
    """도전은 하나라도 다르면 아직이에요. 만들기 시작한 뒤에는 다른 곳을 보여 줘요."""
    for path, expected in cases:
        code, data = get(path)
        actual = (code, error_type(data) if code == 422 else data)
        if actual != expected:
            print(f"도전 {number}: 아직")
            if path == cases[0][0] and code in (404, 422):
                return  # 아직 만들지 않은 주소
            print(f"      GET {path}")
            print(f"      나와야 하는 값: {expected}")
            print(f"      실제로 나온 값: {actual}")
            return
    print(f"도전 {number}: 통과")


challenge(1, [("/repairs/summary", (200, {"received": 2, "repairing": 1, "done": 2}))])

BILLS = "/repairs/device/{}/bills"
challenge(
    2,
    [
        (BILLS.format("phone"), (200, [{"id": 1, "device": "phone", "total": 100000}])),
        (BILLS.format("laptop"), (200, [{"id": 4, "device": "laptop", "total": 75000}])),
        (BILLS.format("tablet"), (404, {"detail": "끝난 tablet 수리가 없어요"})),
        (BILLS.format("watch"), (422, "enum")),
    ],
)
