<?php
/**
 * KardoCSS — prueba de no regresión entre dos builds.
 *
 * Uso: php tools/regression-check.php <css-anterior> <css-nuevo> [excepciones.txt]
 *
 * v1.7.0: las reglas repetidas con el mismo selector y contexto se combinan como
 * lo hace el navegador (la última declaración de cada propiedad gana), así que
 * quitar un duplicado o unir bloques :root no cuenta como regresión.
 * El tercer argumento opcional es un archivo con los cambios previstos de la
 * versión: una línea por selector (o "contexto | selector"); admite * como comodín
 * y # para comentarios. Esas reglas se listan aparte y no hacen fallar la prueba.
 *
 * Toda regla de la versión anterior debe existir en la nueva con las mismas
 * declaraciones (mismo contexto @media/@container y mismo selector). Las únicas
 * excepciones permitidas son las reglas de modo oscuro reescritas en 1.3.0
 * (utilidades dark: y color-scheme), que se listan aparte.
 * Sale con código 1 si hay regresiones.
 */
if ($argc < 3) { fwrite(STDERR, "Uso: php regression-check.php <anterior.css> <nuevo.css>\n"); exit(2); }

function rules(string $css): array {
    $css = preg_replace('#/\*.*?\*/#s', '', $css);
    $props = []; $stack = []; $buf = ''; $len = strlen($css);
    for ($i = 0; $i < $len; $i++) {
        $ch = $css[$i];
        if ($ch === '{') {
            $head = trim(preg_replace('/\s+/', ' ', $buf)); $buf = '';
            if ($head !== '' && $head[0] === '@' && !preg_match('/^@(font-face|page)/', $head)) { $stack[] = $head; continue; }
            $j = strpos($css, '}', $i);
            $body = substr($css, $i + 1, $j - $i - 1); $i = $j;
            $decl = array_filter(array_map(fn($d) => preg_replace('/\s*:\s*/', ':', trim(preg_replace('/\s+/', ' ', $d))), explode(';', $body)));
            $ctx = implode(' > ', $stack);
            foreach (array_map('trim', explode(',', $head)) as $sel) {
                $key = $ctx . ' | ' . $sel;
                foreach ($decl as $d) {
                    $prop = strstr($d, ':', true);
                    $props[$key][$prop === false ? $d : $prop] = $d;
                }
                $props[$key] ??= [];
            }
        } elseif ($ch === '}') {
            array_pop($stack); $buf = '';
        } else {
            $buf .= $ch;
        }
    }
    $out = [];
    foreach ($props as $key => $p) { $d = array_values($p); sort($d); $out[$key] = implode('; ', $d); }
    return $out;
}

$old = rules((string) file_get_contents($argv[1]));
$new = rules((string) file_get_contents($argv[2]));
$allow = [];
if ($argc > 3) {
    foreach (file($argv[3], FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $line) {
        $line = trim($line);
        if ($line === '' || $line[0] === '#') continue;
        $pat = str_replace('\\*', '.*', preg_quote($line, '/'));
        $allow[] = str_contains($line, ' | ') ? "/^{$pat}\$/" : "/\\| {$pat}\$/";
    }
}
$isAllowed = function (string $k) use ($allow): bool {
    foreach ($allow as $re) { if (preg_match($re, $k)) return true; }
    return false;
};
$isDark = fn(string $k) => str_contains($k, 'dark\\:') || (bool) preg_match('/\| (:root:not\(\.light\).*|\.dark|\[data-k-theme="dark"\])$/', $k);

$missing = $changed = $darkChanged = $expected = [];
foreach ($old as $k => $v) {
    if ((!array_key_exists($k, $new) || $new[$k] !== $v) && $isAllowed($k)) { $expected[] = $k; continue; }
    if (!array_key_exists($k, $new)) { if ($isDark($k)) { $darkChanged[] = $k; } else { $missing[] = $k; } continue; }
    if ($new[$k] !== $v) { if ($isDark($k)) { $darkChanged[] = $k; } else { $changed[] = "$k\n      antes: $v\n      ahora: {$new[$k]}"; } }
}
$added = array_diff_key($new, $old);
$addedDark = array_filter(array_keys($added), $isDark);
$addedOther = array_values(array_diff(array_keys($added), $addedDark));

printf("Reglas: anterior %d · nueva %d\n", count($old), count($new));
printf("Regresiones (faltan): %d\n", count($missing));
foreach (array_slice($missing, 0, 30) as $m) echo "  - $m\n";
printf("Regresiones (cambian): %d\n", count($changed));
foreach (array_slice($changed, 0, 30) as $m) echo "  - $m\n";
printf("Cambios previstos (lista de excepciones): %d\n", count($expected));
foreach (array_slice($expected, 0, 30) as $m) echo "  ~ $m\n";
printf("Modo oscuro reescrito (permitido): %d sustituidas, %d añadidas\n", count($darkChanged), count($addedDark));
printf("Reglas nuevas (no oscuras): %d\n", count($addedOther));
$bases = array_values(array_unique(array_map(fn($k) => preg_replace('/^.*\| /', '', $k), $addedOther)));
$plain = array_filter($bases, fn($s) => !str_contains($s, '\\:'));
echo '  ' . implode("\n  ", $plain) . "\n";
printf("  (+ %d variantes responsive)\n", count($bases) - count($plain));
exit(($missing || $changed) ? 1 : 0);
