<?php
/**
 * Tests voor inc/klikmeting.php (1.3.17): POST /rmk/v1/klik, opslag, dagmaximum, overzicht en de beheerweergave.
 * Draait zonder WordPress en zonder database: php tests/klikmeting-test.php
 */
require __DIR__ . '/wp-stub.php';
define( 'ARRAY_A', 'ARRAY_A' );
define( 'RMK_URL', 'https://robotmaaierkompas.nl/wp-content/themes/robotmaaierkompas-child/robotmaaierkompas' );

/* ---- nagebootste WordPress-functies voor deze test ---- */
$GLOBALS['paginas'] = array( '/beste-robotmaaier/' => array( 10, 'publish' ), '/concept/' => array( 99, 'draft' ) );
function home_url( $p = '' ) { return 'https://robotmaaierkompas.nl' . $p; }
function url_to_postid( $u ) { $p = (string) parse_url( $u, PHP_URL_PATH ); return $GLOBALS['paginas'][ $p ][0] ?? 0; }
function get_post_status( $id ) { foreach ( $GLOBALS['paginas'] as $v ) { if ( $v[0] === $id ) { return $v[1]; } } return false; }
function wp_unslash( $s ) { return $s; }
function sanitize_key( $s ) { return preg_replace( '/[^a-z0-9_-]/', '', strtolower( $s ) ); }
function sanitize_title( $s ) { return $s; }
function get_query_var( $k ) { return ''; }
function add_rewrite_rule() {}
function nocache_headers() {}
function get_date_from_gmt( $d, $f ) { return $d; }
function wp_enqueue_script( ...$a ) { $GLOBALS['scripts'][] = $a; }
function wp_add_inline_script( $h, $js, $pos ) { $GLOBALS['inline'][] = array( $h, $js, $pos ); }
function add_management_page( ...$a ) { $GLOBALS['menu'][] = $a; }
function rmk_get_model( $id ) { return in_array( strtoupper( $id ), array( 'M008', 'M058', 'M005' ), true ) ? array( 'id' => strtoupper( $id ) ) : null; }

class WpdbNep {
	public $prefix = 'wp_';
	public $rijen = array();
	function prepare( $q, ...$a ) { return array( $q, $a ); }
	function get_charset_collate() { return ''; }
	function insert( $t, $d ) { $this->rijen[] = $d; return 1; }
	function get_var( $q ) { return count( array_filter( $this->rijen, function ( $r ) use ( $q ) { return $r['tijd'] >= $q[1][0]; } ) ); }
	function get_results( $q, $o = null ) {
		if ( is_string( $q ) ) { return array_slice( array_reverse( $this->rijen ), 0, 10 ); }
		$g = array();
		foreach ( $this->rijen as $r ) {
			if ( $r['tijd'] >= $q[1][0] ) { $k = $r['pagina'] . '|' . $r['winkel']; $g[ $k ] = ( $g[ $k ] ?? 0 ) + 1; }
		}
		$uit = array();
		foreach ( $g as $k => $n ) { list( $p, $w ) = explode( '|', $k ); $uit[] = array( 'pagina' => $p, 'winkel' => $w, 'n' => $n ); }
		return $uit;
	}
}
$GLOBALS['wpdb'] = new WpdbNep();
update_option( 'rmk_clicks_dbv', '1' ); // tabel bestaat al

$thema = dirname( __DIR__ ) . '/wp-content/themes/robotmaaierkompas-child/robotmaaierkompas';
require $thema . '/inc/affiliate-redirect.php';
require $thema . '/inc/klikmeting.php';
require $thema . '/inc/mesjesknop.php'; // 1.3.20: productregister voor de klikmeting

