<?php
declare(strict_types=1);
require __DIR__ . '/lib.php';

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$action = $_GET['a'] ?? '';

// ---------- Vieša registracija iš svetainės formos ----------
if ($action === 'register') {
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    if ($origin && in_array($origin, cfg('allowed_origins'), true)) {
        header('Access-Control-Allow-Origin: ' . $origin);
        header('Vary: Origin');
        header('Access-Control-Allow-Methods: POST, OPTIONS');
        header('Access-Control-Allow-Headers: Content-Type');
    }
    if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') { http_response_code(204); exit; }
    try { echo json_encode(public_register(), JSON_UNESCAPED_UNICODE); }
    catch (ApiError $e) { http_response_code($e->http); echo json_encode(['ok' => false, 'error' => $e->getMessage()], JSON_UNESCAPED_UNICODE); }
    exit;
}

// ---------- Vidinis API (tik prisijungus) ----------
session_name('v5admin');
session_set_cookie_params([
    'lifetime' => 60 * 60 * 24 * 90, 'path' => '/',
    'secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off',
    'httponly' => true, 'samesite' => 'Lax',
]);
ini_set('session.gc_maxlifetime', (string)(60 * 60 * 24 * 90));
session_start();

try {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') throw new ApiError('Tik POST', 405);
    $in = json_decode(file_get_contents('php://input') ?: '{}', true) ?: [];

    if ($action === 'login') { echo out(login($in)); exit; }

    if (empty($_SESSION['user'])) throw new ApiError('Reikia prisijungti', 401);
    // „me“ tik skaito sesiją ir grąžina CSRF raktą (reikia atidarius programą iš naujo)
    if ($action !== 'me' && ($_SERVER['HTTP_X_CSRF'] ?? '') !== ($_SESSION['csrf'] ?? '-')) throw new ApiError('Sesija pasibaigė, prisijunkite iš naujo', 401);
    $user = $_SESSION['user'];

    $fn = [
        'me' => 'me', 'logout' => 'logout', 'summary' => 'summary',
        'reg_list' => 'reg_list', 'reg_get' => 'reg_get', 'reg_save' => 'reg_save', 'reg_status' => 'reg_status',
        'reg_delete' => 'reg_delete', 'reg_convert' => 'reg_convert',
        'mem_list' => 'mem_list', 'mem_get' => 'mem_get', 'mem_save' => 'mem_save', 'mem_archive' => 'mem_archive',
        'pay_add' => 'pay_add', 'pay_save' => 'pay_save', 'pay_void' => 'pay_void',
        'due_list' => 'due_list', 'events' => 'events',
    ][$action] ?? null;
    if (!$fn) throw new ApiError('Nežinomas veiksmas', 404);
    echo out($fn($in, $user));
} catch (ApiError $e) {
    http_response_code($e->http);
    echo out(['ok' => false, 'error' => $e->getMessage()]);
} catch (Throwable $e) {
    http_response_code(500);
    error_log('[v5admin] ' . $e);
    echo out(['ok' => false, 'error' => 'Serverio klaida. Bandykite dar kartą.']);
}

function out($d): string { return json_encode($d, JSON_UNESCAPED_UNICODE); }

// ---------- Prisijungimas ----------
function login(array $in): array {
    $u = s($in['user'] ?? '', 60); $p = (string)($in['pass'] ?? '');
    $users = cfg('users');
    if (!isset($users[$u]) || !hash_equals($users[$u]['password'], $p)) {
        sleep(1);
        log_event($u ?: '?', 'auth.failed', null, null, 'Nepavykęs prisijungimas: ' . ($u ?: '(tuščia)'));
        throw new ApiError('Neteisingas vartotojas arba slaptažodis', 401);
    }
    session_regenerate_id(true);
    $_SESSION['user'] = ['login' => $u, 'name' => $users[$u]['name'], 'role' => $users[$u]['role']];
    $_SESSION['csrf'] = bin2hex(random_bytes(16));
    log_event($u, 'auth.login', null, null, $users[$u]['name'] . ' prisijungė');
    return me([], $_SESSION['user']);
}

