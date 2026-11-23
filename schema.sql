-- schema.sql
-- BitFix Electronics & Console Repair: repairs, parts, and pickup date changes waiting for staff.

CREATE TABLE IF NOT EXISTS repairs (
    ticket_id   TEXT PRIMARY KEY,
    customer    TEXT NOT NULL,
    device      TEXT NOT NULL,
    issue       TEXT NOT NULL,
    status      TEXT NOT NULL,
    pickup_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS parts (
    name  TEXT PRIMARY KEY,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number          INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id       TEXT NOT NULL,
    new_pickup_date TEXT NOT NULL,
    status          TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO repairs (ticket_id, customer, device, issue, status, pickup_date) VALUES
    ('R200', 'Jordan Lee', 'Nintendo Switch', 'Joy-Con rail replacement', 'in repair', '2026-11-25'),
    ('R201', 'Priya Nair', 'MacBook Air M2', 'battery replacement', 'ready', '2026-11-23'),
    ('R202', 'Sam Okafor', 'PlayStation 5', 'HDMI port repair', 'waiting for parts', '2026-11-29'),
    ('R203', 'Ana Silva', 'Steam Deck', 'left joystick drift', 'in repair', '2026-11-26'),
    ('R204', 'Max Duarte', 'Sony WH-1000XM5', 'broken hinge repair', 'ready', '2026-11-24'),
    ('R205', 'Ivy Chen', 'Nintendo Switch OLED', 'cracked screen', 'waiting for parts', '2026-11-30');

INSERT OR IGNORE INTO parts (name, price, stock) VALUES
    ('Switch LCD screen', 65.00, 4),
    ('PS5 HDMI port', 18.00, 0),
    ('MacBook Air M2 battery', 85.00, 3),
    ('Joy-Con rail kit', 14.00, 10),
    ('Steam Deck thumbstick', 22.00, 5),
    ('Switch OLED screen', 110.00, 0);