$fail = 0;
function check( $naam, $ok, $info = '' ) {
	global $fail;
	echo ( $ok ? 'OK   ' : 'FOUT ' ) . $naam . ( '' !== $info ? "  ($info)" : '' ) . "\n";
	$fail += $ok ? 0 : 1;
}
class Verzoek { public $b; function __construct( $b ) { $this->b = $b; } function get_body() { return $this->b; } function get_param( $k ) { return null; } }
function stuur( $data, $ua = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)' ) {
	$_SERVER['HTTP_USER_AGENT'] = $ua;
	$_SERVER['REMOTE_ADDR']     = '203.0.113.7';
	return rmk_klik_route( new Verzoek( is_string( $data ) ? $data : json_encode( $data ) ) );
}
$db = $GLOBALS['wpdb'];

do_action( 'rest_api_init' );
check( 'route POST /rmk/v1/klik, openbaar', ( $GLOBALS['wp_routes']['rmk/v1/klik']['methods'] ?? '' ) === 'POST' && '__return_true' === $GLOBALS['wp_routes']['rmk/v1/klik']['permission_callback'] );
$GLOBALS['wp_admin'] = false;
check( 'route GET /rmk/v1/klikken alleen voor beheerders', false === call_user_func( $GLOBALS['wp_routes']['rmk/v1/klikken']['permission_callback'] ) );

// geldige klikken
check( 'bol-klik geteld', stuur( array( 'w' => 'bol', 'm' => 'M008', 'p' => '/beste-robotmaaier/' ) )['ok'] === true );
check( 'coolblue-klik geteld', stuur( array( 'w' => 'coolblue', 'm' => 'M058', 'p' => '/beste-robotmaaier/' ) )['ok'] === true );
check( 'amazon-klik op de home geteld', stuur( array( 'w' => 'amazon', 'm' => 'm005', 'p' => '/' ) )['ok'] === true );
$r = $db->rijen[0];
check( 'rij bevat precies tijd, winkel, model, pagina', array_keys( $r ) === array( 'tijd', 'winkel', 'model', 'pagina' ), implode( ',', array_keys( $r ) ) );
check( 'rij: bol, M008, /beste-robotmaaier/', 'bol' === $r['winkel'] && 'M008' === $r['model'] && '/beste-robotmaaier/' === $r['pagina'] );
check( 'model in hoofdletters bewaard', 'M005' === $db->rijen[2]['model'] );
$alles = json_encode( $db->rijen );
check( 'geen IP-adres en geen user-agent opgeslagen', false === strpos( $alles, '203.0.113.7' ) && false === stripos( $alles, 'iphone' ) );

// 1.3.20: losse producten (mesjes) uit het register
$n = count( $db->rijen );
check( 'mesje Bol 9300000129723346 geteld', stuur( array( 'w' => 'bol', 'm' => '9300000129723346', 'p' => '/beste-robotmaaier/' ) )['ok'] === true );
check( 'mesje Amazon B0DTY9CBKN geteld', stuur( array( 'w' => 'amazon', 'm' => 'B0DTY9CBKN', 'p' => '/' ) )['ok'] === true );
check( 'mesje Amazon in kleine letters (b0dty9cbkn) als B0DTY9CBKN', stuur( array( 'w' => 'amazon', 'm' => 'b0dty9cbkn', 'p' => '/' ) )['ok'] === true && 'B0DTY9CBKN' === end( $db->rijen )['model'] );
check( 'mesje-rij: winkel, product-ID als sleutel, pagina', 'bol' === $db->rijen[ $n ]['winkel'] && '9300000129723346' === $db->rijen[ $n ]['model'] && '/beste-robotmaaier/' === $db->rijen[ $n ]['pagina'] );
check( 'geweigerd: Bol-ID bij winkel amazon', stuur( array( 'w' => 'amazon', 'm' => '9300000129723346', 'p' => '/' ) )['ok'] === false );
check( 'geweigerd: ASIN bij winkel bol', stuur( array( 'w' => 'bol', 'm' => 'B0DTY9CBKN', 'p' => '/' ) )['ok'] === false );
check( 'geweigerd: ASIN bij winkel coolblue', stuur( array( 'w' => 'coolblue', 'm' => 'B0DTY9CBKN', 'p' => '/' ) )['ok'] === false );
check( 'geweigerd: onbekend Bol-product', stuur( array( 'w' => 'bol', 'm' => '9300000000000001', 'p' => '/' ) )['ok'] === false );
check( 'geweigerd: onbekende ASIN', stuur( array( 'w' => 'amazon', 'm' => 'B000000000', 'p' => '/' ) )['ok'] === false );
check( 'geweigerd: ASIN van een model-knop (niet in het mesjesregister)', stuur( array( 'w' => 'amazon', 'm' => 'B0GD21LQFJ', 'p' => '/' ) )['ok'] === false );
check( 'mesjes: 3 rijen erbij, niets anders', count( $db->rijen ) === $n + 3 );
$db->rijen = array_slice( $db->rijen, 0, 3 );