function me(array $in, array $user): array {
    return ['ok' => true, 'user' => $user, 'csrf' => $_SESSION['csrf'],
        'groups' => cfg('groups'), 'trainers' => cfg('trainers'),
        'default_amount' => cfg('default_amount'), 'single_amount' => cfg('single_amount'), 'today' => today()];
}

function logout(array $in, array $user): array {
    log_event($user['login'], 'auth.logout', null, null, $user['name'] . ' atsijungė');
    $_SESSION = []; session_destroy();
    return ['ok' => true];
}

function summary(): array {
    $new = (int)db()->query("SELECT COUNT(*) FROM registrations WHERE status = 'new'")->fetchColumn();
    $c = ['active' => 0, 'expiring' => 0, 'debt' => 0, 'none' => 0, 'total' => 0];
    foreach (db()->query(MEMBER_SELECT . ' WHERE m.archived = 0')->fetchAll() as $m) { $c[member_row($m)['status']]++; $c['total']++; }
    return ['ok' => true, 'new_regs' => $new, 'members' => $c];
}

// ---------- Registracijos ----------
function public_register(): array {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') throw new ApiError('Tik POST', 405);
    $ct = $_SERVER['CONTENT_TYPE'] ?? '';
    $in = str_contains($ct, 'application/json') ? (json_decode(file_get_contents('php://input') ?: '{}', true) ?: []) : $_POST;
    if (!empty($in['website'])) return ['ok' => true]; // honeypot

    $ip = $_SERVER['REMOTE_ADDR'] ?? '';
    $st = db()->prepare("SELECT COUNT(*) FROM events WHERE action LIKE 'registration.%' AND actor = 'svetainė' AND ip = ? AND at > ?");
    $st->execute([$ip, date('Y-m-d H:i:s', time() - 3600)]);
    if ((int)$st->fetchColumn() >= 10) throw new ApiError('Per daug užklausų. Pabandykite vėliau.', 429);

    $r = [
        'type' => s($in['type'] ?? 'Grupinė treniruotė', 60),
        'group_name' => s($in['group'] ?? $in['group_name'] ?? '', 120),
        'trainer' => s($in['trainer'] ?? '', 80),
        'full_name' => s($in['name'] ?? $in['full_name'] ?? '', 120),
        'age' => s($in['age'] ?? '', 20),
        'email' => mb_strtolower(s($in['email'] ?? '', 160)),
        'phone' => s($in['phone'] ?? '', 40),
        'message' => s($in['message'] ?? '', 2000),
    ];
    if ($r['full_name'] === '') throw new ApiError('Įveskite vardą ir pavardę');
    if (!filter_var($r['email'], FILTER_VALIDATE_EMAIL)) throw new ApiError('Įveskite teisingą el. paštą');
    if ($r['phone'] === '') throw new ApiError('Įveskite telefono numerį');

    $ex = db()->prepare('SELECT id, repeat_count FROM registrations WHERE email = ? AND member_id IS NULL ORDER BY id DESC LIMIT 1');
    $ex->execute([$r['email']]);
    if ($old = $ex->fetch()) {
        db()->prepare("UPDATE registrations SET updated_at=?, type=?, group_name=?, trainer=?, full_name=?, age=?, phone=?, message=?, status='new', repeat_count=repeat_count+1 WHERE id=?")
            ->execute([now(), $r['type'], $r['group_name'], $r['trainer'], $r['full_name'], $r['age'], $r['phone'], $r['message'], $old['id']]);
        log_event('svetainė', 'registration.repeated', 'registration', (int)$old['id'], "Pakartotinė registracija: {$r['full_name']} ({$r['email']})", $r);
        return ['ok' => true];
    }
    $n = now();
    db()->prepare('INSERT INTO registrations (created_at, updated_at, type, group_name, trainer, full_name, age, email, phone, message) VALUES (?,?,?,?,?,?,?,?,?,?)')
        ->execute([$n, $n, $r['type'], $r['group_name'], $r['trainer'], $r['full_name'], $r['age'], $r['email'], $r['phone'], $r['message']]);
    log_event('svetainė', 'registration.created', 'registration', (int)db()->lastInsertId(), "Nauja registracija: {$r['full_name']} ({$r['email']})", $r);
    return ['ok' => true];
}

