<?php
declare(strict_types=1);

$CONFIG = require __DIR__ . '/config.php';
date_default_timezone_set($CONFIG['timezone']);

function cfg(string $k) { global $CONFIG; return $CONFIG[$k] ?? null; }

function db(): PDO {
    static $pdo = null;
    if ($pdo) return $pdo;
    $path = cfg('db_path');
    $dir = dirname($path);
    if (!is_dir($dir)) mkdir($dir, 0750, true);
    $fresh = !file_exists($path);
    $pdo = new PDO('sqlite:' . $path, null, null, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    $pdo->exec('PRAGMA foreign_keys = ON; PRAGMA journal_mode = WAL; PRAGMA busy_timeout = 5000;');
    migrate($pdo);
    if ($fresh) seed($pdo);
    return $pdo;
}

function migrate(PDO $pdo): void {
    $pdo->exec("
    CREATE TABLE IF NOT EXISTS registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        type TEXT NOT NULL DEFAULT 'Grupinė treniruotė',
        group_name TEXT, trainer TEXT,
        full_name TEXT NOT NULL, age TEXT,
        email TEXT NOT NULL, phone TEXT, message TEXT,
        status TEXT NOT NULL DEFAULT 'new',
        contacted_at TEXT, contacted_by TEXT,
        note TEXT,
        member_id INTEGER,
        repeat_count INTEGER NOT NULL DEFAULT 0
    );
    CREATE INDEX IF NOT EXISTS reg_email ON registrations(email);
    CREATE TABLE IF NOT EXISTS members (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        first_name TEXT NOT NULL, last_name TEXT NOT NULL,
        phone TEXT, email TEXT,
        group_name TEXT, trainer TEXT,
        started_at TEXT,
        note TEXT,
        archived INTEGER NOT NULL DEFAULT 0,
        registration_id INTEGER
    );
    CREATE TABLE IF NOT EXISTS payments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        member_id INTEGER NOT NULL REFERENCES members(id),
        paid_at TEXT NOT NULL,
        amount REAL NOT NULL DEFAULT 0,
        valid_until TEXT NOT NULL,
        note TEXT,
        created_by TEXT,
        voided INTEGER NOT NULL DEFAULT 0,
        voided_at TEXT, voided_by TEXT
    );
    CREATE INDEX IF NOT EXISTS pay_member ON payments(member_id);
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        at TEXT NOT NULL,
        actor TEXT NOT NULL,
        action TEXT NOT NULL,
        entity TEXT, entity_id INTEGER,
        summary TEXT NOT NULL,
        details TEXT,
        ip TEXT
    );
    CREATE INDEX IF NOT EXISTS ev_entity ON events(entity, entity_id);
    ");
}

function now(): string { return date('Y-m-d H:i:s'); }
function today(): string { return date('Y-m-d'); }

/** Mokėjimo data + 1 kalendorinis mėnuo (sausio 31 → vasario 28/29). */
function plus_month(string $date): string {
    $d = DateTimeImmutable::createFromFormat('!Y-m-d', $date);
    if (!$d) throw new ApiError('Neteisinga data: ' . $date);
    $y = (int)$d->format('Y'); $m = (int)$d->format('n') + 1; $day = (int)$d->format('j');
    if ($m > 12) { $m = 1; $y++; }
    $last = (int)(new DateTimeImmutable(sprintf('%04d-%02d-01', $y, $m)))->format('t');
    return sprintf('%04d-%02d-%02d', $y, $m, min($day, $last));
}

function valid_date(?string $s): bool {
    if (!$s) return false;
    $d = DateTimeImmutable::createFromFormat('!Y-m-d', $s);
    return $d && $d->format('Y-m-d') === $s;
}

function log_event(string $actor, string $action, ?string $entity, ?int $id, string $summary, $details = null): void {
    db()->prepare('INSERT INTO events (at, actor, action, entity, entity_id, summary, details, ip) VALUES (?,?,?,?,?,?,?,?)')
        ->execute([now(), $actor, $action, $entity, $id, $summary,
            $details === null ? null : json_encode($details, JSON_UNESCAPED_UNICODE),
            $_SERVER['REMOTE_ADDR'] ?? null]);
}