// ongeldig: niets opgeslagen
$n = count( $db->rijen );
$fout = array(
	'onbekende winkel'          => array( 'w' => 'mediamarkt', 'm' => 'M008', 'p' => '/beste-robotmaaier/' ),
	'onbekend model'            => array( 'w' => 'bol', 'm' => 'M999', 'p' => '/beste-robotmaaier/' ),
	'model geen M-nummer'       => array( 'w' => 'bol', 'm' => 'mova-lidax', 'p' => '/beste-robotmaaier/' ),
	'pagina bestaat niet'       => array( 'w' => 'bol', 'm' => 'M008', 'p' => '/bestaat-niet/' ),
	'conceptpagina'             => array( 'w' => 'bol', 'm' => 'M008', 'p' => '/concept/' ),
	'volledige URL als pad'     => array( 'w' => 'bol', 'm' => 'M008', 'p' => 'https://evil.example/' ),
	'pad met query'             => array( 'w' => 'bol', 'm' => 'M008', 'p' => '/beste-robotmaaier/?x=1' ),
	'pad met //'                => array( 'w' => 'bol', 'm' => 'M008', 'p' => '//evil.example/' ),
	'pad te lang'               => array( 'w' => 'bol', 'm' => 'M008', 'p' => '/' . str_repeat( 'a', 300 ) . '/' ),
	'velden geen tekst'         => array( 'w' => array( 'bol' ), 'm' => 8, 'p' => null ),
);
foreach ( $fout as $naam => $d ) {
	check( "geweigerd: $naam", stuur( $d )['ok'] === false );
}
check( 'geweigerd: geen JSON', stuur( 'w=bol&m=M008' )['ok'] === false );
check( 'geweigerd: bot (Googlebot)', stuur( array( 'w' => 'bol', 'm' => 'M008', 'p' => '/beste-robotmaaier/' ), 'Mozilla/5.0 (compatible; Googlebot/2.1)' )['ok'] === false );
check( 'geweigerd: lege user-agent', stuur( array( 'w' => 'bol', 'm' => 'M008', 'p' => '/beste-robotmaaier/' ), '' )['ok'] === false );
check( 'bij geweigerde berichten niets opgeslagen', count( $db->rijen ) === $n, (string) ( count( $db->rijen ) - $n ) );
check( 'LiteSpeed: niet cachen gevraagd', ! empty( $GLOBALS['wp_acties']['litespeed_control_set_nocache'] ), json_encode( array_keys( $GLOBALS['wp_acties'] ) ) );

// dagmaximum
$db->rijen = array_merge( $db->rijen, array_fill( 0, RMK_KLIK_MAX_PER_DAG, array( 'tijd' => gmdate( 'Y-m-d H:i:s' ), 'winkel' => 'bol', 'model' => 'M008', 'pagina' => '/x/' ) ) );
$n = count( $db->rijen );
check( 'dagmaximum: daarna niet meer geteld', stuur( array( 'w' => 'bol', 'm' => 'M008', 'p' => '/beste-robotmaaier/' ) )['ok'] === false && count( $db->rijen ) === $n );
check( 'dagmaximum geldt ook voor mesjes', stuur( array( 'w' => 'bol', 'm' => '9300000129723346', 'p' => '/' ) )['ok'] === false && count( $db->rijen ) === $n );
$db->rijen = array_slice( $db->rijen, 0, 3 );

