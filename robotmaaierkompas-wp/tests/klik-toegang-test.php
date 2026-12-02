<?php
/**
 * Test (1.3.18) van de toegangsregel in inc/techniek.php (rest_pre_dispatch) voor de klikmeting:
 * POST /rmk/v1/klik zonder inloggen toegestaan; alle andere rmk-routes (ook GET /rmk/v1/klik en /rmk/v1/klikken)
 * blijven alleen voor beheerders. Draait zonder WordPress: php tests/klik-toegang-test.php
 */
require __DIR__ . '/wp-stub.php';
function is_user_logged_in() { return $GLOBALS['wp_admin'] ?? false; }
function add_post_type_support() {}
require dirname( __DIR__ ) . '/wp-content/themes/robotmaaierkompas-child/robotmaaierkompas/inc/techniek.php';

class ServerNep { function get_routes( $ns ) { return array_fill_keys( array( '/rmk/v1/klik', '/rmk/v1/klikken', '/rmk/v1/bol-prijs', '/rmk/v1/status', '/rmk/v1/modellen' ), array() ); } }
class VerzoekNep { public $r, $m; function __construct( $r, $m ) { $this->r = $r; $this->m = $m; } function get_route() { return $this->r; } function get_method() { return $this->m; } }
$fail = 0;
function check( $naam, $ok ) { global $fail; echo ( $ok ? 'OK   ' : 'FOUT ' ) . $naam . "\n"; $fail += $ok ? 0 : 1; }
function toegang( $route, $methode, $admin ) {
	$GLOBALS['wp_admin'] = $admin;
	$r = apply_filters( 'rest_pre_dispatch', null, new ServerNep(), new VerzoekNep( $route, $methode ) );
	return null === $r ? 'door' : ( $r instanceof WP_Error ? $r->code ?? 'fout' : 'anders' );
}
check( 'bezoeker: POST /rmk/v1/klik toegestaan', 'door' === toegang( '/rmk/v1/klik', 'POST', false ) );
check( 'bezoeker: POST /rmk/v1/klik/ (met slash) toegestaan', 'door' === toegang( '/rmk/v1/klik/', 'POST', false ) );
check( 'bezoeker: GET /rmk/v1/klik geweigerd', 'door' !== toegang( '/rmk/v1/klik', 'GET', false ) );
check( 'bezoeker: GET /rmk/v1/klikken geweigerd', 'door' !== toegang( '/rmk/v1/klikken', 'GET', false ) );
check( 'bezoeker: POST /rmk/v1/klikken geweigerd', 'door' !== toegang( '/rmk/v1/klikken', 'POST', false ) );
check( 'bezoeker: GET /rmk/v1/status geweigerd', 'door' !== toegang( '/rmk/v1/status', 'GET', false ) );
check( 'bezoeker: POST /rmk/v1/modellen geweigerd', 'door' !== toegang( '/rmk/v1/modellen', 'POST', false ) );
check( 'bezoeker: GET /rmk/v1/bol-prijs toegestaan (ongewijzigd)', 'door' === toegang( '/rmk/v1/bol-prijs', 'GET', false ) );
check( 'beheerder: GET /rmk/v1/klikken toegestaan', 'door' === toegang( '/rmk/v1/klikken', 'GET', true ) );
echo $fail ? "\n$fail FOUT\n" : "\nAlles OK\n";
exit( $fail ? 1 : 0 );