/** Narystės būsena pagal paskutinį galiojantį mokėjimą. */
function member_status(?string $validUntil): array {
    if (!$validUntil) return ['status' => 'none', 'label' => 'Nesumokėta', 'days' => null];
    $t = new DateTimeImmutable(today());
    $u = new DateTimeImmutable($validUntil);
    $days = (int)$t->diff($u)->format('%r%a');
    if ($days <= 0) return ['status' => 'debt', 'label' => 'Skola', 'days' => $days];
    if ($days <= (int)cfg('expiring_days')) return ['status' => 'expiring', 'label' => 'Baigiasi', 'days' => $days];
    return ['status' => 'active', 'label' => 'Aktyvi', 'days' => $days];
}

function member_row(array $m): array {
    $m['id'] = (int)$m['id'];
    $m['archived'] = (int)$m['archived'];
    $m['full_name'] = trim($m['first_name'] . ' ' . $m['last_name']);
    $m += member_status($m['valid_until'] ?? null);
    return $m;
}

// Redaguojami laukai (turi būti apibrėžti prieš api.php vykdant užklausą)
const REG_FIELDS = ['type' => 'Tipas', 'group_name' => 'Grupė', 'trainer' => 'Treneris', 'full_name' => 'Vardas, pavardė',
    'age' => 'Amžius', 'email' => 'El. paštas', 'phone' => 'Telefonas', 'message' => 'Žinutė', 'note' => 'Pastaba'];
const MEM_FIELDS = ['first_name' => 'Vardas', 'last_name' => 'Pavardė', 'phone' => 'Telefonas', 'email' => 'El. paštas',
    'group_name' => 'Grupė', 'trainer' => 'Treneris', 'started_at' => 'Pradėjo sportuoti', 'note' => 'Pastabos'];

const MEMBER_SELECT = "SELECT m.*,
    (SELECT MAX(valid_until) FROM payments p WHERE p.member_id = m.id AND p.voided = 0) AS valid_until,
    (SELECT MAX(paid_at) FROM payments p WHERE p.member_id = m.id AND p.voided = 0) AS last_paid_at
    FROM members m";

function seed(PDO $pdo): void {
    $n = now();
    $pdo->prepare("INSERT INTO registrations (created_at, updated_at, type, group_name, trainer, full_name, age, email, phone, message, status, note)
        VALUES (?,?,?,?,?,?,?,?,?,?, 'new', ?)")
        ->execute([$n, $n, 'Grupinė treniruotė', 'Kikboksas – Rolandas · An, Kt 18:15', 'Rolandas Sriubiškis',
            'Lukas Bandomasis', '', 'lukas.bandomasis@example.com', '+370 600 00001',
            'Noriu išbandyti, esu pradedantysis.', 'Bandomasis įrašas – galima ištrinti.']);
    log_event('sistema', 'registration.created', 'registration', (int)$pdo->lastInsertId(), 'Nauja registracija: Lukas Bandomasis (bandomoji)');

    $start = date('Y-m-d', strtotime('-2 months'));
    $pdo->prepare("INSERT INTO members (created_at, updated_at, first_name, last_name, phone, email, group_name, trainer, started_at, note)
        VALUES (?,?,?,?,?,?,?,?,?,?)")
        ->execute([$n, $n, 'Mantas', 'Bandomasis', '+370 600 00002', 'mantas.bandomasis@example.com',
            'Muay Thai – Vitas Karosas · Pr, Tr 19:15', 'Vitas Karosas', $start, 'Bandomasis narys – galima archyvuoti.']);
    $mid = (int)$pdo->lastInsertId();
    log_event('sistema', 'member.created', 'member', $mid, 'Naujas narys: Mantas Bandomasis (bandomasis)');

    foreach ([60, 31] as $ago) {
        $paid = date('Y-m-d', strtotime("-$ago days"));
        $pdo->prepare('INSERT INTO payments (created_at, member_id, paid_at, amount, valid_until, created_by) VALUES (?,?,?,?,?,?)')
            ->execute([$n, $mid, $paid, 100, plus_month($paid), 'sistema']);
        log_event('sistema', 'payment.added', 'member', $mid, "Mokėjimas 100 € ($paid) – Mantas Bandomasis");
    }
}

class ApiError extends Exception {
    public int $http;
    public function __construct(string $msg, int $http = 400) { parent::__construct($msg); $this->http = $http; }
}

function s($v, int $max = 500): string { return mb_substr(trim((string)($v ?? '')), 0, $max); }