function reg_list(array $in): array {
    $w = []; $p = [];
    $status = $in['status'] ?? 'all';
    if ($status === 'new' || $status === 'contacted') { $w[] = 'status = ?'; $p[] = $status; }
    if ($status === 'member') { $w[] = 'member_id IS NOT NULL'; }
    if ($q = s($in['q'] ?? '', 100)) { $w[] = '(email LIKE ? OR full_name LIKE ? OR phone LIKE ?)'; array_push($p, "%$q%", "%$q%", "%$q%"); }
    $sql = 'SELECT * FROM registrations' . ($w ? ' WHERE ' . implode(' AND ', $w) : '') . " ORDER BY (status = 'new') DESC, updated_at DESC LIMIT 300";
    $st = db()->prepare($sql); $st->execute($p);
    return ['ok' => true, 'items' => $st->fetchAll()];
}

function get_reg(int $id): array {
    $st = db()->prepare('SELECT * FROM registrations WHERE id = ?'); $st->execute([$id]);
    $r = $st->fetch(); if (!$r) throw new ApiError('Registracija nerasta', 404);
    return $r;
}

function reg_get(array $in): array {
    $r = get_reg((int)($in['id'] ?? 0));
    $ev = db()->prepare("SELECT * FROM events WHERE entity = 'registration' AND entity_id = ? ORDER BY id DESC LIMIT 50");
    $ev->execute([$r['id']]);
    return ['ok' => true, 'item' => $r, 'events' => $ev->fetchAll()];
}

const REG_FIELDS = ['type' => 'Tipas', 'group_name' => 'Grupė', 'trainer' => 'Treneris', 'full_name' => 'Vardas, pavardė',
    'age' => 'Amžius', 'email' => 'El. paštas', 'phone' => 'Telefonas', 'message' => 'Žinutė', 'note' => 'Pastaba'];

function diff_fields(array $old, array $in, array $fields): array {
    $set = []; $changes = [];
    foreach ($fields as $f => $label) {
        if (!array_key_exists($f, $in)) continue;
        $v = s($in[$f], $f === 'note' || $f === 'message' ? 2000 : 200);
        if ($v !== (string)($old[$f] ?? '')) { $set[$f] = $v; $changes[$label] = [(string)($old[$f] ?? ''), $v]; }
    }
    return [$set, $changes];
}

function reg_save(array $in, array $user): array {
    $r = get_reg((int)($in['id'] ?? 0));
    [$set, $changes] = diff_fields($r, $in, REG_FIELDS);
    if (isset($set['email']) && !filter_var($set['email'], FILTER_VALIDATE_EMAIL)) throw new ApiError('Neteisingas el. paštas');
    if ($set) {
        $sql = 'UPDATE registrations SET ' . implode(', ', array_map(fn($k) => "$k = ?", array_keys($set))) . ', updated_at = ? WHERE id = ?';
        db()->prepare($sql)->execute([...array_values($set), now(), $r['id']]);
        log_event($user['login'], 'registration.updated', 'registration', (int)$r['id'], "Pakeista registracija: {$r['full_name']} (" . implode(', ', array_keys($changes)) . ')', $changes);
    }
    return reg_get(['id' => $r['id']]);
}

function reg_status(array $in, array $user): array {
    $r = get_reg((int)($in['id'] ?? 0));
    $st = ($in['status'] ?? '') === 'contacted' ? 'contacted' : 'new';
    if ($st === $r['status']) return reg_get(['id' => $r['id']]);
    db()->prepare('UPDATE registrations SET status = ?, contacted_at = ?, contacted_by = ?, updated_at = ? WHERE id = ?')
        ->execute([$st, $st === 'contacted' ? now() : null, $st === 'contacted' ? $user['name'] : null, now(), $r['id']]);
    log_event($user['login'], 'registration.status', 'registration', (int)$r['id'],
        ($st === 'contacted' ? 'Pažymėta „Susisiekta“: ' : 'Grąžinta į „Nesusisiekta“: ') . $r['full_name']);
    return reg_get(['id' => $r['id']]);
}

function reg_delete(array $in, array $user): array {
    $r = get_reg((int)($in['id'] ?? 0));
    db()->prepare('DELETE FROM registrations WHERE id = ?')->execute([$r['id']]);
    log_event($user['login'], 'registration.deleted', 'registration', (int)$r['id'], "Ištrinta registracija: {$r['full_name']} ({$r['email']})");
    return ['ok' => true];
}

