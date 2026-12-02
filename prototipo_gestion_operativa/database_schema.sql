-- Esquema lógico equivalente al inicializador de app.py (SQLite)
CREATE TABLE operations (
 id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT UNIQUE NOT NULL,
 title TEXT NOT NULL, process TEXT NOT NULL, responsible TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'Pendiente', priority TEXT NOT NULL DEFAULT 'Media',
 due_date TEXT, description TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
CREATE TABLE incidents (
 id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT UNIQUE NOT NULL,
 operation_id INTEGER, title TEXT NOT NULL, detail TEXT NOT NULL,
 priority TEXT NOT NULL DEFAULT 'Media', status TEXT NOT NULL DEFAULT 'Abierta',
 responsible TEXT, created_at TEXT NOT NULL, closed_at TEXT,
 FOREIGN KEY(operation_id) REFERENCES operations(id)
);
CREATE TABLE movements (
 id INTEGER PRIMARY KEY AUTOINCREMENT, item TEXT NOT NULL,
 movement_type TEXT NOT NULL CHECK(movement_type IN ('Entrada','Salida')),
 quantity INTEGER NOT NULL CHECK(quantity > 0), reference TEXT,
 responsible TEXT NOT NULL, notes TEXT, created_at TEXT NOT NULL
);
CREATE TABLE history (
 id INTEGER PRIMARY KEY AUTOINCREMENT, operation_id INTEGER NOT NULL,
 event TEXT NOT NULL, actor TEXT NOT NULL, created_at TEXT NOT NULL,
 FOREIGN KEY(operation_id) REFERENCES operations(id)
);
