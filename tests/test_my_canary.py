from lab.canary import StickyRouter


def test_assignment_remains_sticky_when_canary_percentage_changes():
    router = StickyRouter(salt="test")
    session_id = "ticket-123"
    router.set_percent(100)

    assert router.assign(session_id) == "canary"

    router.set_percent(0)
    assert router.assign(session_id) == "canary"
    assert router.assign("new-ticket") == "stable"


def test_abort_routes_new_sessions_to_stable_and_returns_canary_sessions():
    router = StickyRouter(salt="test")
    router.set_percent(100)
    router.assign("ticket-b")
    router.assign("ticket-a")
    router.set_percent(0)
    router.assign("ticket-stable")

    assert router.abort() == ["ticket-a", "ticket-b"]
    assert router.assign("new-ticket") == "stable"
    assert router.assign("ticket-a") == "canary"