function reg_convert(array $in, array $user): array {
    $r = get_reg((int)($in['id'] ?? 0));
    if ($r['member_id']) return ['ok' => true, 'member_id' => (int)$r['member_id']];
    $parts = preg_split('/\s+/u', trim($r['full_name']));
    $last = count($parts) > 1 ? array_pop($parts) : '';
    $member = mem_save(['first_name' => implode(' ', $parts), 'last_name' => $last, 'phone' => $r['phone'], 'email' => $r['email'],
        'group_name' => $r['group_name'], 'trainer' => $r['trainer'], 'started_at' => today(),
        'note' => trim(($r['age'] ? "Amžius: {$r['age']}. " : '') . (string)$r['message']), 'registration_id' => $r['id']], $user);
    $mid = $member['item']['id'];
    db()->prepare("UPDATE registrations SET member_id = ?, status = 'contacted', updated_at = ? WHERE id = ?")->execute([$mid, now(), $r['id']]);
    log_event($user['login'], 'registration.converted', 'registration', (int)$r['id'], "Registracija paversta nariu: {$r['full_name']}");
    return ['ok' => true, 'member_id' => $mid];
}

// ---------- Nariai ----------
function mem_list(array $in): array {
    $w = ['m.archived = ' . (($in['filter'] ?? '') === 'archived' ? 1 : 0)]; $p = [];
    if ($q = s($in['q'] ?? '', 100)) {
        $w[] = "(m.first_name || ' ' || m.last_name LIKE ? OR m.email LIKE ? OR m.phone LIKE ?)"; array_push($p, "%$q%", "%$q%", "%$q%");
    }
    $st = db()->prepare(MEMBER_SELECT . ' WHERE ' . implode(' AND ', $w) . ' ORDER BY m.first_name, m.last_name');
    $st->execute($p);
    $items = array_map('member_row', $st->fetchAll());
    $f = $in['filter'] ?? 'all';
    if (in_array($f, ['active', 'expiring', 'debt'], true)) {
        $items = array_values(array_filter($items, fn($m) => $f === 'debt' ? in_array($m['status'], ['debt', 'none'], true) : $m['status'] === $f));
    }
    return ['ok' => true, 'items' => $items];
}

function get_member(int $id): array {
    $st = db()->prepare(MEMBER_SELECT . ' WHERE m.id = ?'); $st->execute([$id]);
    $m = $st->fetch(); if (!$m) throw new ApiError('Narys nerastas', 404);
    return member_row($m);
}

function mem_get(array $in): array {
    $m = get_member((int)($in['id'] ?? 0));
    $p = db()->prepare('SELECT * FROM payments WHERE member_id = ? ORDER BY paid_at DESC, id DESC'); $p->execute([$m['id']]);
    $e = db()->prepare("SELECT * FROM events WHERE entity = 'member' AND entity_id = ? ORDER BY id DESC LIMIT 100"); $e->execute([$m['id']]);
    return ['ok' => true, 'item' => $m, 'payments' => $p->fetchAll(), 'events' => $e->fetchAll()];
}

const MEM_FIELDS = ['first_name' => 'Vardas', 'last_name' => 'Pavardė', 'phone' => 'Telefonas', 'email' => 'El. paštas',
    'group_name' => 'Grupė', 'trainer' => 'Treneris', 'started_at' => 'Pradėjo sportuoti', 'note' => 'Pastabos'];