// overzicht: oud (40 dagen) telt niet mee
$db->rijen[] = array( 'tijd' => gmdate( 'Y-m-d H:i:s', time() - 40 * DAY_IN_SECONDS ), 'winkel' => 'bol', 'model' => 'M008', 'pagina' => '/beste-robotmaaier/' );
$db->rijen[] = array( 'tijd' => gmdate( 'Y-m-d H:i:s' ), 'winkel' => 'bol', 'model' => 'm', 'pagina' => '' ); // oude /ga/-klik zonder pagina
$o = rmk_klik_overzicht( 30 );
check( 'overzicht: totaal 4 (oude rij niet)', 4 === $o['totaal'], (string) $o['totaal'] );
check( 'overzicht: /beste-robotmaaier/ bol 1, coolblue 1, totaal 2', 1 === $o['per_pagina']['/beste-robotmaaier/']['bol'] && 1 === $o['per_pagina']['/beste-robotmaaier/']['coolblue'] && 2 === $o['per_pagina']['/beste-robotmaaier/']['totaal'] );
check( 'overzicht: per winkel bol 2, coolblue 1, amazon 1', array( 'bol' => 2, 'coolblue' => 1, 'amazon' => 1 ) === $o['per_winkel'], json_encode( $o['per_winkel'] ) );
check( 'overzicht: lege pagina als (onbekend)', isset( $o['per_pagina']['(onbekend)'] ) );
check( 'overzicht: hoogste totaal bovenaan', '/beste-robotmaaier/' === array_key_first( $o['per_pagina'] ) );

// beheerweergave
$GLOBALS['wp_admin'] = true;
ob_start();
rmk_klik_admin_pagina();
$h = ob_get_clean();
check( 'beheer: titel en tabel', false !== strpos( $h, '<h1>Partnerklikken</h1>' ) && false !== strpos( $h, '<table class="widefat striped"' ) );
check( 'beheer: rij /beste-robotmaaier/ met 1 · 1 · 0 · 2', (bool) preg_match( '#/beste-robotmaaier/</a></td><td[^>]*>1</td><td[^>]*>1</td><td[^>]*>0</td><td[^>]*><strong>2</strong>#', $h ) );
check( 'beheer: totaal 4', false !== strpos( $h, '<strong>Totaal: 4</strong>' ) );
$db->rijen = array();
ob_start();
rmk_klik_admin_pagina();
check( 'beheer: zonder klikken een melding', false !== strpos( ob_get_clean(), 'Nog geen klikken' ) );
$GLOBALS['wp_admin'] = false;
ob_start();
rmk_klik_admin_pagina();
check( 'beheer: niets voor niet-beheerders', '' === ob_get_clean() );

// script en menu
do_action( 'wp_enqueue_scripts' );
do_action( 'admin_menu' );
check( 'klik.js geladen met defer', 'rmk-klik' === ( $GLOBALS['scripts'][0][0] ?? '' ) && 'defer' === ( $GLOBALS['scripts'][0][4]['strategy'] ?? '' ) );
check( 'klik-URL inline vóór het script', false !== strpos( $GLOBALS['inline'][0][1] ?? '', 'wp-json\/rmk\/v1\/klik' ) && 'before' === $GLOBALS['inline'][0][2] );
check( 'menu: Extra > Partnerklikken (manage_options)', 'Partnerklikken' === ( $GLOBALS['menu'][0][0] ?? '' ) && 'manage_options' === $GLOBALS['menu'][0][2] );

echo $fail ? "\n$fail FOUT\n" : "\nAlles OK\n";
exit( $fail ? 1 : 0 );
