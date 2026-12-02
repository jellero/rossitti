<?php
// Riceve il modulo di /contatti/ e lo inoltra via email con le foto allegate.
// Richiede PHP con mail() funzionante sull'hosting (lo stesso che oggi fa girare Drupal).

ini_set('display_errors', '0');
if (!function_exists('mb_substr')) {
    function mb_substr($s, $start, $len = null) {
        preg_match_all('/./us', (string)$s, $m);
        return implode('', array_slice($m[0], $start, $len));
    }
}

const DESTINATARIO = 'info@fratellirossitti.com';
const MITTENTE     = 'sito@fratellirossitti.com';   // deve essere un indirizzo del dominio
const MAX_FOTO     = 5;
const MAX_BYTES    = 8 * 1024 * 1024;

function torna($ok) {
    header('Location: ' . ($ok ? '/grazie/' : '/contatti/?errore=1'), true, 303);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') torna(false);
if (!empty($_POST['sito'])) torna(true);              // honeypot: bot, fingiamo successo
if (empty($_POST['privacy'])) torna(false);

$pulisci = fn($k, $max = 200) => trim(mb_substr(str_replace(["\r", "\n"], ' ', (string)($_POST[$k] ?? '')), 0, $max));
$nome     = $pulisci('nome');
$email    = filter_var($pulisci('email'), FILTER_VALIDATE_EMAIL);
$telefono = $pulisci('telefono', 40);
$comune   = $pulisci('comune', 80);
$tipo     = $pulisci('tipo', 80);
$misure   = $pulisci('misure', 120);
$messaggio = trim(mb_substr((string)($_POST['messaggio'] ?? ''), 0, 5000));

if ($nome === '' || !$email || $messaggio === '') torna(false);

$testo = "Nuova richiesta dal sito\n\n"
       . "Nome: $nome\nEmail: $email\nTelefono: $telefono\nComune: $comune\nRichiesta: $tipo\nMisure: $misure\n\n"
       . "Messaggio:\n$messaggio\n";

// Allegati
$allegati = [];
$totale = 0;
if (!empty($_FILES['foto']['name'][0])) {
    foreach ($_FILES['foto']['tmp_name'] as $i => $tmp) {
        if (count($allegati) >= MAX_FOTO) break;
        if ($_FILES['foto']['error'][$i] !== UPLOAD_ERR_OK || !is_uploaded_file($tmp)) continue;
        $info = @getimagesize($tmp);
        $mime = $info['mime'] ?? '';
        if (!in_array($mime, ['image/jpeg', 'image/png', 'image/webp', 'image/heic', 'image/heif'], true)) continue;
        $totale += filesize($tmp);
        if ($totale > MAX_BYTES) break;
        $nomeFile = preg_replace('/[^A-Za-z0-9._-]/', '_', basename($_FILES['foto']['name'][$i]));
        $allegati[] = [$nomeFile, $mime, file_get_contents($tmp)];
    }
}

$confine = 'b_' . bin2hex(random_bytes(12));
$headers = "From: Sito Fratelli Rossitti <" . MITTENTE . ">\r\n"
         . "Reply-To: $email\r\n"
         . "MIME-Version: 1.0\r\n"
         . "Content-Type: multipart/mixed; boundary=\"$confine\"";

$corpo = "--$confine\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n\r\n$testo\r\n";
foreach ($allegati as [$n, $m, $dati]) {
    $corpo .= "--$confine\r\nContent-Type: $m; name=\"$n\"\r\nContent-Transfer-Encoding: base64\r\n"
            . "Content-Disposition: attachment; filename=\"$n\"\r\n\r\n"
            . chunk_split(base64_encode($dati)) . "\r\n";
}
$corpo .= "--$confine--";

$oggetto = '=?UTF-8?B?' . base64_encode("Richiesta preventivo: $tipo - $nome") . '?=';
torna(mail(DESTINATARIO, $oggetto, $corpo, $headers, '-f' . MITTENTE));