function mem_save(array $in, array $user): array {
    $id = (int)($in['id'] ?? 0);
    if (isset($in['email']) && s($in['email']) !== '' && !filter_var(s($in['email']), FILTER_VALIDATE_EMAIL)) throw new ApiError('Neteisingas el. paštas');
    if (isset($in['started_at']) && s($in['started_at']) !== '' && !valid_date(s($in['started_at']))) throw new ApiError('Neteisinga pradžios data');
    if (!$id) {
        if (s($in['first_name'] ?? '') === '') throw new ApiError('Įveskite vardą');
        $n = now();
        db()->prepare('INSERT INTO members (created_at, updated_at, first_name, last_name, phone, email, group_name, trainer, started_at, note, registration_id) VALUES (?,?,?,?,?,?,?,?,?,?,?)')
            ->execute([$n, $n, s($in['first_name'], 80), s($in['last_name'] ?? '', 80), s($in['phone'] ?? '', 40), mb_strtolower(s($in['email'] ?? '', 160)),
                s($in['group_name'] ?? '', 120), s($in['trainer'] ?? '', 80), s($in['started_at'] ?? today(), 10), s($in['note'] ?? '', 2000), $in['registration_id'] ?? null]);
        $id = (int)db()->lastInsertId();
        $name = trim(s($in['first_name']) . ' ' . s($in['last_name'] ?? ''));
        log_event($user['login'], 'member.created', 'member', $id, "Naujas narys: $name");
        if (!empty($in['first_payment'])) {
            pay_add(['member_id' => $id, 'paid_at' => $in['first_payment']['paid_at'] ?? today(), 'amount' => $in['first_payment']['amount'] ?? cfg('default_amount'), 'note' => 'Pirmas mokėjimas'], $user);
        }
        return mem_get(['id' => $id]);
    }
    $m = get_member($id);
    if (array_key_exists('first_name', $in) && s($in['first_name']) === '') throw new ApiError('Vardas negali būti tuščias');
    [$set, $changes] = diff_fields($m, $in, MEM_FIELDS);
    if (isset($set['email'])) $set['email'] = mb_strtolower($set['email']);
    if ($set) {
        $sql = 'UPDATE members SET ' . implode(', ', array_map(fn($k) => "$k = ?", array_keys($set))) . ', updated_at = ? WHERE id = ?';
        db()->prepare($sql)->execute([...array_values($set), now(), $id]);
        log_event($user['login'], 'member.updated', 'member', $id, "Pakeisti nario duomenys: {$m['full_name']} (" . implode(', ', array_keys($changes)) . ')', $changes);
    }
    return mem_get(['id' => $id]);
}

function mem_archive(array $in, array $user): array {
    $m = get_member((int)($in['id'] ?? 0));
    $a = !empty($in['archived']) ? 1 : 0;
    db()->prepare('UPDATE members SET archived = ?, updated_at = ? WHERE id = ?')->execute([$a, now(), $m['id']]);
    log_event($user['login'], $a ? 'member.archived' : 'member.restored', 'member', $m['id'], ($a ? 'Narys archyvuotas: ' : 'Narys grąžintas: ') . $m['full_name']);
    return mem_get(['id' => $m['id']]);
}

// ---------- Mokėjimai ----------
function pay_add(array $in, array $user): array {
    $m = get_member((int)($in['member_id'] ?? 0));
    $paid = s($in['paid_at'] ?? today(), 10);
    if (!valid_date($paid)) throw new ApiError('Neteisinga mokėjimo data');
    $amount = round((float)($in['amount'] ?? cfg('default_amount')), 2);
    if ($amount < 0) throw new ApiError('Suma negali būti neigiama');
    $until = s($in['valid_until'] ?? '', 10) ?: plus_month($paid);
    if (!valid_date($until) || $until < $paid) throw new ApiError('Neteisinga galiojimo pabaiga');
    db()->prepare('INSERT INTO payments (created_at, member_id, paid_at, amount, valid_until, note, created_by) VALUES (?,?,?,?,?,?,?)')
        ->execute([now(), $m['id'], $paid, $amount, $until, s($in['note'] ?? '', 300), $user['name']]);
    $pid = (int)db()->lastInsertId();
    log_event($user['login'], 'payment.added', 'member', $m['id'], "Mokėjimas " . fmt_eur($amount) . " ($paid, galioja iki $until) – {$m['full_name']}", ['payment_id' => $pid]);
    return mem_get(['id' => $m['id']]);
}

function get_payment(int $id): array {
    $st = db()->prepare('SELECT * FROM payments WHERE id = ?'); $st->execute([$id]);
    $p = $st->fetch(); if (!$p) throw new ApiError('Mokėjimas nerastas', 404);
    return $p;
}

