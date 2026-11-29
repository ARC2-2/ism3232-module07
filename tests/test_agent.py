import database
from agent import SupportChatbot
from fake_model import FakeModel
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from tools import BitFixTools


class SilentModel:
    """A model that never has an answer. It stands in for Ollama being switched off."""

    def decide(self, instructions, history, tools):
        return None


def make_bot(tmp_path, model):
    """Build a chatbot over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return SupportChatbot("Bench", "Be friendly.", BitFixTools(db_file), model)


def ask_for_tool(name, arguments):
    """Build the decision a model returns when it wants a tool."""
    return {"tool": name, "arguments": arguments}


def test_model_chosen_lookup_answers_from_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool("look_up_repair", {"ticket_id": "R201"}),
            {"text": "Your MacBook Air M2 repair R201 is ready for pickup."},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Is my repair R201 ready yet?")
    assert "Ticket R201" in bot.history[1]["content"]
    assert "ready" in bot.history[1]["content"]


def test_made_up_pickup_date_never_reaches_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool(
                "request_pickup_change",
                {"ticket_id": "R202", "new_pickup_date": "2026-12-05"},
            ),
            {"text": "What pickup date would you like?"},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Please change the pickup date on ticket R202")
    assert database.waiting_requests(bot.tools.db_file) == []


def test_handoff_words_bypass_the_model(tmp_path):
    model = FakeModel([])
    bot = make_bot(tmp_path, model)
    reply = bot.respond("Can I pay with a different card when I pick it up?")
    assert "human agent" in reply
    assert model.calls == 0


def test_fallback_model_uses_keyword_model_when_ollama_is_off(tmp_path):
    model = FallbackModel(SilentModel(), KeywordModel())
    bot = make_bot(tmp_path, model)
    reply = bot.respond("Check repair R200")
    assert "R200" in reply
    assert "in repair" in reply
