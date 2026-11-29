import database
from tools import BitFixTools


def make_tools(tmp_path):
    """Build tools over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return BitFixTools(db_file)


def customer(text):
    """Build a history that holds one customer message."""
    return [{"role": "user", "content": text}]


def test_look_up_repair_finds_ticket_inside_a_sentence(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "look_up_repair",
        {"ticket_id": "Is my repair R201 ready?"},
        customer("Is my repair R201 ready?"),
    )
    assert "R201" in reply
    assert "MacBook Air M2" in reply
    assert "ready" in reply


def test_check_part_finds_part_and_price(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "check_part",
        {"name": "Do you have a Switch LCD screen?"},
        customer("Do you have a Switch LCD screen?"),
    )
    assert "4" in reply
    assert "$65.00" in reply


def test_request_pickup_change_files_waiting_request(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_pickup_change",
        {"ticket_id": "R200", "new_pickup_date": "2026-11-28"},
        customer("Please move ticket R200 pickup to 2026-11-28."),
    )
    assert "Request 1 was sent to staff" in reply
    assert len(database.waiting_requests(tools.db_file)) == 1
    status_reply = tools.run(
        "check_request",
        {"number": "1"},
        customer("What happened to request 1?"),
    )
    assert "waiting for staff" in status_reply


def test_unknown_tool_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("delete_repairs", {}, customer("Delete everything"))
    assert reply == "There is no tool named delete_repairs."


def test_missing_argument_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("look_up_repair", {}, customer("Is my repair ready?"))
    assert "ticket ID is missing" in reply
    change_reply = tools.run(
        "request_pickup_change",
        {"ticket_id": "R200"},
        customer("Move ticket R200"),
    )
    assert "both needed" in change_reply


def test_made_up_ticket_id_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "look_up_repair", {"ticket_id": "R201"}, customer("Where is R200?")
    )
    assert "has not given that ticket ID" in reply