function pay_save(array $in, array $user): array {
    $p = get_payment((int)($in['id'] ?? 0));
    $m = get_member((int)$p['member_id']);
    $paid = s($in['paid_at'] ?? $p['paid_at'], 10);
    $until = s($in['valid_until'] ?? $p['valid_until'], 10);
    if (!valid_date($paid) || !valid_date($until) || $until < $paid) throw new ApiError('Neteisingos datos');
    $amount = round((float)($in['amount'] ?? $p['amount']), 2);
    $note = s($in['note'] ?? $p['note'], 300);
    $changes = [];
    foreach (['Data' => [$p['paid_at'], $paid], 'Suma' => [fmt_eur((float)$p['amount']), fmt_eur($amount)], 'Galioja iki' => [$p['valid_until'], $until], 'Pastaba' => [(string)$p['note'], $note]] as $k => $v)
        if ($v[0] !== $v[1]) $changes[$k] = $v;
    if ($changes) {
        db()->prepare('UPDATE payments SET paid_at = ?, amount = ?, valid_until = ?, note = ? WHERE id = ?')->execute([$paid, $amount, $until, $note, $p['id']]);
        log_event($user['login'], 'payment.updated', 'member', $m['id'], "Pakoreguotas mokėjimas – {$m['full_name']} (" . implode(', ', array_keys($changes)) . ')', $changes + ['payment_id' => $p['id']]);
    }
    return mem_get(['id' => $m['id']]);
}

function pay_void(array $in, array $user): array {
    $p = get_payment((int)($in['id'] ?? 0));
    $m = get_member((int)$p['member_id']);
    $v = !empty($in['voided']) ? 1 : 0;
    db()->prepare('UPDATE payments SET voided = ?, voided_at = ?, voided_by = ? WHERE id = ?')->execute([$v, $v ? now() : null, $v ? $user['name'] : null, $p['id']]);
    log_event($user['login'], $v ? 'payment.voided' : 'payment.restored', 'member', $m['id'],
        ($v ? 'Anuliuotas mokėjimas ' : 'Atkurtas mokėjimas ') . fmt_eur((float)$p['amount']) . " ({$p['paid_at']}) – {$m['full_name']}", ['payment_id' => $p['id']]);
    return mem_get(['id' => $m['id']]);
}

function due_list(): array {
    $items = array_map('member_row', db()->query(MEMBER_SELECT . ' WHERE m.archived = 0')->fetchAll());
    $due = array_values(array_filter($items, fn($m) => $m['status'] !== 'active'));
    usort($due, fn($a, $b) => ($a['days'] ?? -9999) <=> ($b['days'] ?? -9999));
    $recent = db()->query("SELECT p.*, m.first_name || ' ' || m.last_name AS member_name FROM payments p JOIN members m ON m.id = p.member_id WHERE p.voided = 0 ORDER BY p.created_at DESC LIMIT 15")->fetchAll();
    $month = db()->prepare('SELECT COALESCE(SUM(amount),0) FROM payments WHERE voided = 0 AND paid_at >= ?');
    $month->execute([date('Y-m-01')]);
    return ['ok' => true, 'items' => $due, 'recent' => $recent, 'month_total' => (float)$month->fetchColumn()];
}

function events(array $in): array {
    $w = []; $p = [];
    $t = $in['type'] ?? 'all';
    $map = ['registration' => 'registration.%', 'member' => 'member.%', 'payment' => 'payment.%', 'auth' => 'auth.%'];
    if (isset($map[$t])) { $w[] = 'action LIKE ?'; $p[] = $map[$t]; }
    if ($q = s($in['q'] ?? '', 100)) { $w[] = '(summary LIKE ? OR actor LIKE ?)'; array_push($p, "%$q%", "%$q%"); }
    if (!empty($in['before'])) { $w[] = 'id < ?'; $p[] = (int)$in['before']; }
    $st = db()->prepare('SELECT id, at, actor, action, entity, entity_id, summary, details FROM events' . ($w ? ' WHERE ' . implode(' AND ', $w) : '') . ' ORDER BY id DESC LIMIT 60');
    $st->execute($p);
    return ['ok' => true, 'items' => $st->fetchAll()];
}

function fmt_eur(float $v): string { return rtrim(rtrim(number_format($v, 2, ',', ' '), '0'), ',') . ' €'; }
